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

Notas internas: quedan en el repo pero NO salen en el sitio.
  - Secciones "## Decisiones…", "## Material e impresión", "## Pendiente…" (ver SECCIONES_INTERNAS).
  - Cualquier comentario HTML <!-- ... --> y los bloques <!-- interno --> ... <!-- /interno -->.
  - En la línea de versión, todo lo que viene desde "Estado:" en adelante.
Después de generar, revisar_filtraciones() busca en el texto público nombres propios, "a confirmar",
"propuesta de Claude", nombres de archivos, etc. Si encuentra algo, corta con error (y el deploy no sale).
"""
import html, json, os, re, shutil, sys

import markdown

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, "..", ".."))
JUEGOS = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(REPO, "juegos")
SALIDA = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(REPO, "sitio")
ESTILO = os.path.join(JUEGOS, "_estilo")

SITIO = re.search(r'INDICE_URL\s*=\s*"([^"]+)"', open(os.path.join(ESTILO, "estilo.py"), encoding="utf-8").read()).group(1)
GANCHO = "¿No sabés a qué jugar? No seas una piltrafa."
COMPARTIR_TXT = ("¿No sabés a qué jugar? No seas una piltrafa: contale a Piltrafa qué tenés en la mesa "
                 "(cartas, dados, papel) y te dice qué podés jugar, con las reglas.")
ORDEN = ["truco", "generala", "chinchon", "loba", "karioka", "canasta", "escoba-del-15", "poker", "jodete", "desconfio", "diez-mil",
         "ahorcado", "impostor", "garabatos", "quien-soy", "dibujo-en-la-espalda", "mafia", "chin", "bazas", "solitario", "dash", "dados-de-taberna"]


def credito(raiz=""):
    return (f'<span class="credito">© 2026 <a href="https://github.com/Imprezwag/piltrafa">Imprezwag</a> · Piltrafa™ · '
            f'<a href="{raiz}pasatiempos/">Pasatiempos</a> · <a href="{raiz}sugerir/">Sugerí un juego</a> · <a href="{raiz}aviso-legal/">Aviso legal</a></span>')

# Nombres lindos para los PDF conocidos; el resto sale del nombre del archivo.
ETIQUETAS = {
    "dados-de-taberna-tarjetas.pdf": ("Tarjetas y planilla", "18 tarjetas póker con dorsos + planilla A4"),
    "dash-imprimibles.pdf": ("Tarjetas de reglas y ayudas", "Reglas, especiales, ayudas rápidas, dorsos y planilla"),
    "dash-mazo.pdf": ("Mazo propio de Dash", "50 cartas + 4 ayudas: no hace falta otro mazo"),
    "poker-imprimibles.pdf": ("Tarjetas de reglas y ranking", "9 de reglas + 9 de ranking (una por jugador) + dorsos"),
    "mazo-reglas-espanola.pdf": ("Mazo de reglas de la baraja española",
                                 "Tarjetas tamaño naipe: Truco, Escoba, Chinchón, Desconfío, Jodete, Chin y Bazas"),
}
# Colores de dados (sets trucados y similares): nombre en la tabla → relleno del dado
COLORES = {"blanco": "#FBF7EE", "rojo": "#C8312B", "amarillo": "#F2C230", "verde": "#2E8B4E", "azul": "#2457A8",
           "violeta": "#6B3FA0", "naranja": "#E8782A", "cyan": "#2CB5D0", "celeste": "#7CC6E8", "magenta": "#C2287E",
           "negro": "#1F1A17", "dorado": "#C9952B", "marfil": "#EDE3C8", "gris": "#8A8580", "marrón": "#7A4E2D",
           "rosa": "#E98BB0", "bronce": "#A86A32"}
PIPS = {1: [(50, 50)], 2: [(28, 28), (72, 72)], 3: [(28, 28), (50, 50), (72, 72)],
        4: [(28, 28), (72, 28), (28, 72), (72, 72)], 5: [(28, 28), (72, 28), (50, 50), (28, 72), (72, 72)],
        6: [(28, 26), (72, 26), (28, 50), (72, 50), (28, 74), (72, 74)]}


def dado_svg(cara, relleno="#FBF7EE", clase="dado"):
    punto = "#1F1A17" if contraste_txt(relleno) == "#1F1A17" else "#FBF7EE"
    borde = "#1F1A17"
    pts = "".join(f'<circle cx="{x}" cy="{y}" r="{9.5 if cara != 6 else 8.5}" fill="{punto}"/>' for x, y in PIPS[cara])
    return (f'<svg class="{clase}" viewBox="0 0 100 100" aria-hidden="true"><rect x="5" y="5" width="90" height="90" rx="18" '
            f'fill="{relleno}" stroke="{borde}" stroke-width="6"/>{pts}</svg>')


def dados_en_tablas(h):
    """Tablas con columna Color: dado de ese color. Columna Cara/Dado con un número 1-6: la cara del dado."""
    def tabla(m):
        t = m.group(0)
        cab = re.findall(r"<th[^>]*>(.*?)</th>", t)
        if not cab:
            return t
        c0 = re.sub(r"<[^>]+>", "", cab[0]).strip().lower()

        def celda(mc):
            ini, txt = mc.group(1), mc.group(2)
            limpio = re.sub(r"<[^>]+>", "", txt).strip()
            if c0 == "color" and limpio.lower() in COLORES:
                return f'{ini}<span class="con-dado">{dado_svg(5, COLORES[limpio.lower()])}{txt}</span></td>'
            if re.search(r"\b[1-6](?:-[1-6]){2,}\b", limpio):
                fila = lambda mm: ('<span class="fila-dados" aria-label="' + mm.group(0) + '">' +
                                   "".join(dado_svg(int(n), clase="dado mini") for n in mm.group(0).split("-")) + "</span>")
                return ini + re.sub(r"\b[1-6](?:-[1-6]){2,}\b", fila, txt) + "</td>"
            if c0 in ("cara", "dado") and re.fullmatch(r"[1-6]", limpio):
                return f'{ini}<span class="con-dado">{dado_svg(int(limpio))}<span class="sr">{txt}</span></span></td>'
            return mc.group(0)
        return re.sub(r"(<tr>\s*<td[^>]*>)(.*?)</td>", celda, t)
    return re.sub(r"<table>.*?</table>", tabla, h, flags=re.S)


def costado_svg():
    """Baldosa para los costados de la página: la mesita sobre un círculo de papel."""
    marca = open(os.path.join(ESTILO, "marca", "svg", "piltrafa-marca-positivo.svg"), encoding="utf-8").read()
    interior = re.search(r"<svg[^>]*>(.*)</svg>", marca, re.S).group(1)
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:c2pa="http://c2pa.org/manifest" width="64" height="220" viewBox="0 0 64 220">'
            '<circle cx="32" cy="110" r="22" fill="#F3ECDF" stroke="#1F1A17" stroke-width="1.5"/>'
            f'<svg x="14" y="92" width="36" height="36" viewBox="0 0 40 40">{interior}</svg></svg>')


MAZOS = {"espanola40": "baraja española de 40 o 50", "espanola50": "baraja española de 50",
         "poker": "mazo de póker", "propio": "el mazo propio impreso"}


def esc(s):
    return html.escape(s, quote=True)


# Secciones de reglas.md que son notas de trabajo: se quedan en el repo, no se publican.
SECCIONES_INTERNAS = r"Decisiones|Material e impresi[oó]n|Pendiente|Notas internas|Para generar"


def sacar_interno(md_txt):
    """Saca del markdown lo que es de cocina: comentarios, bloques interno y secciones internas."""
    md_txt = re.sub(r"<!--\s*interno\s*-->.*?<!--\s*/interno\s*-->\n?", "", md_txt, flags=re.S)
    md_txt = re.sub(r"<!--.*?-->\n?", "", md_txt, flags=re.S)
    partes = re.split(r"(?m)^(?=##\s)", md_txt)
    vivas = [p for p in partes if not re.match(r"##\s+(?:[\d.]+\s*(?:bis\s*)?)?(?:" + SECCIONES_INTERNAS + r")", p)]
    md_txt = "".join(vivas)
    # Lo mismo para ### sueltos con esos nombres (hasta el próximo título del mismo nivel o mayor)
    return re.sub(r"(?ms)^###\s+(?:" + SECCIONES_INTERNAS + r").*?(?=^#{1,3}\s|\Z)", "", md_txt)


# Lo que no puede aparecer nunca en el sitio público (texto visible, títulos, descripciones).
FILTRACIONES = [
    (r"\bClaude\b|\bGemini\b|\bChatGPT\b|\bIA\b|\bprompt", "menciona a la IA"),
    (r"\bSanti(?:ago)?\b|\bAldana\b|\bjeremis", "nombre de una persona del proyecto"),
    (r"(?i)\b(?:a|sin|por) confirmar\b|confirmad[oa]s? por|propuesta de|propuso", "nota de trabajo"),
    (r"\bTODO\b|\bFIXME\b|\bXXX\b", "nota de trabajo"),
    (r"(?i)pendiente de (?:diseño|prueba|confirmar)|estilo común|<fecha>|\bplantilla\b", "nota de trabajo"),
    (r"\b[\w-]+\.(?:py|md|scad|css)\b|juegos/_|imprimibles/", "nombre de archivo del repo"),
    (r"(?i)\bestado:\s", "estado interno de la versión"),
    (r"\bbazas?\b|\babanico\b|la que manda", "término que en la mesa no se usa (se dice mano)"),
]


def revisar_filtraciones(salida, extra_ok=()):
    """Recorre el HTML generado y devuelve [(archivo, motivo, fragmento)] con lo que no debería verse."""
    malos = []
    for raiz, _, archivos in os.walk(salida):
        for a in archivos:
            if not a.endswith(".html"):
                continue
            ruta = os.path.join(raiz, a)
            h = open(ruta, encoding="utf-8").read()
            # el JS no se lee (los datos que lleva, como las bajadas, también salen en las páginas de cada juego)
            h = re.sub(r"(?s)<style.*?</style>|<script.*?</script>|<link[^>]*>", " ", h)
            # atributos que se leen (title, alt, content, aria-label) cuentan; los href/src no
            h = re.sub(r'\s(?:href|src|srcset|class|id|style|rel|type|media|name|property|data-[\w-]+)="[^"]*"', " ", h)
            texto = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r'<[^>]*\s(?:content|alt|title|aria-label)="([^"]*)"[^>]*>', r" \1 ", h)))
            texto = re.sub(r"\s+", " ", re.sub(r"https?://\S+", " ", texto))
            for patron, motivo in FILTRACIONES:
                for m in re.finditer(patron, texto):
                    frag = texto[max(0, m.start() - 50):m.end() + 50]
                    if not any(ok in frag for ok in extra_ok):
                        malos.append((os.path.relpath(ruta, salida), motivo, frag))
    return malos


def listas_ok(md_txt):
    """Python-Markdown es más estricto que GitHub: quiere línea en blanco antes de una lista y 4 espacios
    para las sublistas. Sin esto, "Dos opciones:\n- a\n- b" salía como un párrafo con guiones."""
    md_txt = re.sub(r"(?m)^ {1,3}(?=(?:[-*+]|\d+\.)\s)", "    ", md_txt)
    item = re.compile(r"^(?:\s*(?:[-*+]|\d+\.)\s|\s{2,}\S)")
    out, prev = [], ""
    for linea in md_txt.split("\n"):
        if re.match(r"(?:[-*+]|\d+\.)\s", linea) and prev.strip() and not item.match(prev) \
                and not prev.lstrip().startswith(("|", "#", ">")):
            out.append("")
        out.append(linea)
        prev = linea
    return "\n".join(out)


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
        version = re.split(r"\s*·?\s*Estado:", cita[1] if len(cita) > 1 else "")[0].strip(" ·")
        # Crédito a quien lo mandó por "Sugerí un juego" (el formulario promete agradecerle en las reglas)
        mando = re.search(r"Lo mandó:\s*\**([^*·.(]+?)\**\s*(?:\(|·|\.|$)", " ".join(cita[2:]))
        if mando:
            version += f" · Lo mandó {mando.group(1).strip()}: ¡gracias!"
        f, span = ficha(txt)
        cuerpo = txt
        if span:
            cuerpo = txt[:span[0]] + txt[span[1]:]
        cuerpo = re.sub(r"^#\s.*\n", "", cuerpo, count=1)
        cuerpo = re.sub(r"<!--\s*piltrafa:.*?-->\n?", "", cuerpo)
        cuerpo = re.sub(r"^(>.*\n)+", "", cuerpo.lstrip("\n"), count=1)
        cuerpo = listas_ok(sacar_interno(cuerpo))
        # PDFs: solo los de este juego (menos las versiones "sueltas" para Canva). El manualito plegable va primero.
        # El mazo de reglas de la baraja española (todos los juegos juntos) ya no se ofrece en cada juego.
        pdfs = []
        imp = os.path.join(JUEGOS, clave, "imprimibles")
        if os.path.isdir(imp):
            pdfs += sorted([(clave, x) for x in os.listdir(imp) if x.endswith(".pdf") and "sueltas" not in x],
                           key=lambda q: (not q[1].endswith("-manualito.pdf"), q[1]))
        meta.update(clave=clave, nombre=nombre, bajada=texto_plano(bajada), version=texto_plano(version),
                    ficha=f, cuerpo=cuerpo, pdfs=[q for q in pdfs if os.path.isfile(
                        os.path.join(JUEGOS, q[0], "imprimibles", q[1]))])
        juegos.append(meta)
    # Orden de presentación (no cambia el Nº de colección): primero los clásicos que todos conocen,
    # al final los propios o de nicho. Los juegos que no estén en la lista van después, por Nº.
    juegos.sort(key=lambda j: (ORDEN.index(j["clave"]) if j["clave"] in ORDEN else len(ORDEN), j["n"]))
    return juegos


def nota_imprimir(pdfs):
    """Cómo imprimir, según lo que haya: manualito plegable y/o tarjetas sueltas."""
    hay_man = any(n.endswith("-manualito.pdf") for _, n in pdfs)
    hay_tarj = any(not n.endswith("-manualito.pdf") for _, n in pdfs)
    out = ""
    if hay_man:
        out += ('<p class="nota"><b>Manualito:</b> imprimilo al <b>100 %</b> en A4 apaisado, de un solo lado. Cortá por las marcas, '
                'doblá al medio para atrás (con plasticola en barra queda firme) y después en zigzag. Cerrado queda del tamaño '
                'de una carta, para guardarlo al lado del mazo.</p>')
    if hay_tarj:
        out += ('<p class="nota"><b>Tarjetas:</b> A4, al <b>100 %</b> (sin "ajustar a la página"), con marcas de corte; '
                'los dorsos van en hojas aparte para doble faz, girando por el borde largo.</p>')
    return out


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


def contraste_txt(hexa):
    r, g, b = (int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lum = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    L = .2126 * lum(r) + .7152 * lum(g) + .0722 * lum(b)
    return "#F3ECDF" if L < .35 else "#1F1A17"


def jug_txt(js):
    """[2,3,4,6] → '2 a 4 o 6'; [2..12] → '2 o más'."""
    if js == [1]:
        return "1 (solitario)"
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


def pagina(titulo, cuerpo, raiz, extra_head="", clase="", acento="#1F1A17", ruta="", desc=COMPARTIR_TXT):
    og = (f'<meta name="description" content="{esc(desc)}">'
          f'<meta property="og:type" content="website"><meta property="og:site_name" content="Piltrafa">'
          f'<meta property="og:locale" content="es_AR">'
          f'<meta property="og:title" content="{esc(titulo)}"><meta property="og:description" content="{esc(desc)}">'
          f'<meta property="og:url" content="{SITIO}{ruta}"><meta property="og:image" content="{SITIO}iconos/og.png">'
          f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
          f'<meta name="twitter:card" content="summary_large_image">')
    return f"""<!DOCTYPE html>
<html lang="es-AR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(titulo)}</title>
{og}
<meta name="theme-color" content="#F3ECDF" media="(prefers-color-scheme: light)">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#1F1A17" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{raiz}marca.svg" type="image/svg+xml">
<link rel="manifest" href="{raiz}manifest.webmanifest">
<link rel="apple-touch-icon" href="{raiz}iconos/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Piltrafa">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="stylesheet" href="{raiz}fuentes/sello.css"><link rel="stylesheet" href="{raiz}fuentes/inter.css">
<link rel="stylesheet" href="{raiz}piltrafa.css?v={ASSET_V}">{extra_head}
</head><body class="{clase}" style="--ac:{acento}">{cuerpo}
<script src="{raiz}compartir.js?v={ASSET_V}" defer></script>
<script>if ("serviceWorker" in navigator) addEventListener("load", () => navigator.serviceWorker.register("{raiz}sw.js").catch(() => {{}}));</script>
</body></html>"""


def _asset_v():
    import hashlib
    h = hashlib.sha1()
    for n in ("piltrafa.css", "compartir.js", "sugerir.js", "pasatiempos.js", "miset.js"):
        h.update(open(os.path.join(AQUI, n), "rb").read())
    return h.hexdigest()[:8]


ASSET_V = _asset_v()


def boton_compartir(titulo, texto, url, etiqueta="Compartir", raiz=""):
    # La mesita de Piltrafa como ícono (negativo en modo oscuro). width/height fijos: aunque falle el CSS, queda chica.
    return (f'<button class="compartir" data-compartir data-titulo="{esc(titulo)}" data-texto="{esc(texto)}" '
            f'data-url="{esc(url)}"><picture><source srcset="{raiz}marca-negativo.svg" media="(prefers-color-scheme: dark)">'
            f'<img src="{raiz}marca.svg" alt="" width="22" height="22"></picture>{esc(etiqueta)}</button>')


def sets_por_jugador(j, h):
    """Juegos con una tarjeta por jugador: una tabla de reglas.md con columnas Set y Poder (y Color, Uso opcionales).
    Devuelve (botón, capa, datos) para el modo "Jugar con mi set" del celu, o ("", "") si el juego no tiene sets."""
    filas, cab = [], None
    for linea in j["cuerpo"].splitlines():
        if not linea.strip().startswith("|"):
            if filas:
                break
            cab = None
            continue
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if cab is None:
            cab = [texto_plano(c).lower() for c in celdas]
            if not ("set" in cab and "poder" in cab):
                cab = []
            continue
        if not cab or set(linea) <= set("|-: "):
            continue
        filas.append(dict(zip(cab, celdas)))
    if not filas:
        return "", ""
    sets = []
    for i, f in enumerate(filas):
        color = texto_plano(f.get("color", "")).strip()
        hexa = COLORES.get(color.lower(), j["acento"])
        nombre = re.sub(r"\s*\(.*?\)\s*$", "", texto_plano(f["set"])).strip()
        apodo = re.search(r"\((.*?)\)", texto_plano(f["set"]))
        sets.append({"id": re.sub(r"[^a-z0-9]+", "-", (color or nombre).lower()).strip("-") or str(i),
                     "nombre": nombre, "color": color + (f" · {apodo.group(1)}" if apodo else ""),
                     "poder": md_inline(f["poder"]), "uso": texto_plano(f.get("uso", "")),
                     "hex": hexa, "texto": contraste_txt(hexa), "dado": dado_svg(5, hexa, "dado ms-dado")})
    def tramo(patron, hasta):
        m = re.search(patron + r"(.*?)(?=" + hasta + r"|$)", h, re.S)
        return m.group(1).strip() if m else ""
    reglas = tramo(r"<h3[^>]*>Cómo se usan</h3>", r"<h[23]|<p><strong>Variante")
    puntos = tramo(r"<h2[^>]*>[^<]*Puntuaci[oó]n[^<]*</h2>", r"<h3[^>]*>Ejemplos|<h2")
    datos = {"juego": j["clave"], "nombre": j["nombre"], "sets": sets, "reglas": reglas, "puntos": puntos,
             "ayuda": "Todos tiran los mismos dados comunes. Cada uno elige un set y ese es su poder toda la partida."}
    boton = '<button class="miset-boton" id="miset-abrir" type="button">Jugar con mi set</button>'
    js_datos = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
    capa = ('<div id="miset" class="miset" hidden role="dialog" aria-label="Mi set"></div>'
            f'<script type="application/json" id="sets-datos">{js_datos}</script>'
            f'<script src="../miset.js?v={ASSET_V}" defer></script>')
    return boton, capa


def pagina_juego(j, claves):
    md = markdown.Markdown(extensions=["tables", "sane_lists", "toc"], extension_configs={"toc": {"toc_depth": "2"}})
    h = md.convert(j["cuerpo"])
    h = dados_en_tablas(enlaces(h, j, claves))
    indice = "".join(f'<li><a href="#{t["id"]}">{esc(t["name"])}</a></li>' for t in md.toc_tokens)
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
            if nombre.endswith("-manualito.pdf"):
                hojas_n = len(re.findall(rb"/Type\s*/Page\b", open(os.path.join(JUEGOS, carpeta, "imprimibles", nombre), "rb").read()))
                t, d = ("Manualito plegable", f"Las reglas de {j['nombre']} en un acordeón tamaño naipe · "
                        f"{hojas_n} hoja{'s' if hojas_n > 1 else ''} A4 apaisada{'s' if hojas_n > 1 else ''}, de un solo lado")
            kb = f'{os.path.getsize(os.path.join(JUEGOS, carpeta, "imprimibles", nombre)) // 1024:,}'.replace(",", ".")
            items.append(f'<a class="pdf" href="../pdf/{nombre}" download><span class="pdf-ic">PDF</span>'
                         f'<span><b>{esc(t)}</b><small>{esc(d)}{" · " if d else ""}{kb} KB</small></span></a>')
        pdfs = (f'<section id="imprimir" class="imprimir"><h2>Para imprimir</h2>{"".join(items)}'
                + nota_imprimir(j["pdfs"]) + '</section>')
    ms_boton, ms_capa = sets_por_jugador(j, h)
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
  {ms_boton}
  {'<a class="boton-imp" href="#imprimir">🖨 Material para imprimir</a>' if j['pdfs'] else ''}
  <details class="toc"><summary>Índice de las reglas</summary><ol>{indice}</ol></details>
  <article>{h}</article>
  {pdfs}
  <p class="version">{esc(j['version'])}</p>
</main>
<div class="compartir-fila">{boton_compartir(f"{j['nombre']}: reglas en Piltrafa", f"Mirá las reglas de {j['nombre']} en Piltrafa. " + GANCHO, SITIO + j['clave'] + "/", "Compartir estas reglas", "../")}</div>
<footer class="pie"><a href="../">← Todos los juegos de Piltrafa</a><br>{credito("../")}</footer>{ms_capa}"""
    return pagina(f"{j['nombre']} · reglas · Piltrafa", cuerpo, "../", clase="pag-juego", acento=j["acento"],
                  ruta=j["clave"] + "/", desc=j["bajada"])


def pagina_indice(juegos):
    logo = ('<picture class="logo"><source srcset="logo-negativo.svg" media="(prefers-color-scheme: dark)">'
            '<img src="logo-positivo.svg" alt="Piltrafa"></picture>')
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
    <p class="gancho">¿No sabés a qué jugar? <b>No seas una piltrafa.</b></p>
    <p class="intro">Juegos para jugar con lo que haya en la mesa: <b>un mazo de cartas, unos dados, papel y lapicera</b>.
    Reglas completas para leer acá mismo y tarjetas tamaño naipe para imprimir y guardar con el mazo.</p>
    <button class="grande" data-ir="mesa">¿Qué tenés para jugar? →</button>
    <a class="discreto" href="#todos" data-ver-todos>o mirá todos los juegos</a>
    <div id="instalar" hidden></div>
    {boton_compartir("Piltrafa · juegos de mesa caseros", COMPARTIR_TXT, SITIO, "Compartir Piltrafa")}
    <a class="discreto" href="pasatiempos/">¿Para uno solo? Sudokus y sopas de letras para imprimir →</a>
    <a class="discreto" href="sugerir/">¿Conocés otro juego? Sugerilo →</a>
  </section>
  <section class="pregunta" id="q" hidden></section>
  <section class="resultados" id="r" hidden></section>
  <section class="todos" id="todos"></section>
</main>
<footer class="pie"><picture><source srcset="marca-negativo.svg" media="(prefers-color-scheme: dark)"><img src="marca.svg" alt=""></picture> Piltrafa · juegos de mesa caseros<br>{credito()}</footer>
<script>const JUEGOS = {json.dumps(datos, ensure_ascii=False)};</script>
<script>{js}</script>"""
    return pagina("Piltrafa · juegos de mesa caseros", cuerpo, "", clase="pag-indice")


def pagina_aviso():
    cuerpo = f"""
<header class="cinta" style="--ac:#1F1A17;--ac-t:#F3ECDF">
  <a href="../" class="volver" aria-label="Volver al índice">‹</a>
  <a href="../" class="sello-mini"><img src="../marca.svg" alt="">PILTRAFA</a>
</header>
<main class="reglas aviso">
  <h1>Aviso legal</h1>
  <p class="bajada">Piltrafa · juegos de mesa caseros es un proyecto de <b>Imprezwag</b>. © 2026 Imprezwag.</p>
  <article>
  <h2>Marca</h2>
  <p><b>Piltrafa™</b>, el logotipo, la mesita (el naipe y el dado) y el sello son marca de Imprezwag. No se pueden usar para
  identificar otros productos ni para presentar una obra derivada como oficial.</p>
  <h2>Reglas e imprimibles</h2>
  <p>Los textos de las reglas, las tarjetas, los mazos, las planillas y los diseños 3D se comparten con licencia
  <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es">Creative Commons BY-NC-SA 4.0</a>. Eso quiere decir que:</p>
  <ul>
    <li><b>Podés</b> imprimirlos, jugar con ellos, compartirlos y adaptarlos para tu mesa.</li>
    <li><b>Citá la fuente:</b> "Piltrafa · Imprezwag", con el link a este sitio.</li>
    <li><b>No se venden</b>, ni impresos ni en digital.</li>
    <li>Si los modificás y los compartís, va con la <b>misma licencia</b>.</li>
  </ul>
  <h2>Código y tipografías</h2>
  <p>El código del sitio y de los generadores es <a href="https://github.com/Imprezwag/piltrafa/blob/main/LICENSE">licencia MIT</a>.
  Las tipografías (Fraunces, Archivo Narrow, Inter, Cinzel y EB Garamond) son de sus autores, con licencia
  <a href="https://openfontlicense.org/">SIL Open Font License 1.1</a>.</p>
  <h2>Juegos tradicionales y nombres de terceros</h2>
  <p>Los juegos tradicionales, como el Truco, la Escoba, el Chinchón, la Generala o el Póker, son de <b>dominio público</b>:
  lo que es de Piltrafa es la forma de contar las reglas y el diseño de las piezas, no el juego.
  Los nombres de juegos, productos o marcas de terceros que aparecen como referencia (por ejemplo Amnesia, Farkle o
  Kingdom Come: Deliverance) pertenecen a sus dueños, y Piltrafa no tiene relación con ellos.</p>
  <h2>Sin garantía</h2>
  <p>Todo se comparte como está, para jugar en casa. Si encontrás un error en una regla, contanos en el
  <a href="https://github.com/Imprezwag/piltrafa">repositorio</a>.</p>
  </article>
</main>
<footer class="pie"><a href="../">← Todos los juegos de Piltrafa</a><br>{credito("../")}</footer>"""
    return pagina("Aviso legal · Piltrafa", cuerpo, "../", clase="pag-juego", ruta="aviso-legal/",
                  desc="Marca, licencias y créditos de Piltrafa · juegos de mesa caseros.")


def pagina_sugerir():
    def campo(nombre, titulo, ayuda, ejemplo, filas=4, req=False):
        return (f'<label class="campo"><b>{titulo}{" *" if req else ""}</b><small>{ayuda}</small>'
                f'<textarea name="{nombre}" rows="{filas}" placeholder="{esc(ejemplo)}"></textarea></label>')
    mats = [("esp40", "Mazo español de 40"), ("esp50", "Mazo español de 50"), ("poker", "Mazo de póker"),
            ("d6", "Dados comunes (6 caras)"), ("colores", "Dados de colores"), ("rol", "Dados de rol"),
            ("papel", "Papel y lapicera"), ("fichas", "Fichas, porotos o monedas"), ("tablero", "Tablero o algo para dibujar")]
    chips = "".join(f'<label class="tilde"><input type="checkbox" name="material" value="{v}"><span>{t}</span></label>' for v, t in mats)
    cuerpo = f"""
<header class="cinta" style="--ac:#1F1A17;--ac-t:#F3ECDF">
  <a href="../" class="volver" aria-label="Volver al índice">‹</a>
  <a href="../" class="sello-mini"><img src="../marca.svg" alt="">PILTRAFA</a>
</header>
<main class="reglas sugerir">
  <h1>Sugerí un juego</h1>
  <p class="bajada">¿Conocés uno que se juegue con cartas, dados, papel o lo que haya en la casa? Contalo acá como si se lo
  explicaras a alguien que nunca lo jugó. Sale ordenado igual que las reglas de Piltrafa.</p>
  <p class="sub">Solo el nombre, qué se necesita, el objetivo, el turno y cómo se gana son importantes. Lo demás, si lo sabés.
  Lo que escribas queda en este teléfono o compu hasta que lo mandes.</p>
  <form id="sug" autocomplete="off">
    <fieldset><legend>1 · El juego</legend>
      <label class="campo"><b>Nombre *</b><small>Como le dicen ustedes.</small><input name="nombre" required placeholder="Ej.: Culo sucio, La guerra, Dudo"></label>
      <label class="campo"><b>En una línea, qué tipo de juego es</b><small>De velocidad, de mentir, de sumar puntos, de ganar manos…</small><input name="linea" placeholder="Ej.: de mentir con los dados, gana el último que queda"></label>
      <label class="campo"><b>¿De dónde sale?</b><select name="origen"><option value="">Elegí</option>
        <option>Tradicional, se juega en todos lados</option><option>De mi familia o mi grupo, con reglas propias</option>
        <option>Lo inventamos nosotros</option><option>Es de un juego que se vende y lo adaptamos</option></select></label>
    </fieldset>
    <fieldset><legend>2 · Qué se necesita *</legend>
      <div class="tildes">{chips}</div>
      <label class="campo" id="cuantos-d6" hidden><b>¿Cuántos dados de 6?</b><input name="d6" inputmode="numeric" placeholder="Ej.: 5"></label>
      <label class="campo"><b>¿Algo más?</b><input name="otro" placeholder="Ej.: un vaso para tirar los dados, un reloj"></label>
      <div class="fila3">
        <label class="campo"><b>Mínimo</b><small>jugadores</small><input name="jmin" inputmode="numeric" placeholder="2"></label>
        <label class="campo"><b>Máximo</b><small>jugadores</small><input name="jmax" inputmode="numeric" placeholder="6"></label>
        <label class="campo"><b>Duración</b><small>aprox.</small><input name="duracion" placeholder="20 min"></label>
      </div>
      <label class="campo"><b>Edad</b><small>Si hay que saber sumar, mentir bien, etc.</small><input name="edad" placeholder="Ej.: desde 8 años"></label>
    </fieldset>
    <fieldset><legend>3 · Cómo se juega</legend>
      {campo("objetivo", "Objetivo", "Qué hay que lograr para ganar, en una o dos frases.", "Ej.: quedarse sin cartas antes que los demás.", 2, True)}
      {campo("prep", "Preparación", "Cuántas cartas se reparten, quién empieza, qué va en la mesa.", "Ej.: se reparten 5 cartas a cada uno, se da vuelta una y el resto queda boca abajo como pozo. Empieza el de la derecha del que reparte.")}
      {campo("turno", "Un turno, paso a paso", "Qué hace el que juega y qué pasa después. Usá una línea por paso.", "Ej.:\n1. Tirás una carta del mismo palo o número que la de arriba.\n2. Si no tenés, robás del pozo.\n3. Pasa al siguiente.", 6, True)}
      {campo("puntos", "Puntos, cartas especiales o combinaciones", "Cuánto vale cada cosa. Si no hay, dejalo vacío.", "Ej.: el 2 hace robar dos al siguiente. Escalera = 50 puntos.")}
      {campo("fin", "Fin de la partida y cómo se gana", "Cuándo termina y quién gana. Qué pasa si hay empate.", "Ej.: el primero que llega a 100. Si empatan, juegan una mano más.", 3, True)}
      {campo("variantes", "Variantes y reglas de la casa", "Cómo lo juegan distinto en otros lados, o reglas opcionales.", "Ej.: en mi casa el que pierde baraja la próxima.", 3)}
      {campo("notas", "Algo más", "Trucos, dudas, de dónde lo sacaste, si no te acordás de una parte.", "", 2)}
    </fieldset>
    <fieldset><legend>4 · ¿Quién lo manda?</legend>
      <label class="campo"><b>Tu nombre o apodo</b><small>Opcional, para agradecerte en las reglas.</small><input name="quien" placeholder="Ej.: el Colo"></label>
    </fieldset>
    <button class="grande" type="submit">Ver cómo queda →</button>
    <button class="discreto" type="button" data-sug-borrar>Borrar todo y empezar de nuevo</button>
  </form>
  <section id="sug-salida" class="sug-salida" hidden></section>
</main>
<footer class="pie"><a href="../">← Todos los juegos de Piltrafa</a><br>{credito("../")}</footer>
<script src="../sugerir.js?v={ASSET_V}" defer></script>"""
    return pagina("Sugerí un juego · Piltrafa", cuerpo, "../", clase="pag-juego", ruta="sugerir/",
                  desc="¿Conocés un juego con cartas, dados o papel? Mandá las reglas para sumarlo a Piltrafa.")


def pagina_pasatiempos():
    """Sudokus y sopas de letras armados en el navegador (pasatiempos.js), 2 por A4, con soluciones al final."""
    def radios(nombre, ops, marcado):
        return "".join(f'<label class="tilde"><input type="radio" name="{nombre}" value="{v}"{" checked" if v == marcado else ""}><span>{t}</span></label>'
                       for v, t in ops)
    cuerpo = f"""
<header class="cinta" style="--ac:#3D4450;--ac-t:#F3ECDF">
  <a href="../" class="volver" aria-label="Volver al índice">‹</a>
  <a href="../" class="sello-mini"><img src="../marca.svg" alt="">PILTRAFA</a>
</header>
<main class="reglas pasatiempos">
  <h1>Pasatiempos</h1>
  <p class="bajada">Para cuando no hay con quién jugar: <b>sudokus y sopas de letras</b> nuevos cada vez, armados acá mismo.
  Elegí, tocá <b>Imprimir</b> y salen 2 por hoja A4 (se corta al medio), con las soluciones al final.</p>
  <form id="pt-form" autocomplete="off">
    <fieldset><legend>Qué querés</legend>
      <div class="tildes">{radios("tipo", [("sudoku", "Sudoku"), ("sopa", "Sopa de letras"), ("mezcla", "Uno y uno")], "sudoku")}</div>
    </fieldset>
    <fieldset><legend>Dificultad</legend>
      <div class="tildes">{radios("nivel", [("facil", "Fácil"), ("medio", "Medio"), ("dificil", "Difícil")], "facil")}</div>
    </fieldset>
    <fieldset id="pt-tema"><legend>Tema de la sopa</legend>
      <label class="campo"><b>Tema</b><select name="tema"></select></label>
      <label class="campo"><b>O tus propias palabras</b><small>Separadas por coma. Si escribís, se usan estas en lugar del tema.</small>
        <textarea name="propias" rows="2" placeholder="Ej.: abuela, mate, verano, pileta, bicicleta, sandía"></textarea></label>
    </fieldset>
    <fieldset><legend>Cuántas hojas</legend>
      <label class="campo"><select name="hojas">{"".join(f'<option value="{n}">{n} hoja{"s" if n > 1 else ""} ({2 * n} pasatiempos)</option>' for n in range(1, 6))}</select></label>
    </fieldset>
    <button class="grande" type="button" id="pt-imprimir">🖨 Imprimir</button>
    <button class="grande sec" type="submit">↻ Armar otros</button>
  </form>
  <div id="pt-salida" class="pt-salida"></div>
  <section class="mas">
  <h2>¿Querés más?</h2>
  <p class="sub">Sitios gratis con montones de pasatiempos ya hechos (no son de Piltrafa, tienen su propia publicidad):</p>
  <ul>
    <li><a href="https://cvc.cervantes.es/ensenanza/pasatiempos/">Instituto Cervantes</a>: crucigramas, sopas de letras y juegos de lógica en castellano.</li>
    <li><a href="https://www.pasatiempos10.com/pasatiempos-gratis/">Pasatiempos10</a>: crucigramas, sopas y sudokus en PDF para imprimir.</li>
    <li><a href="https://quiz.es/juegos-online/">iQuiz</a>: crucigramas, sudokus, sopas y jeroglíficos, con descargas.</li>
    <li><a href="https://elpais.com/juegos/">Juegos de El País</a>: crucigrama, sudoku y sopa del día, para jugar online.</li>
    <li><a href="https://www.chiark.greenend.org.uk/~sgtatham/puzzles/">Colección de Simon Tatham</a>: 40 acertijos de lógica, sin publicidad (en inglés).</li>
  </ul>
  </section>
</main>
<footer class="pie"><a href="../">← Todos los juegos de Piltrafa</a><br>{credito("../")}</footer>
<script src="../pasatiempos.js?v={ASSET_V}" defer></script>"""
    return pagina("Pasatiempos · Piltrafa", cuerpo, "../", clase="pag-juego", acento="#3D4450", ruta="pasatiempos/",
                  desc="Sudokus y sopas de letras nuevos cada vez, para imprimir y resolver con lápiz.")


def app(juegos):
    """App instalable (PWA): manifest, íconos y service worker que guarda todo menos los PDF para usar sin internet."""
    import hashlib
    shutil.copytree(os.path.join(AQUI, "iconos"), os.path.join(SALIDA, "iconos"))
    manifest = {
        "name": "Piltrafa · juegos de mesa caseros", "short_name": "Piltrafa", "lang": "es-AR",
        "description": "Qué jugar con lo que hay a mano: reglas de juegos con cartas, dados y papel.",
        "start_url": "./", "scope": "./", "display": "standalone", "orientation": "portrait",
        "background_color": "#F3ECDF", "theme_color": "#F3ECDF",
        "icons": [{"src": "iconos/icono-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "iconos/icono-512.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "iconos/icono-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
        "shortcuts": [{"name": j["nombre"], "url": f'{j["clave"]}/'} for j in juegos[:4]],
    }
    json.dump(manifest, open(os.path.join(SALIDA, "manifest.webmanifest"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    archivos = []
    for raiz, _, nombres in os.walk(SALIDA):
        for n in nombres:
            rel = os.path.relpath(os.path.join(raiz, n), SALIDA).replace(os.sep, "/")
            if rel.startswith("pdf/") or rel in ("sw.js", ".nojekyll"):
                continue
            if rel in ("piltrafa.css", "compartir.js", "sugerir.js", "pasatiempos.js", "miset.js"):
                rel += "?v=" + ASSET_V  # igual que en las páginas: así nunca queda un estilo viejo guardado
            archivos.append("./" if rel == "index.html" else rel[:-len("index.html")] if rel.endswith("/index.html") else rel)
    archivos.sort()
    h = hashlib.sha1()
    for a in archivos:
        a = a.split("?")[0]
        f = os.path.join(SALIDA, a if not a.endswith("/") else a + "index.html") if a != "./" else os.path.join(SALIDA, "index.html")
        h.update(open(f, "rb").read())
    sw = open(os.path.join(AQUI, "sw.js"), encoding="utf-8").read()
    sw = sw.replace("__VERSION__", h.hexdigest()[:10]).replace("__ARCHIVOS__", json.dumps(archivos))
    open(os.path.join(SALIDA, "sw.js"), "w", encoding="utf-8").write(sw)


def main():
    juegos = cargar()
    claves = {j["clave"] for j in juegos}
    if os.path.isdir(SALIDA):
        shutil.rmtree(SALIDA)
    os.makedirs(os.path.join(SALIDA, "pdf"))
    shutil.copytree(os.path.join(ESTILO, "fuentes"), os.path.join(SALIDA, "fuentes"),
                    ignore=shutil.ignore_patterns("taberna.css", "*.md"))
    svg = os.path.join(ESTILO, "marca", "svg")
    for origen, destino in (("piltrafa-marca-positivo", "marca"), ("piltrafa-marca-negativo", "marca-negativo"),
                            ("piltrafa-vertical-positivo", "logo-positivo"), ("piltrafa-vertical-negativo", "logo-negativo")):
        shutil.copy(os.path.join(svg, origen + ".svg"), os.path.join(SALIDA, destino + ".svg"))
    shutil.copy(os.path.join(AQUI, "piltrafa.css"), SALIDA)
    shutil.copy(os.path.join(AQUI, "compartir.js"), SALIDA)
    shutil.copy(os.path.join(AQUI, "sugerir.js"), SALIDA)
    shutil.copy(os.path.join(AQUI, "pasatiempos.js"), SALIDA)
    shutil.copy(os.path.join(AQUI, "miset.js"), SALIDA)
    open(os.path.join(SALIDA, "costado.svg"), "w", encoding="utf-8").write(costado_svg())
    for j in juegos:
        os.makedirs(os.path.join(SALIDA, j["clave"]))
        open(os.path.join(SALIDA, j["clave"], "index.html"), "w", encoding="utf-8").write(pagina_juego(j, claves))
        for carpeta, nombre in j["pdfs"]:
            shutil.copy(os.path.join(JUEGOS, carpeta, "imprimibles", nombre), os.path.join(SALIDA, "pdf", nombre))
    open(os.path.join(SALIDA, "index.html"), "w", encoding="utf-8").write(pagina_indice(juegos))
    os.makedirs(os.path.join(SALIDA, "aviso-legal"))
    open(os.path.join(SALIDA, "aviso-legal", "index.html"), "w", encoding="utf-8").write(pagina_aviso())
    os.makedirs(os.path.join(SALIDA, "sugerir"))
    open(os.path.join(SALIDA, "sugerir", "index.html"), "w", encoding="utf-8").write(pagina_sugerir())
    os.makedirs(os.path.join(SALIDA, "pasatiempos"))
    open(os.path.join(SALIDA, "pasatiempos", "index.html"), "w", encoding="utf-8").write(pagina_pasatiempos())
    open(os.path.join(SALIDA, ".nojekyll"), "w").close()
    app(juegos)
    malos = revisar_filtraciones(SALIDA)
    if malos:
        print(f"\n✗ Se colaron {len(malos)} textos internos en el sitio (arreglá el reglas.md o marcalo como interno):")
        for ruta, motivo, frag in malos:
            print(f"  {ruta}: {motivo}: …{frag}…")
        sys.exit(1)
    print(f"Sitio en {SALIDA}: {len(juegos)} juegos · sin textos internos")


if __name__ == "__main__":
    main()
