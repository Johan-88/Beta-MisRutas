"""Copia en la Release "mapas" los mapas y las rutas que la app ofrece para usarse sin conexión.
Se puede lanzar las veces que haga falta: salta lo que ya está y no ha cambiado."""
import concurrent.futures, email.utils, json, os, subprocess, sys, datetime

REPO, SALTO = os.environ["GITHUB_REPOSITORY"], "mapas"
TEXTO = ("Copia de los mapas y las rutas que MisRutas descarga para funcionar sin conexión. No hace falta bajarlos a mano: "
         "se hace desde la app, en **Ajustes > Mapas y rutas sin conexión**.\n\n"
         "Mapas (.map) de [mapsforge](https://download.mapsforge.org) y rutas (.rd5) de [BRouter](https://brouter.de). "
         "Datos: © colaboradores de [OpenStreetMap](https://www.openstreetmap.org/copyright), ODbL.")

def gh(*a, **k): return subprocess.run(["gh", *a], capture_output=True, text=True, **k)
def curl(*a): return subprocess.run(["curl", "-sSL", "--fail", "--retry", "5", "--retry-all-errors", "--retry-delay", "15", *a], capture_output=True, text=True)

def cabecera(url):
    r = curl("-I", "-m", "60", url); tam = cuando = None
    for l in r.stdout.splitlines():
        k, _, v = l.partition(":")
        if k.lower() == "content-length": tam = int(v)
        if k.lower() == "last-modified": cuando = email.utils.parsedate_to_datetime(v.strip())
    return tam, cuando

def copia(nombre, url, hay):
    tam, cuando = cabecera(url)
    if not tam: return nombre, "FALLO: el servidor no responde"
    if tam >= 2 * 1024 ** 3: return nombre, "FALLO: pasa de 2 GB"
    ya = hay.get(nombre)
    if ya and ya["size"] == tam and (not cuando or datetime.datetime.fromisoformat(ya["updated_at"].replace("Z", "+00:00")) > cuando): return nombre, "ya estaba"
    try:
        r = curl("-m", "5400", "-o", nombre, url)
        if r.returncode or os.path.getsize(nombre) != tam: return nombre, "FALLO al bajar: " + r.stderr[-150:]
        if nombre.endswith(".map") and open(nombre, "rb").read(20) != b"mapsforge binary OSM": return nombre, "FALLO: no es un mapa"
        for _ in range(3):
            r = gh("release", "upload", SALTO, nombre, "--clobber", "-R", REPO)
            if not r.returncode: return nombre, f"copiado, {tam / 1e6:.0f} MB"
        return nombre, "FALLO al subir: " + r.stderr[-150:]
    finally:
        if os.path.exists(nombre): os.remove(nombre)

def main():
    # Con el permiso de la tarea: la descarga pública a veces rechaza a los ordenadores de GitHub, que comparten dirección
    r = gh("api", f"repos/{REPO}/contents/catalogo.json?ref=datos", "-H", "Accept: application/vnd.github.raw+json")
    if r.returncode: sys.exit("No se ha podido leer la lista: " + r.stderr)
    todo = {x[3]: x[4] for x in json.loads(r.stdout)["datos"] if x[0] in "mr"}
    v = gh("api", f"repos/{REPO}/releases/tags/{SALTO}")
    if v.returncode and "404" not in v.stderr: sys.exit("No se ha podido mirar la Release: " + v.stderr)
    if v.returncode:
        n = gh("release", "create", SALTO, "--title", "Mapas", "--notes", TEXTO, "--prerelease", "--latest=false", "-R", REPO)
        if n.returncode: sys.exit("No se ha podido crear la Release: " + n.stderr)
        v = gh("api", f"repos/{REPO}/releases/tags/{SALTO}")
        if v.returncode: sys.exit("No se encuentra la Release: " + v.stderr)
    a = gh("api", "--paginate", f"repos/{REPO}/releases/{json.loads(v.stdout)['id']}/assets?per_page=100", "--jq", ".[] | {name, size, updated_at, state}")
    if a.returncode: sys.exit("No se ha podido ver qué hay copiado: " + a.stderr)
    hay = {x["name"]: x for x in map(json.loads, a.stdout.splitlines()) if x["state"] == "uploaded"}
    mal, n = [], 0
    with concurrent.futures.ThreadPoolExecutor(3) as e:
        for f in concurrent.futures.as_completed([e.submit(copia, k, u, hay) for k, u in todo.items()]):
            nombre, que = f.result(); n += 1; print(f"{n}/{len(todo)} {nombre}: {que}", flush=True)
            if que.startswith("FALLO"): mal.append(nombre)
    print("\nTodo copiado." if not mal else f"\nFaltan {len(mal)}: {', '.join(mal)}. Vuelve a lanzar la tarea y seguirá por aquí.")
    sys.exit(1 if mal else 0)

if __name__ == "__main__": main()
