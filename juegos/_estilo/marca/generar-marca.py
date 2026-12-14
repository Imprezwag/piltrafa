# -*- coding: utf-8 -*-
# Manual de marca de Piltrafa + logos en SVG (texto convertido a curvas, listos para Canva).
# Uso: python3 generar-marca.py      (requiere: pip install fonttools brotli; Chrome para el PDF)
# Salida en esta carpeta: svg/*.svg, manual-de-marca.html/.pdf
import sys, os, re, io, base64, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
import estilo as E
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

# ---------------------------------------------------------------- fuentes → curvas
_css = open(os.path.join(AQUI, "..", "fuentes", "sello.css")).read()
_VAR = {fam: base64.b64decode(d) for fam, d in re.findall(r"font-family: '([^']+)'.*?base64,([A-Za-z0-9+/=]+)", _css, re.S)}
_cache = {}
def fuente(fam, wght, opsz=None):
    k = (fam, wght, opsz)
    if k not in _cache:
        f = TTFont(io.BytesIO(_VAR[fam]))
        loc = {"wght": wght}
        if opsz: loc["opsz"] = opsz
        _cache[k] = instancer.instantiateVariableFont(f, loc)
    return _cache[k]

def _glifo(f, ch):
    gs = f.getGlyphSet(); cmap = f.getBestCmap()
    name = cmap.get(ord(ch), ".notdef")
    return gs, name, f["hmtx"][name][0]

def ancho(texto, f, size, track=0):
    upm = f["head"].unitsPerEm
    return sum(_glifo(f, c)[2] for c in texto) * size / upm + track * size * max(len(texto) - 1, 0)

def glifo_path(f, ch, x, y, size, rot=0, cx=0, cy=0):
    """Path de un glifo con la línea de base en (x, y). rot rota alrededor de (cx, cy)."""
    gs, name, adv = _glifo(f, ch)
    s = size / f["head"].unitsPerEm
    pen = SVGPathPen(gs)
    gs[name].draw(TransformPen(pen, (s, 0, 0, -s, 0, 0)))
    d = pen.getCommands()
    if not d: return ""
    tr = f'translate({x:.2f} {y:.2f})'
    if rot: tr = f'rotate({rot:.3f} {cx:.2f} {cy:.2f}) ' + tr
    return f'<path transform="{tr}" d="{d}"/>'

def texto(t, f, size, x, y, track=0, anchor="start"):
    w = ancho(t, f, size, track)
    if anchor == "middle": x -= w / 2
    out, upm = [], f["head"].unitsPerEm
    for c in t:
        out.append(glifo_path(f, c, x, y, size))
        x += _glifo(f, c)[2] * size / upm + track * size
    return "".join(out)

def texto_arco(t, f, size, cx, cy, r, track=0, abajo=False):
    """Texto centrado sobre un arco: arriba se lee de izquierda a derecha por fuera; abajo, también."""
    upm = f["head"].unitsPerEm
    adv = [_glifo(f, c)[2] * size / upm for c in t]
    total = sum(adv) + track * size * (len(t) - 1)
    span = math.degrees(total / r)
    out, pos = [], 0
    cap = size * .7
    for c, a in zip(t, adv):
        mid = pos + a / 2
        ang = (mid / total - .5) * span
        if not abajo:
            out.append(glifo_path(f, c, cx - a / 2, cy - r + cap / 2, size, ang, cx, cy))
        else:
            out.append(glifo_path(f, c, cx - a / 2, cy + r + cap / 2, size, -ang, cx, cy))
        pos += a + track * size
    return "".join(out)

# ---------------------------------------------------------------- piezas
FR = lambda: fuente("Fraunces", 800, 144)
AN = lambda: fuente("Archivo Narrow", 600)

def g_marca(tinta, papel):
    return re.sub(r"^<svg[^>]*>|</svg>$", "", E.marca(40, tinta, papel, unidad="px"))

def svg_marca(tinta, papel, fondo=None):
    bg = f'<rect width="40" height="40" fill="{fondo}"/>' if fondo else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">{bg}{g_marca(tinta, papel)}</svg>'

def svg_sello(tinta, papel, fondo=None):
    bg = f'<rect width="100" height="100" fill="{fondo}"/>' if fondo else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{bg}'
            f'<circle cx="50" cy="50" r="47" fill="{papel}" stroke="{tinta}" stroke-width="2.2"/>'
            f'<circle cx="50" cy="50" r="27" fill="none" stroke="{tinta}" stroke-width="1"/>'
            f'<g fill="{tinta}">{texto_arco(E.SELLO.upper(), FR(), 13.5, 50, 50, 36, .14)}'
            f'{texto_arco(E.BAJADA.upper(), AN(), 6.8, 50, 50, 39.5, .2, abajo=True)}</g>'
            f'<circle cx="11" cy="50" r="1.6" fill="{tinta}"/><circle cx="89" cy="50" r="1.6" fill="{tinta}"/>'
            f'<g transform="translate(30 30)">{g_marca(tinta, papel)}</g></svg>')

def track_al_ancho(t, f, size, objetivo):
    """Espaciado (en em) para que el texto t mida justo `objetivo` de punta a punta."""
    return (objetivo - ancho(t, f, size, 0)) / (size * max(len(t) - 1, 1))

# Bajada (v0.3, corrección de Aldana en Canva, 14/12): va al ancho justo del nombre y más pegada a él.
def svg_logotipo(tinta, papel, fondo=None, bajada=True):
    f, a = FR(), AN()
    wn = ancho(E.SELLO, f, 44, -.01)
    W = 58 + wn + 6
    H = 60 if bajada else 52
    bg = f'<rect width="{W:.1f}" height="{H}" fill="{fondo}"/>' if fondo else ""
    tb = track_al_ancho(E.BAJADA.upper(), a, 10.5, wn)
    b = f'<g fill="{tinta}">{texto(E.BAJADA.upper(), a, 10.5, 60, 53, tb)}</g>' if bajada else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H}">{bg}'
            f'<g transform="translate(2 6) scale(1.2)">{g_marca(tinta, papel)}</g>'
            f'<g fill="{tinta}">{texto(E.SELLO, f, 44, 58, 41, -.01)}</g>{b}</svg>')

def svg_vertical(tinta, papel, fondo=None, bajada=True):
    f, a = FR(), AN()
    wn = ancho(E.SELLO, f, 40, -.01)
    W = max(wn, 64) + 8; H = 123 if bajada else 114
    bg = f'<rect width="{W:.1f}" height="{H}" fill="{fondo}"/>' if fondo else ""
    tb = track_al_ancho(E.BAJADA.upper(), a, 8.6, wn)
    b = f'<g fill="{tinta}">{texto(E.BAJADA.upper(), a, 8.6, W/2, 115, tb, "middle")}</g>' if bajada else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H}">{bg}'
            f'<g transform="translate({W/2-34:.1f} 0) scale(1.7)">{g_marca(tinta, papel)}</g>'
            f'<g fill="{tinta}">{texto(E.SELLO, f, 40, W/2, 104, -.01, "middle")}</g>{b}</svg>')

VARIANTES = {  # nombre: (tinta, papel, fondo)
    "positivo": (E.TINTA, E.PAPEL, None),
    "negativo": (E.PAPEL, E.TINTA, E.TINTA),
    "una-tinta-negro": ("#000000", "#FFFFFF", None),
}
os.makedirs(os.path.join(AQUI, "svg"), exist_ok=True)
SVGS = {}
for v, (t, p, fd) in VARIANTES.items():
    for pieza, fn in (("logotipo", svg_logotipo), ("vertical", svg_vertical), ("sello", svg_sello), ("marca", svg_marca)):
        nombre = f"piltrafa-{pieza}-{v}.svg"
        s = fn(t, p, fd); SVGS[nombre] = s
        open(os.path.join(AQUI, "svg", nombre), "w").write(s)

def inl(s, w=None, h=None):
    """SVG en línea dentro del HTML, con tamaño en mm."""
    st = (f"width:{w}mm;" if w else "") + (f"height:{h}mm;" if h else "")
    return s.replace("<svg ", f'<svg style="{st}display:block" ', 1)

# ---------------------------------------------------------------- manual
TAB = E.tema("taberna", "Dados de Taberna", 1, acento="#7A2E1F", acento2="#C9952B", fondo="#F1E4C6", tinta="#3B2614",
             fuente_titulo="'Cinzel', serif", fuente_texto="'EB Garamond', serif", fuentes=["taberna"])
DASH = E.tema("dash", "Dash", 2, acento="#1C2233", acento2="#E0503A", fondo="#F6F0E4", tinta="#1C2233",
              fuente_titulo="'Fraunces', serif", fuente_texto="'Inter', sans-serif", fuentes=["inter"])
POK = E.tema("poker", "Póker", 3, acento="#1E5A43", acento2="#B8322E",
             fuente_titulo="'Fraunces', serif", fuente_texto="'Inter', sans-serif", fuentes=["inter"])
JUEGOS = [TAB, DASH, POK]

def pagina(n, titulo, cuerpo, clase=""):
    return (f'<section class="hoja mm {clase}"><div class="mm-in">'
            f'<div class="mm-cab"><span>{E.marca(4.2)} Piltrafa · Manual de marca</span><span>{n:02d}</span></div>'
            f'<div class="mm-h">{titulo}</div>{cuerpo}</div></section>')

def sw(c, n, nota="", claro=False):
    return (f'<div class="sw"><div class="sw-c" style="background:{c};{"box-shadow:inset 0 0 0 .3mm #cfc4b0" if claro else ""}"></div>'
            f'<b>{n}</b><span>{c}</span><span>{nota}</span></div>')

def mal(svg, txt, estilo=""):
    return f'<div class="mal"><div class="mal-v" style="{estilo}">{svg}</div><div class="mal-x">✕</div><span>{txt}</span></div>'

LOGO_POS = inl(SVGS["piltrafa-logotipo-positivo.svg"], w=70)
P = []

# 1 · portada
P.append('<section class="hoja mm portada"><div class="pt-mantel"></div><div class="pt-in">'
         f'{inl(SVGS["piltrafa-vertical-positivo.svg"], w=72)}'
         '<div class="pt-t">Manual de marca</div><div class="pt-s">Identidad editorial · versión 0.3 · diciembre 2026</div>'
         '</div></section>')

# 2 · qué es
P.append(pagina(2, "Qué es Piltrafa",
    '<div class="dos"><div><p class="lead">Piltrafa es la editorial casera de nuestros juegos de mesa: juegos que se arman con lo que hay a mano '
    '(un mazo español o de póker, unos dados, papel y lapicera) y unas tarjetas impresas en casa.</p>'
    '<p>El nombre es rioplatense y se ríe un poco de sí mismo: nada de cajas brillantes, juegos que se gastan de tanto usarlos, '
    'que pasan de mano en mano y se juegan en la sobremesa.</p>'
    f'<div class="sub">Slogan</div><p class="lead"><b>“{E.SLOGAN}”</b></p>'
    '<p>Va suelto (portada del sitio, al compartir, tapa de la caja, portadas), nunca pegado al logotipo.</p></div>'
    '<div><div class="sub">Personalidad</div><ul class="lst">'
    '<li><b>Casera, no improvisada.</b> Hecha en casa pero prolija: retícula, márgenes y tipografía cuidados.</li>'
    '<li><b>Con humor.</b> El nombre y algunos títulos juegan; las reglas, nunca: son claras.</li>'
    '<li><b>De mesa.</b> El mantel a cuadros, el naipe y el dado son nuestras imágenes.</li>'
    '<li><b>Cada juego con su color.</b> La marca es monocroma y le deja el color a cada juego.</li></ul></div></div>'
    '<div class="sub">Voz</div><div class="tres">'
    '<div class="caja2"><b>Voseo rioplatense</b><br>“Robá del mazo”, “cantá ¡Dash!”, “plantate”.</div>'
    '<div class="caja2"><b>Frases cortas</b><br>Una acción por línea. Primero el verbo.</div>'
    '<div class="caja2"><b>Números en cifras</b><br>“2 cartas”, “+10”, “6 o menos”. Fáciles de ver en la mesa.</div></div>'))

# 3 · marca
P.append(pagina(3, "La marca",
    '<div class="tres">'
    f'<div class="pz"><div class="pz-v">{inl(SVGS["piltrafa-marca-positivo.svg"], w=30)}</div><b>La mesita</b><span>Un naipe y un dado apoyados, usados pero no rotos: la carta con la punta comida y un pliegue; el dado entero, con el 3 despintado y rayitas de uso. Va en la cinta de cada tarjeta. Desde 3 mm.</span></div>'
    f'<div class="pz"><div class="pz-v">{inl(SVGS["piltrafa-vertical-positivo.svg"], w=34)}</div><b>El logotipo (principal)</b><span>Mesita arriba y PILTRAFA abajo. Para portadas, manuales y la caja. Desde 20 mm de ancho.</span></div>'
    f'<div class="pz"><div class="pz-v">{inl(SVGS["piltrafa-sello-positivo.svg"], w=42)}</div><b>El sello</b><span>Para dorsos, planillas y cierres. Desde 15 mm (por debajo, usar la mesita).</span></div>'
    '</div>'
    '<div class="sub">Versión horizontal y área de respeto</div><div class="dos al">'
    f'<div class="resp"><div class="resp-in">{inl(SVGS["piltrafa-logotipo-positivo.svg"], w=80)}</div></div>'
    '<ul class="lst"><li>El espacio libre alrededor es <b>la altura del dado</b> de la mesita (marcado en punteado).</li>'
    '<li>Dos armados: <b>vertical</b> (principal, mesita arriba y nombre abajo) y <b>horizontal</b> (mesita a la izquierda), para espacios bajos y anchos.</li>'
    '<li>La bajada es opcional; si se usa, va <b>al ancho justo del nombre</b>, de punta a punta, y pegada a él.</li>'
    '<li>Bajada actual: “juegos de mesa caseros” (provisoria). El slogan no es la bajada: va aparte.</li></ul></div>'))

# 4 · versiones y usos incorrectos
neg = inl(SVGS["piltrafa-logotipo-negativo.svg"])
P.append(pagina(4, "Versiones y usos",
    '<div class="tres">'
    f'<div class="ver"><div class="ver-v" style="background:{E.PAPEL}">{inl(SVGS["piltrafa-logotipo-positivo.svg"])}</div><b>Positivo</b><span>Uso principal, sobre papel.</span></div>'
    f'<div class="ver"><div class="ver-v" style="background:{E.TINTA}">{neg}</div><b>Negativo</b><span>Sobre fondos oscuros.</span></div>'
    f'<div class="ver"><div class="ver-v" style="background:#fff">{inl(SVGS["piltrafa-logotipo-una-tinta-negro.svg"])}</div><b>Una tinta</b><span>Fotocopia, sellos, impresión B/N.</span></div></div>'
    '<div class="sub">Sobre el color de cada juego</div><div class="tres">'
    + "".join(f'<div class="ver"><div class="ver-v" style="background:{t["acento"]}">{inl(svg_logotipo(t["sobre_acento"], t["acento"]))}</div><b>Nº {t["numero"]:02d} · {t["nombre"]}</b><span>La marca toma el color de texto que contrasta con el acento.</span></div>' for t in JUEGOS) +
    '</div><div class="sub">No hacer</div><div class="cinco">'
    + mal(inl(SVGS["piltrafa-logotipo-positivo.svg"]), "Deformar", "transform:scaleX(1.5)")
    + mal(inl(svg_logotipo("#D23C8A", "#FFE34D")), "Inventar colores")
    + mal(inl(SVGS["piltrafa-logotipo-positivo.svg"]), "Rotar", "transform:rotate(-14deg)")
    + mal(inl(SVGS["piltrafa-logotipo-positivo.svg"]), "Sombras y efectos", "filter:drop-shadow(1mm 1mm .6mm rgba(0,0,0,.6))")
    + mal(inl(SVGS["piltrafa-logotipo-positivo.svg"]), "Fondos ruidosos", "background:repeating-linear-gradient(45deg,#c33 0 2mm,#3a6 2mm 4mm,#36c 4mm 6mm)")
    + '</div>'))

# 5 · color
P.append(pagina(5, "Color",
    '<p class="lead">La marca es <b>tinta sobre papel</b>. El color lo pone cada juego: un acento propio que se usa en la cinta, los números y el dorso.</p>'
    '<div class="sub">Paleta base (fija)</div><div class="pal">'
    + sw(E.PAPEL, "Papel", "fondos", True) + sw(E.TINTA, "Tinta", "texto, marca") + sw(E.GRAFITO, "Grafito", "notas") + sw(E.LINEA, "Línea", "filetes, grillas", True) +
    '</div><div class="sub">Cómo deriva cada juego</div>'
    '<p>Cada juego elige un <b>acento</b> (y si quiere, acento 2, fondo y tinta). El resto se calcula: fondo = papel + 6 % de acento · suave = fondo + 14 % · oscuro = acento + 35 % de tinta. '
    'El acento tiene que contrastar al menos 4,5 : 1 con el papel, y no puede repetir el de otro juego.</p>'
    + "".join(f'<div class="jg"><div class="jg-n">Nº {t["numero"]:02d}<br><b>{t["nombre"]}</b></div><div class="pal">'
              + sw(t["acento"], "acento") + sw(t["acento2"], "acento 2") + sw(t["fondo"], "fondo", "", True) + sw(t["suave"], "suave") + sw(t["oscuro"], "oscuro") + '</div></div>' for t in JUEGOS)))

# 6 · tipografía
P.append(pagina(6, "Tipografía",
    '<div class="ty"><div class="ty-m" style="font:800 38pt/1 Fraunces">Piltrafa</div><div><b>Fraunces 800</b><span>Marca. Solo el nombre de la editorial (y títulos si un juego no tiene fuente propia).</span></div></div>'
    '<div class="ty"><div class="ty-m" style="font:600 19pt/1.1 \'Archivo Narrow\';letter-spacing:.14em;text-transform:uppercase">Nº 02 · Reglas · 3/9</div><div><b>Archivo Narrow 600 / 700</b><span>La voz de la editorial: cinta, pie, ficha de material, rótulos de tablas, números. Igual en todos los juegos. Mayúsculas con espaciado de 0,12–0,22 em.</span></div></div>'
    '<div class="ty"><div class="ty-m"><span style="font:700 22pt Cinzel">Dados de Taberna</span><br><span style="font:400 13pt \'EB Garamond\'">Tirá los seis dados y apartá lo que puntúe.</span></div><div><b>Libre por juego</b><span>Títulos y texto corrido. Taberna: Cinzel + EB Garamond. Dash y Póker: Fraunces 900 + Inter.</span></div></div>'
    '<div class="sub">Escala en tarjeta (63 × 88 mm)</div><table class="esc">'
    '<tr><td>Título de tarjeta</td><td>12,5–14 pt</td><td>fuente del juego</td></tr><tr><td>Texto</td><td>7,6–9 pt</td><td>fuente del juego</td></tr>'
    '<tr><td>Notas</td><td>6,5 pt</td><td>grafito</td></tr><tr><td>Cinta y pie</td><td>5,4–5,6 pt</td><td>Archivo Narrow, mayúsculas</td></tr></table>'
    '<p class="nota">Todas las fuentes son libres (SIL Open Font License) y van embebidas en los PDF. En Canva: Fraunces, Archivo Narrow, Inter, Cinzel y EB Garamond están en su biblioteca.</p>'))

# 7 · iconos y mantel
P.append(pagina(7, "Iconos y mantel",
    '<p class="lead">Iconos de trazo, 24 × 24, trazo 1,7 y puntas redondeadas. Un solo color: el acento del juego o la tinta.</p><div class="icos">'
    + "".join(f'<div>{E.icono(n, 11)}<span>{n}</span></div>' for n in E.ICONOS) +
    '</div><div class="sub">Ficha de material</div><p>Toda portada muestra lo que hace falta para jugar, con iconos: jugadores · duración · mazo o dados · papel y lápiz. Es lo mismo que dice el índice de juegos.</p>'
    f'<div class="ficha-demo" style="{E._vars(DASH)}">' + E.ficha([("jugadores", "2 a 6"), ("duracion", "20–45 min"), ("naipes", "Española 50"), ("lapiz", "Papel y lápiz")], 6) + '</div>'
    '<div class="sub">El mantel</div><div class="mant">'
    + "".join(f'<div class="mant-c" style="background-color:{t["acento"]}"></div>' for t in JUEGOS) +
    '</div><p>Cuadrillé de 6 mm en blanco al 13 % sobre el acento. Es la textura de la editorial: va en los dorsos y puede usarse en portadas o cajas. No se usa detrás de texto.</p>'))

# 8 · tarjeta
ejemplo_frente = E.carta(DASH, E.titulo("Tu turno", "hacé una sola cosa") +
    '<ol class="pasos"><li><b>Robá del mazo</b> y cambiala por una tuya, o tirala al pozo.</li><li><b>Tomá la del pozo</b> y cambiala sí o sí.</li><li><b>Cantá “¡Dash!”</b> si sumás 6 o menos.</li></ol>'
    '<div class="caja">No se tocan ni se reacomodan las cartas.</div>', "Reglas", 2, 9)
P.append(pagina(8, "La tarjeta",
    '<div class="p8"><div class="cartas">'
    f'<div class="cx">{ejemplo_frente}</div><div class="cx">{E.dorso(DASH)}</div></div>'
    '<ul class="lst"><li><b>Formato:</b> naipe de póker 63 × 88 mm (o española 61 × 95). 9 por A4 con marcas de corte, imprimir al 100 %.</li>'
    '<li><b>Cinta (5 mm, fija):</b> mesita + PILTRAFA + Nº de colección + tipo de tarjeta, sobre el acento.</li>'
    '<li><b>Cuerpo (libre):</b> márgenes de 3,5 mm. Título, contenido, caja suave para la regla clave, nota.</li>'
    '<li><b>Pie (5 mm, fijo):</b> nombre del juego y n/total, con filete fino.</li>'
    '<li><b>Dorso (fijo):</b> mantel del acento, sello al centro, nombre y Nº. Borde de papel de 3 mm para que no se note el desfasaje del doble faz.</li>'
    '<li><b>Planilla:</b> única hoja grande. A4 con cabecera de sello, Nº y nombre.</li></ul></div>'
    '<div class="sub">Número de colección</div><p>Cada juego recibe un Nº en orden de alta (01 Dados de Taberna, 02 Dash, 03 Póker…). No se reutiliza. Aparece en la cinta, el dorso y la planilla.</p>'))

# 9 · checklist
P.append(pagina(9, "Para sumar un juego",
    '<ol class="chk"><li>Copiar <code>juegos/_plantilla/</code> y escribir las reglas.</li>'
    '<li>Tomar el siguiente <b>Nº</b> libre del índice (<code>juegos/README.md</code>).</li>'
    '<li>Elegir un <b>acento</b> que no repita otro juego y contraste ≥ 4,5 con el papel. Opcional: acento 2, fuentes propias.</li>'
    '<li>Armar las tarjetas con <code>estilo.carta()</code>: portada con ficha de material, reglas, ayudas.</li>'
    '<li>Generar el PDF de pliegos, los dorsos y el <b>-sueltas.pdf</b> (una tarjeta por página).</li>'
    '<li>Subir a Canva, a la carpeta <b>Piltrafa / NN Juego</b>, con la versión en el nombre.</li>'
    '<li>Si se retoca algo en Canva, avisar para pasarlo al generador antes de la próxima versión.</li></ol>'
    '<div class="sub">Archivos</div><table class="esc">'
    '<tr><td>Guía técnica</td><td><code>juegos/_estilo/GUIA.md</code></td></tr><tr><td>Componentes</td><td><code>juegos/_estilo/estilo.py</code></td></tr>'
    '<tr><td>Logos (SVG en curvas)</td><td><code>juegos/_estilo/marca/svg/</code></td></tr><tr><td>Este manual</td><td><code>juegos/_estilo/marca/manual-de-marca.pdf</code></td></tr></table>'
    f'<div class="cierre">{inl(SVGS["piltrafa-sello-positivo.svg"], w=34)}</div>'))

CSS = """
.mm { background:%(P)s; }
.mm-in { position:absolute; inset:14mm 16mm; display:flex; flex-direction:column; gap:4mm; font:9.6pt/1.42 'Archivo Narrow'; color:%(T)s; }
.mm-cab { display:flex; justify-content:space-between; align-items:center; font:600 7pt 'Archivo Narrow'; letter-spacing:.18em; text-transform:uppercase; color:%(G)s; border-bottom:.3mm solid %(T)s; padding-bottom:2mm; }
.mm-cab span { display:flex; align-items:center; gap:2mm; }
.mm-h { font:800 30pt/1.05 Fraunces; margin:2mm 0 2mm; }
.sub { font:700 8pt 'Archivo Narrow'; letter-spacing:.18em; text-transform:uppercase; border-bottom:.25mm solid %(L)s; padding-bottom:1.2mm; margin-top:3mm; }
.lead { font:400 13pt/1.4 Fraunces; }
.dos { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:8mm; } .tres { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:5mm; }
.cinco { display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:3mm; } .al { align-items:center; }
.lst { padding-left:4.5mm; display:flex; flex-direction:column; gap:1.8mm; }
.caja2 { background:%(S)s; border-radius:2mm; padding:3mm; font-size:9pt; }
.pz { display:flex; flex-direction:column; gap:1.5mm; } .pz-v { height:46mm; display:flex; align-items:center; justify-content:center; background:#fff; border-radius:2mm; }
.pz span, .ver span { color:%(G)s; font-size:8.6pt; }
.resp { background:#fff; border-radius:2mm; padding:8mm; display:flex; justify-content:center; }
.resp-in { outline:.3mm dashed #b9ab93; outline-offset:5mm; }
.ver { display:flex; flex-direction:column; gap:1.2mm; } .ver-v { height:30mm; border-radius:2mm; display:flex; align-items:center; justify-content:center; box-shadow:inset 0 0 0 .25mm #d6cab6; }
.mal { position:relative; display:flex; flex-direction:column; gap:1mm; font-size:8pt; color:%(G)s; }
.mal-v { height:22mm; width:100%%; display:flex; align-items:center; justify-content:center; background:#fff; border-radius:2mm; overflow:hidden; }
.mal-x { position:absolute; top:-1.5mm; right:-1.5mm; width:5mm; height:5mm; border-radius:50%%; background:#B8322E; color:#fff; font:700 8pt/5mm 'Archivo Narrow'; text-align:center; }
.pal { display:flex; gap:3mm; flex-wrap:wrap; } .sw { width:27mm; display:flex; flex-direction:column; font-size:8pt; }
.sw-c { height:14mm; border-radius:1.6mm; margin-bottom:1mm; } .sw span { color:%(G)s; font-size:7.4pt; }
.jg { display:flex; align-items:center; gap:4mm; } .jg-n { width:30mm; font-size:8.6pt; } .jg .sw { width:22mm; } .jg .sw-c { height:9mm; }
.ty { display:grid; grid-template-columns:1.25fr 1fr; gap:6mm; align-items:center; padding:3mm 0; border-bottom:.2mm solid %(L)s; }
.ty span { display:block; color:%(G)s; font-size:8.6pt; }
.esc { border-collapse:collapse; width:100%%; font-size:9pt; } .esc td { border-bottom:.2mm solid %(L)s; padding:1.6mm 1mm; }
.ver-v svg { width:80%%; } .mal-v svg { width:86%%; } .pz-v svg { max-width:86%%; }
.mm { overflow:hidden; } .mm-in > * { max-width:100%%; }
.tres > *, .cinco > * { min-width:0; }
.nota { font-size:8pt; color:%(G)s; }
.icos { display:grid; grid-template-columns:repeat(8,1fr); gap:4mm 2mm; } .icos div { display:flex; flex-direction:column; align-items:center; gap:1mm; font-size:7.4pt; color:%(G)s; } .icos .ico { color:%(T)s; }
.ficha-demo { background:#fff; border-radius:2mm; padding:4mm 6mm; } .ficha-demo .ficha { font-size:11pt; gap:3mm 6mm; }
.mant { display:flex; gap:4mm; } .mant-c { flex:1; height:30mm; border-radius:2mm;
  background-image:linear-gradient(90deg, rgba(255,255,255,.13) 50%%, transparent 50%%), linear-gradient(rgba(255,255,255,.13) 50%%, transparent 50%%); background-size:6mm 6mm; }
.p8 { display:grid; grid-template-columns:131mm minmax(0,1fr); gap:6mm; align-items:start; } .p8 .lst { font-size:8.8pt; }
.cartas { display:flex; gap:5mm; } .cx { width:63mm; height:88mm; box-shadow:0 .8mm 2.5mm rgba(0,0,0,.18); }
.chk { padding-left:6mm; display:flex; flex-direction:column; gap:2.4mm; font-size:10.4pt; }
code { font:9pt 'Inter', monospace; background:%(S)s; padding:.2mm 1.2mm; border-radius:1mm; }
.cierre { margin-top:auto; display:flex; justify-content:center; }
.portada { background:%(P)s; }
.pt-mantel { position:absolute; left:0; right:0; bottom:0; height:92mm; background-color:%(T)s;
  background-image:linear-gradient(90deg, rgba(255,255,255,.09) 50%%, transparent 50%%), linear-gradient(rgba(255,255,255,.09) 50%%, transparent 50%%); background-size:9mm 9mm; }
.pt-in { position:absolute; left:20mm; right:20mm; top:70mm; display:flex; flex-direction:column; gap:6mm; }
.pt-t { font:800 40pt/1 Fraunces; color:%(T)s; margin-top:14mm; }
.pt-s { font:600 9pt 'Archivo Narrow'; letter-spacing:.2em; text-transform:uppercase; color:%(G)s; }
""" % dict(P=E.PAPEL, T=E.TINTA, G=E.GRAFITO, L=E.LINEA, S=E.mezclar(E.PAPEL, E.TINTA, .06))

E.guardar(E.documento(JUEGOS, P, CSS, "Manual de marca"), os.path.join(AQUI, "manual-de-marca.html"))
print("ok", len(SVGS), "svg")
