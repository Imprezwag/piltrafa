#!/usr/bin/env python3
"""Genera el sitio índice de Piltrafa a partir de juegos/*/reglas.md.

    pip install markdown
    python herramientas/sitio/generar_sitio.py [carpeta-juegos] [carpeta-salida]

Por defecto lee ./juegos y escribe ./sitio (no se versiona: lo arma GitHub Actions).

Cada reglas.md tiene que traer, debajo del título, una línea como:
    <!-- piltrafa: n=06 · mazo=espanola40 · dados=0 · papel=opcional · jugadores=2,4,6 · acento=#2B4C7E -->
  n          Nº de colección
  mazo       alternativas separadas por |: espanola40 (sirve el de 40 o el de 50), espanola50 (solo el de 50),
             poker, propio (mazo propio imprimible: alcanza con impresora), - (sin cartas)
  dados      cuántos d6 hacen falta (0 = ninguno)
  colores    opcional: el juego tiene variante con dados de colores (trucados); si no va, se omite
  papel      si (hace falta) · opcional (sirve para anotar, se reemplaza) · no
  jugadores  rangos y valores: 2-6 · 2,4,6 · 2-4,6
  acento     color del juego (guía de estilo §2)
Un juego sin esa línea no entra al sitio. Así, sumar un juego = carpeta nueva + reglas.md con su línea.
"""
import html, json, os, re, shutil, sys

import markdown

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, "..", ".."))
JUEGOS = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(REPO, "juegos")
SALIDA = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(REPO, "sitio")
ESTILO = os.path.join(JUEGOS, "_estilo")

# Nombres lindos para los PDF conocidos; el resto sale del nombre del archivo.
ETIQUETAS = {
    "dados-de-taberna-tarjetas.pdf": ("Tarjetas y planilla", "18 tarjetas póker con dorsos + planilla A4"),
    "dash-imprimibles.pdf": ("Tarjetas de reglas y ayudas", "Reglas, especiales, ayudas rápidas, dorsos y planilla"),
    "dash-mazo.pdf": ("Mazo propio de Dash", "50 cartas + 4 ayudas: no hace falta otro mazo"),
    "poker-imprimibles.pdf": ("Tarjetas de reglas y ranking", "9 de reglas + 9 de ranking (una por jugador) + dorsos"),
    "mazo-reglas-espanola.pdf": ("Mazo de reglas de la baraja española",
                                 "32 tarjetas: Truco, Escoba, Chinchón, Desconfío, Jodete, Chin y Bazas"),
}
MAZOS = {"espanola40": "baraja española de 40 o 50", "espanola50": "baraja española de 50",
         "poker": "mazo de póker", "propio": "el mazo propio impreso"}


def esc(s):
    return html.escape(s, quote=True)


def parse_meta(txt):
    m = re.search(r"<!--\s*piltrafa:(.*?)-->", txt)
    if not m:
        return None
    d = {}
    for par in re.split(r"[·;]", m.group(1)):
        if "=" in par:
            k, v = par.split("=", 1)
            d[k.strip()] = v.strip()
    jug = set()
    for parte in d.get("jugadores", "2-6").split(","):
        a, _, b = parte.strip().partition("-")
        jug.update(range(int(a), int(b or a) + 1))
    mazo = [x for x in d.get("mazo", "-").split("|") if x and x != "-"]
    return {"n": d.get("n", "99"), "mazo": mazo, "dados": int(d.get("dados", "0") or 0),
            "papel": d.get("papel", "no"), "jugadores": sorted(jug), "colores": d.get("colores", "no") != "no", "acento": d.get("acento", "#1F1A17")}


def ficha(txt):
    """Tabla '| Ficha | |' del principio → dict."""
    f = {}
    m = re.search(r"^\|\s*Ficha\s*\|.*?\n((?:\|.*\n)+)", txt, re.M)
    if m:
        for fila in m.group(1).splitlines():
            celdas = [c.strip() for c in fila.strip().strip("|").split("|")]
            if len(celdas) >= 2 and not set(celdas[0]) <= set("-: "):
                f[celdas[0]] = celdas[1]
    return f, (m.span() if m else None)


def md_inline(s):
    return markdown.markdown(s).removeprefix("<p>").removesuffix("</p>")


def texto_plano(s):
    return re.sub(r"<[^>]+>", "", md_inline(s))


def cargar():
    juegos = []
    for clave in sorted(os.listdir(JUEGOS)):
        p = os.path.join(JUEGOS, clave, "reglas.md")
        if clave.startswith("_") or not os.path.isfile(p):
            continue
        txt = open(p, encoding="utf-8").read()
        meta = parse_meta(txt)
        if not meta:
            print(f"  (salteo {clave}: falta la línea <!-- piltrafa: ... -->)")
            continue
        titulo = re.match(r"#\s*(.+)", txt).group(1)
        nombre = re.sub(r"\s+—\s+Reglas.*$", "", titulo).strip()
        cita = re.findall(r"^>\s?(.*)$", txt.split("\n|", 1)[0], re.M)
        bajada = cita[0] if cita else ""
        version = " ".join(cita[1:])
        f, span = ficha(txt)
        cuerpo = txt
        if span:
            cuerpo = txt[:span[0]] + txt[span[1]:]
        cuerpo = re.sub(r"^#\s.*\n", "", cuerpo, count=1)
        cuerpo = re.sub(r"<!--\s*piltrafa:.*?-->\n?", "", cuerpo)
        cuerpo = re.sub(r"^(>.*\n)+", "", cuerpo.lstrip("\n"), count=1)
        # PDFs: los propios (menos las versiones "sueltas" para Canva) + el mazo de reglas si lo nombra
        pdfs = []
        imp = os.path.join(JUEGOS, clave, "imprimibles")
        if os.path.isdir(imp):
            pdfs += [(clave, x) for x in sorted(os.listdir(imp)) if x.endswith(".pdf") and "sueltas" not in x]
        if "mazo-reglas-espanola" in f.get("Imprimibles", ""):
            pdfs.append(("mazo-reglas-espanola", "mazo-reglas-espanola.pdf"))
        meta.update(clave=clave, nombre=nombre, bajada=texto_plano(bajada), version=texto_plano(version),
                    ficha=f, cuerpo=cuerpo, pdfs=[q for q in pdfs if os.path.isfile(
                        os.path.join(JUEGOS, q[0], "imprimibles", q[1]))])
        juegos.append(meta)
    juegos.sort(key=lambda j: j["n"])
    return juegos


def enlaces(h, j, claves):
    """Reescribe los links relativos del repo a rutas del sitio."""
    def rep(m):
        url = m.group(1)
        if re.match(r"^(https?:|mailto:|#)", url):
            return m.group(0)
        limpio = url.split("#")[0]
        base = os.path.basename(limpio)
        if base.endswith(".pdf"):
            return f'href="../pdf/{base}"'
        destino = os.path.normpath(os.path.join(j["clave"], limpio)).split(os.sep)
        if destino[0] in claves and base in ("reglas.md", ""):
            return f'href="../{destino[0]}/"'
        if destino[0] == "mazo-reglas-espanola":
            return 'href="#imprimir"'
        return 'data-sin-link=""'   # archivos internos del repo: el texto queda, el link no
    h = re.sub(r'href="([^"]*)"', rep, h)
    return re.sub(r'<a data-sin-link="">(.*?)</a>', r"\1", h)


def notas_plegadas(h):
    """Las secciones de Decisiones van plegadas: son notas de diseño, no hacen falta para jugar."""
    partes = re.split(r"(?=<h2)", h)
    out = []
    for p in partes:
        m = re.match(r"<h2[^>]*>(.*?)</h2>", p)
        if m and re.search(r"Decisiones", m.group(1)):
            out.append(f'<details class="notas"><summary>Notas de diseño: qué se decidió y por qué</summary>{p}</details>')
        else:
            out.append(p)
    return "".join(out)


def contraste_txt(hexa):
    r, g, b = (int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lum = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    L = .2126 * lum(r) + .7152 * lum(g) + .0722 * lum(b)
    return "#F3ECDF" if L < .35 else "#1F1A17"


def jug_txt(js):
    """[2,3,4,6] → '2 a 4 o 6'; [2..12] → '2 o más'."""
    if js[-1] >= 12:
        return f"{js[0]} o más"
    tramos, ini = [], js[0]
    for a, b in zip(js, js[1:] + [None]):
        if b != a + 1:
            tramos.append(str(ini) if ini == a else f"{ini} a {a}")
            ini = b
    return tramos[0] if len(tramos) == 1 else ", ".join(tramos[:-1]) + " o " + tramos[-1]


def material_corto(j):
    p = []
    if j["mazo"]:
        p.append(" o ".join(MAZOS[m] for m in j["mazo"] if m in MAZOS))
    if j["dados"]:
        p.append(f'{j["dados"]} dados')
    p.append({"si": "papel y lapicera", "opcional": "papel opcional", "no": "sin papel"}[j["papel"]])
    return " · ".join(p)


MARCA = None


def pagina(titulo, cuerpo, raiz, extra_head="", clase=""):
    return f"""<!DOCTYPE html>
<html lang="es-AR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(titulo)}</title>
<meta name="theme-color" content="#F3ECDF">
<link rel="icon" href="{raiz}marca.svg" type="image/svg+xml">
<link rel="stylesheet" href="{raiz}fuentes/sello.css"><link rel="stylesheet" href="{raiz}fuentes/inter.css">
<link rel="stylesheet" href="{raiz}piltrafa.css">{extra_head}
</head><body class="{clase}">{cuerpo}</body></html>"""


def pagina_juego(j, claves):
    md = markdown.Markdown(extensions=["tables", "sane_lists", "toc"], extension_configs={"toc": {"toc_depth": "2"}})
    h = md.convert(j["cuerpo"])
    h = notas_plegadas(enlaces(h, j, claves))
    indice = "".join(f'<li><a href="#{t["id"]}">{esc(t["name"])}</a></li>' for t in md.toc_tokens
                     if "Decisiones" not in t["name"])
    f = j["ficha"]
    chips = []
    for k, ic in (("Jugadores", "👥"), ("Duración", "⏱"), ("Edad", "🎂")):
        if f.get(k):
            chips.append(f'<div class="dato"><span class="ic">{ic}</span><div><b>{k}</b>{md_inline(f[k])}</div></div>')
    if f.get("Material"):
        chips.append(f'<div class="dato ancho"><span class="ic">🧰</span><div><b>Qué se necesita</b>{md_inline(f["Material"])}</div></div>')
    pdfs = ""
    if j["pdfs"]:
        items = []
        for carpeta, nombre in j["pdfs"]:
            t, d = ETIQUETAS.get(nombre, (nombre[:-4].replace("-", " ").capitalize(), ""))
            kb = os.path.getsize(os.path.join(JUEGOS, carpeta, "imprimibles", nombre)) // 1024
            items.append(f'<a class="pdf" href="../pdf/{nombre}" download><span class="pdf-ic">PDF</span>'
                         f'<span><b>{esc(t)}</b><small>{esc(d)}{" · " if d else ""}{kb:,} KB</small></span></a>'.replace(",", "."))
        pdfs = (f'<section id="imprimir" class="imprimir"><h2>Para imprimir</h2>{"".join(items)}'
                '<p class="nota">A4, al <b>100 %</b> (sin "ajustar a la página"). Tarjetas tamaño naipe con marcas de corte; '
                'los dorsos van en hojas aparte para doble faz, girando por el borde largo.</p></section>')
    cuerpo = f"""
<header class="cinta" style="--ac:{j['acento']};--ac-t:{contraste_txt(j['acento'])}">
  <a href="../" class="volver" aria-label="Volver al índice">‹</a>
  <a href="../" class="sello-mini"><img src="../marca.svg" alt="">PILTRAFA</a>
  <span class="num">Nº {esc(j['n'])}</span>
</header>
<main class="reglas" style="--ac:{j['acento']}">
  <h1>{esc(j['nombre'])}</h1>
  <p class="bajada">{esc(j['bajada'])}</p>
  <div class="ficha">{''.join(chips)}</div>
  {'<a class="boton-imp" href="#imprimir">🖨 Material para imprimir</a>' if j['pdfs'] else ''}
  <details class="toc"><summary>Índice de las reglas</summary><ol>{indice}</ol></details>
  <article>{h}</article>
  {pdfs}
  <p class="version">{esc(j['version'])}</p>
</main>
<footer class="pie"><a href="../">← Todos los juegos de Piltrafa</a></footer>"""
    return pagina(f"{j['nombre']} · reglas · Piltrafa", cuerpo, "../", clase="pag-juego")


def pagina_indice(juegos):
    logo = open(os.path.join(ESTILO, "marca", "svg", "piltrafa-vertical-positivo.svg"), encoding="utf-8").read()
    logo = re.sub(r"<\?xml.*?\?>", "", logo).replace("<svg ", '<svg class="logo" role="img" aria-label="Piltrafa" ', 1)
    datos = [{k: j[k] for k in ("clave", "n", "nombre", "bajada", "mazo", "dados", "colores", "papel", "jugadores", "acento")}
             | {"pdfs": len(j["pdfs"]), "material": material_corto(j),
                "jug_txt": jug_txt(j["jugadores"]),
                "dur_txt": texto_plano(j["ficha"].get("Duración", "")).split("(")[0].split("·")[0].strip()}
             for j in juegos]
    js = open(os.path.join(AQUI, "indice.js"), encoding="utf-8").read()
    cuerpo = f"""
<main id="app">
  <section class="portada" id="portada">
    {logo}
    <p class="intro">Juegos para jugar con lo que haya en la mesa: <b>un mazo de cartas, unos dados, papel y lapicera</b>.
    Reglas completas para leer acá mismo y tarjetas tamaño naipe para imprimir y guardar con el mazo.</p>
    <button class="grande" data-ir="mesa">¿Qué tenés para jugar? →</button>
    <a class="discreto" href="#todos" data-ver-todos>o mirá los {len(juegos)} juegos</a>
  </section>
  <section class="pregunta" id="q" hidden></section>
  <section class="resultados" id="r" hidden></section>
  <section class="todos" id="todos"></section>
</main>
<footer class="pie"><img src="marca.svg" alt=""> Piltrafa · juegos de mesa caseros</footer>
<script>const JUEGOS = {json.dumps(datos, ensure_ascii=False)};</script>
<script>{js}</script>"""
    return pagina("Piltrafa · juegos de mesa caseros", cuerpo, "", clase="pag-indice")


def main():
    juegos = cargar()
    claves = {j["clave"] for j in juegos}
    if os.path.isdir(SALIDA):
        shutil.rmtree(SALIDA)
    os.makedirs(os.path.join(SALIDA, "pdf"))
    shutil.copytree(os.path.join(ESTILO, "fuentes"), os.path.join(SALIDA, "fuentes"),
                    ignore=shutil.ignore_patterns("taberna.css", "*.md"))
    shutil.copy(os.path.join(ESTILO, "marca", "svg", "piltrafa-marca-positivo.svg"), os.path.join(SALIDA, "marca.svg"))
    shutil.copy(os.path.join(AQUI, "piltrafa.css"), SALIDA)
    for j in juegos:
        os.makedirs(os.path.join(SALIDA, j["clave"]))
        open(os.path.join(SALIDA, j["clave"], "index.html"), "w", encoding="utf-8").write(pagina_juego(j, claves))
        for carpeta, nombre in j["pdfs"]:
            shutil.copy(os.path.join(JUEGOS, carpeta, "imprimibles", nombre), os.path.join(SALIDA, "pdf", nombre))
    open(os.path.join(SALIDA, "index.html"), "w", encoding="utf-8").write(pagina_indice(juegos))
    open(os.path.join(SALIDA, ".nojekyll"), "w").close()
    print(f"Sitio en {SALIDA}: {len(juegos)} juegos")


if __name__ == "__main__":
    main()
