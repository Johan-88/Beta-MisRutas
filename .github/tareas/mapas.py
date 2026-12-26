"""Pone al día la Release "mapas", de donde la app descarga los mapas, las rutas y los datos para usarse sin conexión.

Los mapas y las rutas vienen de sus webs (origenes.json); las calles, números, curvas, límites y sitios, de la rama "datos".
Solo sube lo que ha cambiado, y apunta los tamaños y las fechas en catalogo.json, la lista que lee la app.
Se puede lanzar las veces que haga falta: sigue por donde iba."""
import concurrent.futures, datetime, email.utils, hashlib, json, os, shutil, struct, subprocess, sys, threading, time

REPO, SALTO, DATOS = os.environ["GITHUB_REPOSITORY"], "mapas", os.environ["DATOS"]
AQUI, LISTA, NUEVO = os.path.dirname(os.path.abspath(__file__)), os.path.join(DATOS, "catalogo.json"), "nuevo-"

def gh(*a): return subprocess.run(["gh", *a], capture_output=True, text=True)
def curl(*a): return subprocess.run(["curl", "-sSL", "--fail", "--retry", "5", "--retry-all-errors", "--retry-delay", "15", *a], capture_output=True, text=True)

turnos = {"brouter": threading.Lock(), "subir": threading.Lock()}
def turno(cual, pausa):
    """Un poco de espera entre peticiones: BRouter y GitHub cortan a quien pide mucho seguido."""
    with turnos[cual]: time.sleep(pausa)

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

def copiados():
    """Lo que hay en la Release, por nombre."""
    v = gh("api", f"repos/{REPO}/releases/tags/{SALTO}")
    if v.returncode: sys.exit("No se ha podido mirar la Release: " + v.stderr)
    a = gh("api", "--paginate", f"repos/{REPO}/releases/{json.loads(v.stdout)['id']}/assets?per_page=100", "--jq", ".[] | {id, name, size, updated_at, state, digest}")
    if a.returncode: sys.exit("No se ha podido ver qué hay copiado: " + a.stderr)
    return {x["name"]: x for x in map(json.loads, a.stdout.splitlines())}

def insiste(*a):
    for espera in (0, 10, 60):
        time.sleep(espera); r = gh(*a)
        if not r.returncode: return r
    return r

def borra(x): return insiste("api", "-X", "DELETE", f"repos/{REPO}/releases/assets/{x['id']}")
def llama(x, nombre): return insiste("api", "-X", "PATCH", f"repos/{REPO}/releases/assets/{x['id']}", "-f", f"name={nombre}")

def sube(nombre, ya):
    """Con otro nombre, y solo al terminar ocupa el sitio del viejo: así nunca falta el archivo que pide la app."""
    otro = NUEVO + nombre; os.rename(nombre, otro)
    try:
        for espera in (0, 60, 180):
            time.sleep(espera); turno("subir", 1.5)
            r = gh("release", "upload", SALTO, otro, "--clobber", "-R", REPO)
            if not r.returncode: break
        else: return "FALLO al subir: " + r.stderr[-150:]
        n = insiste("release", "view", SALTO, "-R", REPO, "--json", "assets", "--jq", f'.assets[] | select(.name == "{otro}") | .apiUrl')
        if n.returncode or not n.stdout.strip(): return "FALLO: no se encuentra lo subido"
        nuevo = {"id": n.stdout.strip().split("/")[-1]}
        if ya and borra(ya).returncode: return "FALLO al quitar el viejo"
        if llama(nuevo, nombre).returncode: return "FALLO al ponerle el nombre; se arregla al lanzar otra vez la tarea"
        return f"copiado, {os.path.getsize(otro) / 1e6:.1f} MB"
    finally: os.remove(otro)

cajas = {}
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
            with open(nombre, "rb") as f: b = f.read(64)
            if b[:20] != b"mapsforge binary OSM": return nombre, "FALLO: no es un mapa"
            cajas[nombre] = [round(v / 1e6, 3) for v in struct.unpack(">iiii", b[44:60])]
        # Con fecha nueva pero igual por dentro, no se repite
        if ya and ya["digest"] == huella(nombre): return nombre, "ya estaba"
        return nombre, sube(nombre, ya)
    finally:
        if os.path.exists(nombre): os.remove(nombre)

def dato(nombre, ruta, hay):
    """Un archivo de la rama "datos"."""
    origen = os.path.join(DATOS, ruta); ya = hay.get(nombre)
    if not os.path.exists(origen): return nombre, "FALLO: no está en datos"
    if ya and ya["digest"] == huella(origen): return nombre, "ya estaba"
    shutil.copyfile(origen, nombre)
    return nombre, sube(nombre, ya)

def en_release(x):
    """Los datos se llaman igual en varias carpetas, así que en la Release el nombre lleva la carpeta delante."""
    return x[3] if x[0] in "mr" else x[4].split("/")[-1] if "/releases/" in x[4] else "_".join(x[4].split("/")[-2:])

def main():
    with open(LISTA, encoding="utf-8") as f: lista = json.load(f)
    with open(os.path.join(AQUI, "origenes.json"), encoding="utf-8") as f: origenes = json.load(f)
    todo = {}
    for x in lista["datos"]:
        n = en_release(x)
        todo[n] = (copia, origenes.get(n, "")) if x[0] in "mr" else (dato, n.replace("_", "/", 1))
    sin = [n for n, (que, u) in todo.items() if not u]
    if sin: sys.exit("Falta decir de dónde salen, en origenes.json: " + ", ".join(sin))
    hay = copiados()
    # Restos de una vez que se cortó a medias
    for n, x in list(hay.items()):
        if n.startswith(NUEVO):
            bien = n[len(NUEVO):]
            if x["state"] == "uploaded" and bien not in hay and not llama(x, bien).returncode: hay[bien] = x
            else: borra(x)
            del hay[n]
        elif x["state"] != "uploaded": borra(x); del hay[n]
    mal, n = [], 0
    with concurrent.futures.ThreadPoolExecutor(3) as e:
        for f in concurrent.futures.as_completed([e.submit(que, k, u, hay) for k, (que, u) in todo.items()]):
            nombre, que = f.result(); n += 1; print(f"{n}/{len(todo)} {nombre}: {que}", flush=True)
            if que.startswith("FALLO"): mal.append(nombre)
    # Lo que ha quedado, para la app: cuánto pesa cada uno y de cuándo es
    hay, fechas = copiados(), {}
    for x in lista["datos"]:
        a = hay.get(en_release(x))
        if not a or a["state"] != "uploaded": continue
        if x[0] in "mr": x[5] = max(1, round(a["size"] / 1e6))
        if x[0] == "m" and x[3] in cajas: x[6:] = [x[6], cajas[x[3]]]
        fechas[f"{x[0]}/{x[3]}"] = a["updated_at"]
    lista["fechas"], lista["revisado"] = fechas, datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    with open(LISTA, "w", encoding="utf-8") as f: json.dump(lista, f, ensure_ascii=False, separators=(",", ":"))
    print("\nTodo al día." if not mal else f"\nFaltan {len(mal)}: {', '.join(mal)}. Vuelve a lanzar la tarea y seguirá por aquí.")
    sys.exit(1 if mal else 0)

if __name__ == "__main__": main()
