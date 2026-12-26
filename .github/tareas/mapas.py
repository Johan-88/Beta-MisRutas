"""Copia en la Release "mapas" los mapas, las rutas y los datos que la app ofrece para usarse sin conexión.
Se puede lanzar las veces que haga falta: salta lo que ya está y no ha cambiado."""
import concurrent.futures, datetime, email.utils, hashlib, json, os, shutil, subprocess, sys, threading, time

REPO, SALTO, DATOS = os.environ["GITHUB_REPOSITORY"], "mapas", os.environ["DATOS"]
TEXTO = ("Copia de los mapas y las rutas que MisRutas descarga para funcionar sin conexión. No hace falta bajarlos a mano: "
         "se hace desde la app, en **Ajustes > Mapas y rutas sin conexión**.\n\n"
         "Mapas (.map) de [mapsforge](https://download.mapsforge.org) y rutas (.rd5) de [BRouter](https://brouter.de). "
         "Calles, números, curvas, límites y sitios: preparados para la app. "
         "Datos: © colaboradores de [OpenStreetMap](https://www.openstreetmap.org/copyright), ODbL.")

def gh(*a, **k): return subprocess.run(["gh", *a], capture_output=True, text=True, **k)
def curl(*a): return subprocess.run(["curl", "-sSL", "--fail", "--retry", "5", "--retry-all-errors", "--retry-delay", "15", *a], capture_output=True, text=True)

turnos = {}
def turno(cual, pausa):
    """Un poco de espera entre peticiones: BRouter y GitHub cortan a quien pide mucho seguido."""
    with turnos.setdefault(cual, threading.Lock()): time.sleep(pausa)

def cabecera(url):
    if "brouter" in url: turno("brouter", 3)
    r = curl("-I", "-m", "60", url); tam = cuando = None
    if r.returncode: return None, None
    for l in r.stdout.splitlines():
        k, _, v = l.partition(":")
        if k.lower() == "content-length": tam = int(v)
        if k.lower() == "last-modified": cuando = email.utils.parsedate_to_datetime(v.strip())
    return tam, cuando

def huella(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        while b := f.read(1 << 20): h.update(b)
    return "sha256:" + h.hexdigest()

def sube(nombre):
    for espera in (0, 60, 180):
        time.sleep(espera); turno("subir", 1.5)
        r = gh("release", "upload", SALTO, nombre, "--clobber", "-R", REPO)
        if not r.returncode: return f"copiado, {os.path.getsize(nombre) / 1e6:.1f} MB"
    return "FALLO al subir: " + r.stderr[-150:]

def copia(nombre, url, hay):
    """Un mapa o unas rutas, de su web."""
    tam, cuando = cabecera(url); ya = hay.get(nombre)
    if not tam: return nombre, "ya estaba; no se ha podido mirar si hay uno nuevo" if ya else "FALLO: el servidor no responde"
    if tam >= 2 * 1024 ** 3: return nombre, "FALLO: pasa de 2 GB"
    if ya and ya["size"] == tam and (not cuando or datetime.datetime.fromisoformat(ya["updated_at"].replace("Z", "+00:00")) > cuando): return nombre, "ya estaba"
    try:
        r = curl("-m", "5400", "-o", nombre, url)
        if r.returncode or os.path.getsize(nombre) != tam: return nombre, "FALLO al bajar: " + r.stderr[-150:]
        if nombre.endswith(".map"):
            with open(nombre, "rb") as f:
                if f.read(20) != b"mapsforge binary OSM": return nombre, "FALLO: no es un mapa"
        # Con fecha nueva pero igual por dentro, no se repite
        if ya and ya["digest"] == huella(nombre): return nombre, "ya estaba"
        return nombre, sube(nombre)
    finally:
        if os.path.exists(nombre): os.remove(nombre)

def dato(nombre, ruta, hay):
    """Un archivo de la rama "datos". Se llaman igual en varias carpetas, así que el nombre lleva la carpeta delante."""
    origen = os.path.join(DATOS, ruta)
    if not os.path.exists(origen): return nombre, "FALLO: no está en datos"
    if nombre in hay and hay[nombre]["digest"] == huella(origen): return nombre, "ya estaba"
    try:
        shutil.copyfile(origen, nombre)
        return nombre, sube(nombre)
    finally:
        if os.path.exists(nombre): os.remove(nombre)

def main():
    # Con el permiso de la tarea: la descarga pública a veces rechaza a los ordenadores de GitHub, que comparten dirección
    r = gh("api", f"repos/{REPO}/contents/catalogo.json?ref=datos", "-H", "Accept: application/vnd.github.raw+json")
    if r.returncode: sys.exit("No se ha podido leer la lista: " + r.stderr)
    lista = json.loads(r.stdout)["datos"]
    todo = {x[3]: (copia, x[4]) for x in lista if x[0] in "mr"}
    for x in lista:
        if x[0] not in "mr":
            carpeta, archivo = x[4].split("/")[-2:] if "/datos/" in x[4] else x[4].split("/")[-1].split("_", 1)
            todo[f"{carpeta}_{archivo}"] = (dato, f"{carpeta}/{archivo}")
    v = gh("api", f"repos/{REPO}/releases/tags/{SALTO}")
    if v.returncode and "404" not in v.stderr: sys.exit("No se ha podido mirar la Release: " + v.stderr)
    if v.returncode:
        n = gh("release", "create", SALTO, "--title", "Mapas", "--notes", TEXTO, "--prerelease", "--latest=false", "-R", REPO)
        if n.returncode: sys.exit("No se ha podido crear la Release: " + n.stderr)
        v = gh("api", f"repos/{REPO}/releases/tags/{SALTO}")
        if v.returncode: sys.exit("No se encuentra la Release: " + v.stderr)
    a = gh("api", "--paginate", f"repos/{REPO}/releases/{json.loads(v.stdout)['id']}/assets?per_page=100", "--jq", ".[] | {name, size, updated_at, state, digest}")
    if a.returncode: sys.exit("No se ha podido ver qué hay copiado: " + a.stderr)
    hay = {x["name"]: x for x in map(json.loads, a.stdout.splitlines()) if x["state"] == "uploaded"}
    mal, n = [], 0
    with concurrent.futures.ThreadPoolExecutor(3) as e:
        for f in concurrent.futures.as_completed([e.submit(que, k, u, hay) for k, (que, u) in todo.items()]):
            nombre, que = f.result(); n += 1; print(f"{n}/{len(todo)} {nombre}: {que}", flush=True)
            if que.startswith("FALLO"): mal.append(nombre)
    print("\nTodo copiado." if not mal else f"\nFaltan {len(mal)}: {', '.join(mal)}. Vuelve a lanzar la tarea y seguirá por aquí.")
    sys.exit(1 if mal else 0)

if __name__ == "__main__": main()
