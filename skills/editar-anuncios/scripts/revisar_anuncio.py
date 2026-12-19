"""Revisa un anuncio 3:4 de CapCut contra las reglas medibles de la skill editar-anuncios. Solo lee: no cambia nada.

Uso:  python revisar_anuncio.py "<proyecto>" ["<proyecto 2>" ...] [--sin-voz]
      <proyecto> = nombre del proyecto de CapCut, o la ruta de su carpeta o de su draft_content.json.

ERROR  = rompe una regla: se arregla antes de entregar.
MIRAR  = hay que verlo u oírlo: puede estar bien a propósito.
Termina con código 1 si hay algún ERROR.

Qué revisa: lienzo 3:4 · textos dentro de la zona segura de 9:16 y 1:1 · subtítulos sin animación de entrada ni
aplastados · logo sin subtítulo encima y a 3 s o más del otro · llamado a la acción en dos renglones hasta el final ·
interlineado de los textos de dos renglones · música y video terminan juntos · una canción en un solo tramo ·
palabras cortadas al final de cada toma (si la voz sigue sonando justo después del corte) · fechas que quedaron en pantalla.
Lo que no puede revisar (la cara que salta en un corte, la boca tapada, el color de la piel) se mira en los cuadros.
"""
import json, os, re, shutil, subprocess, sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

US = 1_000_000
ZONA = (270, 1170, 270, 1650)      # x0, x1, y0, y1 en un lienzo de 1440x1920
CORTE_DB = -28.0                   # los 40 ms que SIGUEN al corte en el original: si suenan más fuerte, la palabra no había terminado
ENTRE_LOGOS = 3.0
SALIDA_LOGO = 0.25                 # el logo se desvanece en este tiempo: ahí ya puede entrar el subtítulo
MESES = "enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre"


def carpeta_proyectos():
    if sys.platform == "darwin":
        return Path.home() / "Movies" / "CapCut" / "User Data" / "Projects" / "com.lveditor.draft"
    return Path(os.environ.get("LOCALAPPDATA", "")) / "CapCut" / "User Data" / "Projects" / "com.lveditor.draft"


def medidor():
    """texto_capcut.py de la skill editar-videos (mide el ancho real del texto). Sin él no se revisa la zona segura."""
    cfg = Path.home() / ".claude" / "skills" / "editar-videos" / "editor.json"
    try:
        sys.path.insert(0, str(Path(json.loads(cfg.read_text(encoding="utf-8"))["ediciones"]) / "herramientas"))
        import texto_capcut
        return texto_capcut
    except Exception:
        return None


def abrir(quien):
    p = Path(quien)
    f = p if p.suffix == ".json" else p / "draft_content.json"
    if not f.exists():
        f = carpeta_proyectos() / quien / "draft_content.json"
    if not f.exists():
        sys.exit(f"No encuentro el proyecto: {quien}")
    return json.loads(f.read_text(encoding="utf-8"))


def energia(wav, t, dur=0.04):
    """Nivel (dBFS) de los `dur` segundos de la voz que empiezan en t."""
    import array, math
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.4f}", "-t", f"{dur:.4f}", "-i", wav,
                        "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True)
    x = array.array("h", r.stdout[:len(r.stdout) // 2 * 2])
    if not x:
        return None
    return 20 * math.log10(max(math.sqrt(sum(v * v for v in x) / len(x)) / 32768, 1e-6))


def revisar(quien, con_voz=True):
    d, err, mirar = abrir(quien), [], []
    tc = medidor()
    total = d["duration"] / US
    W, H = d["canvas_config"]["width"], d["canvas_config"]["height"]
    if abs(W / H - 0.75) > 0.005:
        err.append(f"lienzo {W}x{H}: el anuncio va en 3:4 (1440x1920)")
    mat = {m["id"]: (k, m) for k, l in d["materials"].items() if isinstance(l, list) for m in l
           if isinstance(m, dict) and "id" in m}
    t01 = lambda s: (s["target_timerange"]["start"] / US,
                     (s["target_timerange"]["start"] + s["target_timerange"]["duration"]) / US)
    textos, logos, musica, voces = [], [], [], []
    for tr in d["tracks"]:
        for s in tr["segments"]:
            m = mat.get(s["material_id"], (None, {}))[1]
            ruta = (m.get("path") or "").replace("\\", "/")
            if tr["type"] == "text":
                cont = json.loads(m["content"])
                textos.append((s, m, cont, *t01(s)))
            elif tr["type"] == "video" and "logo" in os.path.basename(ruta).lower():
                logos.append((s, *t01(s)))
            elif tr["type"] == "audio":
                if "voz" in ruta.lower() or "voice" in ruta.lower():
                    voces.append((s, ruta, *t01(s)))
                elif s["target_timerange"]["duration"] / US > 0.6 * total or "/musica/" in ruta.lower():
                    musica.append((s, ruta, *t01(s)))
    textos.sort(key=lambda x: x[3]); logos.sort(key=lambda x: x[1])
    plano = lambda c: " ".join(c["text"].split())

    # --- textos
    cta = [x for x in textos if x[4] >= total - 0.15 and x[3] > total - 12 and plano(x[2]).isupper()]
    # tarjeta = palabra que entra creciendo: el color de una pantalla llena se revisa a ojo
    for s, m, c, a, b in textos:
        quien_es = f"{a:6.2f} s «{plano(c)}»"
        if abs((s.get("uniform_scale") or {}).get("value", 1.0) - 1.0) > 1e-3:
            err.append(f"{quien_es}: uniform_scale distinto de 1 (la letra sale aplastada)")
        anim = [a2 for r in s.get("extra_material_refs") or [] if mat.get(r, (None,))[0] == "material_animations"
                for a2 in mat[r][1].get("animations") or []]
        if anim:
            err.append(f"{quien_es}: tiene animación de texto ({anim[0].get('name', '?')}); los subtítulos entran por corte")
        if "\n" in c["text"] and m.get("line_spacing", 0.02) > -0.05:
            err.append(f"{quien_es}: dos renglones con el interlineado normal (va en -0,13)")
        if tc:
            f = 1440 / W
            e = s["clip"]["scale"]["x"]
            lin = tc.lineas(c, e)
            size = max([st.get("size", 10) for st in c.get("styles") or [{}]])
            ancho, alto = max(lin) * 1440, tc.LINEA * 1440 * size * e * len(lin)
            cx = 720 + s["clip"]["transform"]["x"] * 720
            cy = H * f / 2 - s["clip"]["transform"]["y"] * H * f / 2
            x0, x1, y0, y1 = cx - ancho / 2, cx + ancho / 2, cy - alto / 2, cy + alto / 2
            if x0 < ZONA[0] - 1 or x1 > ZONA[1] + 1 or y0 < ZONA[2] - 1 or y1 > ZONA[3] + 1:
                err.append(f"{quien_es}: fuera de la zona segura (x {x0:.0f}-{x1:.0f}, y {y0:.0f}-{y1:.0f}; "
                           f"va en x {ZONA[0]}-{ZONA[1]}, y {ZONA[2]}-{ZONA[3]})")
        if re.search(rf"\b\d{{1,2}}\s+(y\s+\d{{1,2}}\s+)?de\s+({MESES})\b|\b\d{{1,2}}\s*(a\.?\s?m|p\.?\s?m)\b", plano(c), re.I):
            mirar.append(f"{quien_es}: lleva fecha u hora; confirma que esta campaña las quiere")
    if not tc:
        mirar.append("no encontré texto_capcut.py (skill editar-videos): la zona segura no se revisó")
    if textos and not plano(textos[0][2]).isupper():
        mirar.append(f"el gancho («{plano(textos[0][2])}») no está en MAYÚSCULAS")

    # --- logos
    for i, (s, a, b) in enumerate(logos):
        encima = [plano(x[2]) for x in textos if x not in cta and min(b, x[4]) - max(a, x[3]) > SALIDA_LOGO + 0.03]
        if encima:
            err.append(f"{a:6.2f} s: hay subtítulo mientras está el logo ({', '.join(encima[:3])})")
        if i and a - logos[i - 1][1] < ENTRE_LOGOS:
            err.append(f"{a:6.2f} s: este logo está a menos de {ENTRE_LOGOS:.0f} s del anterior (va uno solo)")
    if not logos:
        mirar.append("no hay logo: confirma que la marca no se nombra, o que su nombre va en letra grande")

    # --- llamado a la acción
    if not cta:
        mirar.append("no encontré el llamado a la acción en MAYÚSCULAS hasta el final (normal si no lo dice o si queda más de 4,5 s de voz)")
    for x in cta:
        if "\n" in x[2]["text"]:
            err.append(f"{x[3]:6.2f} s «{plano(x[2])}»: cada pedazo del llamado va en UN renglón (dos en total)")
    if len(cta) > 2:
        err.append(f"el llamado a la acción tiene {len(cta)} textos: van dos renglones en total")

    # --- música
    if not musica:
        mirar.append("no encontré la música")
    for r in {m[1] for m in musica}:
        n = sum(1 for m in musica if m[1] == r)
        if n > 1:
            mirar.append(f"{os.path.basename(r)} va en {n} tramos: va en uno solo, con keyframes de volumen")
    if musica:
        fin = max(m[3] for m in musica)
        if abs(fin - total) > 0.12:
            err.append(f"la música termina en {fin:.2f} s y el video en {total:.2f} s: terminan juntos")

    # --- palabras cortadas: la energía de la voz en cada corte real
    medidos = 0
    if con_voz and voces and not shutil.which("ffmpeg"):
        mirar.append("ffmpeg no está instalado: los finales de palabra no se midieron")
    elif con_voz and voces:
        voces.sort(key=lambda v: v[2])
        for i, (s, ruta, a, b) in enumerate(voces):
            fin_src = (s["source_timerange"]["start"] + s["source_timerange"]["duration"]) / US
            if i + 1 < len(voces):
                sig = voces[i + 1]
                if sig[1] == ruta and abs(sig[0]["source_timerange"]["start"] / US - fin_src) < 0.05:
                    continue                      # la voz sigue de corrido: no es un corte
            if not os.path.exists(ruta):
                mirar.append(f"no está el archivo de voz {os.path.basename(ruta)}"); break
            db = energia(ruta, fin_src); medidos += 1
            if db is not None and db > CORTE_DB:
                mirar.append(f"{b:6.2f} s: en el original la voz sigue sonando después del corte ({db:.0f} dB). "
                             "Oye si la palabra termina completa")
    elif con_voz:
        mirar.append("no encontré el archivo de voz (se busca «voz» en la ruta): los cortes no se midieron")

    nombre = Path(quien).parent.name if quien.endswith(".json") else Path(quien).name
    print(f"\n{nombre}: {total:.1f} s | {len(textos)} textos | {len(logos)} logos | {medidos} cortes de voz medidos | "
          f"{len(err)} ERROR, {len(mirar)} MIRAR")
    for e in err:
        print("   ERROR ", e)
    for m in mirar:
        print("   MIRAR ", m)
    return len(err)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    sys.exit(1 if sum(revisar(a, "--sin-voz" not in sys.argv) for a in args) else 0)
