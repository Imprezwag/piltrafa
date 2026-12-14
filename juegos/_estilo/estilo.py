# -*- coding: utf-8 -*-
"""
Estilo editorial común para los imprimibles de todos los juegos.

Uso desde el generador de un juego (juegos/<juego>/imprimibles/generar.py):

    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "_estilo"))
    import estilo as E

    TEMA = E.tema(clave="dash", nombre="Dash", numero=2, acento="#2B3A8C", ...)
    frentes = [E.carta(TEMA, cuerpo_html, rotulo="Reglas", n=1, total=9), ...]
    html = E.documento(TEMA, [E.pliego(frentes, "Hoja 1 · Reglas"), E.pliego_dorsos(TEMA, 9)], css_juego)
    E.guardar(html, "salida.html", pdf=True)

Ver juegos/_estilo/GUIA.md para las reglas de uso.
"""
import os, re, subprocess, html as _html

AQUI = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ marca
# Nombre provisorio del sello. Cambiarlo acá cambia todos los imprimibles.
SELLO = "Piltrafa"
BAJADA = "juegos de mesa caseros"
SLOGAN = "Excusas tienen los que no juegan."  # elegido por Santi, 14/12
# Índice de juegos y reglas (QR y link en las tarjetas). Sitio público: herramientas/sitio → GitHub Pages.
INDICE_URL = "https://imprezwag.github.io/piltrafa/"  # GitHub Pages, publicado y probado el 12/12/2026
INDICE_TEXTO = "imprezwag.github.io/piltrafa"         # versión corta que se imprime debajo del QR

# ------------------------------------------------------------------ paleta base (fija)
PAPEL  = "#F3ECDF"   # crema: fondo por defecto de tarjetas y planillas
TINTA  = "#1F1A17"   # negro cálido: texto
GRAFITO = "#6B625A"  # texto secundario, pies
LINEA  = "#D6CAB6"   # filetes y grillas

# ------------------------------------------------------------------ medidas (mm)
FORMATOS = {"poker": (63, 88), "espanola": (61, 95)}
A4 = (210, 297)


def _hex(c):
    c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))

def mezclar(a, b, t):
    """Mezcla el color a con b en proporción t (0 = a, 1 = b)."""
    A, B = _hex(a), _hex(b)
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(A, B))

def luminancia(c):
    def ch(v):
        v /= 255; return v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in _hex(c)); return .2126 * r + .7152 * g + .0722 * b

def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + .05) / (lb + .05)


def tema(clave, nombre, numero, acento, acento2=None, fondo=None, tinta=None,
         fuente_titulo="'Fraunces', serif", fuente_texto="'Archivo Narrow', sans-serif",
         fuentes=(), formato="poker", tono=""):
    """Paleta y tipografía de un juego. Lo que no se pasa se deriva de la base."""
    tinta = tinta or TINTA
    fondo = fondo or mezclar(PAPEL, acento, .06)
    t = dict(clave=clave, nombre=nombre, numero=numero, acento=acento,
             acento2=acento2 or mezclar(acento, PAPEL, .55),
             fondo=fondo, tinta=tinta,
             suave=mezclar(fondo, acento, .14),          # cajas, filas resaltadas
             oscuro=mezclar(acento, tinta, .35),         # títulos sobre fondo claro
             sobre_acento=PAPEL if contraste(acento, PAPEL) >= contraste(acento, TINTA) else TINTA,
             fuente_titulo=fuente_titulo, fuente_texto=fuente_texto,
             fuentes=tuple(fuentes), formato=formato, tono=tono)
    t["cw"], t["ch"] = FORMATOS[formato]
    return t


# ------------------------------------------------------------------ marca gráfica
def marca(size=6, tinta=TINTA, papel=PAPEL, unidad="mm"):
    """La 'mesita': un naipe y un dado apoyados, usados pero no rotos (v0.2, 12/12/2026).
    Carta con la punta comida y un pliegue; dado entero con el punto del centro raspado y rayitas de uso.
    Funciona a 1 color y desde 3 mm."""
    return (f'<svg class="marca" style="width:{size}{unidad};height:{size}{unidad}" viewBox="0 0 40 40">'
            f'<g transform="rotate(-11 15 19)">'
            f'<path d="M8,6 H18.2 L23,10.8 V29 a3,3 0 0 1 -3,3 H8 a3,3 0 0 1 -3,-3 V9 a3,3 0 0 1 3,-3 Z" fill="{papel}" stroke="{tinta}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M18.2,6 V10.8 H23 Z" fill="{tinta}" stroke="{tinta}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M7.5,11 h4" stroke="{tinta}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M8,26 L17,21.8" stroke="{tinta}" stroke-width=".8" stroke-dasharray="1.6 1.6" stroke-linecap="round"/></g>'
            f'<g transform="rotate(9 26 25)"><rect x="17" y="16" width="18" height="18" rx="4.5" fill="{tinta}" stroke="{papel}" stroke-width="1.6"/>'
            f'<circle cx="21.6" cy="20.6" r="1.9" fill="{papel}"/><circle cx="30.4" cy="29.4" r="1.9" fill="{papel}"/>'
            f'<circle cx="26" cy="25" r="1.9" fill="{papel}"/>'
            f'<path d="M28.3,23.8 L27.3,24.6 L27.6,25.3 L26.7,25.7 L26.8,26.3 L26,26.6 L25.8,27.5 L28.8,27.5 Z" fill="{tinta}"/>'
            f'<circle cx="24.6" cy="24" r=".28" fill="{tinta}"/>'
            f'<path d="M19.8,29 l2.2,-1 M28.6,19.4 l2.4,-.9 M31.4,21.6 l1.2,-.45" stroke="{papel}" stroke-width=".6" stroke-linecap="round"/></g>'
            '</svg>')

def _marca_g(tinta, papel):
    m = marca(40, tinta, papel, unidad="px")
    return re.sub(r"^<svg[^>]*>|</svg>$", "", m)

def sello(size=20, tinta=TINTA, papel=PAPEL, nombre=None, bajada=None, uid="s"):
    """Sello circular: anillo con el nombre de la editorial y la marca al centro."""
    nombre = (nombre or SELLO).upper(); bajada = (bajada or BAJADA).upper()
    return (f'<svg class="sello" style="width:{size}mm;height:{size}mm" viewBox="0 0 100 100">'
            f'<defs><path id="{uid}a" d="M50,50 m-35,0 a35,35 0 1,1 70,0"/><path id="{uid}b" d="M50,50 m-39,0 a39,39 0 0,0 78,0"/></defs>'
            f'<circle cx="50" cy="50" r="47" fill="{papel}" stroke="{tinta}" stroke-width="2.2"/>'
            f'<circle cx="50" cy="50" r="27" fill="none" stroke="{tinta}" stroke-width="1"/>'
            f'<text font-family="Fraunces" font-weight="800" font-size="13" letter-spacing="1.6" fill="{tinta}" text-anchor="middle">'
            f'<textPath href="#{uid}a" startOffset="50%">{nombre}</textPath></text>'
            f'<text font-family="Archivo Narrow" font-weight="600" font-size="6.6" letter-spacing="1.2" fill="{tinta}" text-anchor="middle">'
            f'<textPath href="#{uid}b" startOffset="50%">{bajada}</textPath></text>'
            f'<circle cx="11" cy="50" r="1.6" fill="{tinta}"/><circle cx="89" cy="50" r="1.6" fill="{tinta}"/>'
            f'<g transform="translate(30 30)">{_marca_g(tinta, papel)}</g>'
            '</svg>')

def logotipo(size_pt=22, tinta=TINTA, papel=PAPEL, nombre=None, bajada=None):
    nombre = nombre or SELLO; bajada = bajada or BAJADA
    return (f'<div class="logotipo" style="color:{tinta}">{marca(size_pt * .5, tinta, papel)}'
            f'<div><div class="lt-n" style="font-size:{size_pt}pt">{_html.escape(nombre)}</div>'
            f'<div class="lt-b">{"".join(f"<span>{_html.escape(c) if c != chr(32) else chr(160)}</span>" for c in bajada)}</div></div></div>')


# ------------------------------------------------------------------ iconografía (24×24, trazo)
_I = {
  "jugadores": '<circle cx="9" cy="8" r="3.2"/><path d="M3.2 19.5c0-3.4 2.6-5.8 5.8-5.8s5.8 2.4 5.8 5.8"/><circle cx="16.8" cy="9" r="2.6"/><path d="M15.6 13.9c.4-.1.8-.1 1.2-.1 2.6 0 4.4 2.1 4.4 4.9"/>',
  "duracion":  '<path d="M6.5 3h11M6.5 21h11"/><path d="M8 3c0 5 8 5.4 8 9s-8 4-8 9M16 3c0 5-8 5.4-8 9s8 4 8 9"/><path d="M10 18.5h4" stroke-width="2.4"/>',
  "edad":      '<circle cx="12" cy="7" r="3"/><path d="M6.5 21v-4.5a5.5 5.5 0 0 1 11 0V21"/>',
  "naipes":    '<rect x="3.5" y="5" width="11" height="15" rx="1.8" transform="rotate(-8 9 12.5)"/><rect x="9.5" y="3.8" width="11" height="15" rx="1.8" transform="rotate(7 15 11.3)"/><path d="M13.6 7.6l1.6 2.2-1.6 2.2-1.6-2.2z" transform="rotate(7 15 11.3)"/>',
  "dado":      '<rect x="4" y="4" width="16" height="16" rx="3.6"/><circle cx="8.6" cy="8.6" r="1.15" fill="currentColor"/><circle cx="12" cy="12" r="1.15" fill="currentColor"/><circle cx="15.4" cy="15.4" r="1.15" fill="currentColor"/>',
  "lapiz":     '<path d="M5 3.5h9.5v9M5 3.5v17h7"/><path d="M8 8h3.5M8 11.5h3"/><path d="M14.5 20.5l-.5-3 6-6 2.5 2.5-6 6z"/><path d="M18.5 13l2.5 2.5"/>',
  "imprimir":  '<path d="M7 9V3.5h10V9"/><rect x="3.5" y="9" width="17" height="8" rx="2"/><rect x="7" y="14" width="10" height="6.5"/>',
  "tijera":    '<circle cx="6.5" cy="17.5" r="2.6"/><circle cx="17.5" cy="17.5" r="2.6"/><path d="M8.4 15.6L18 4M15.6 15.6L6 4"/>',
  # acciones genéricas para juegos de cartas
  "mirar":     '<path d="M2.5 12s3.5-6 9.5-6 9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6z"/><circle cx="12" cy="12" r="2.8"/>',
  "espiar":    '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5.5 5.5"/><path d="M7.8 10.2a2.8 2.8 0 0 1 2.6-2.6"/>',
  "cambiar":   '<path d="M4 8h13M13.5 4.5L17 8l-3.5 3.5"/><path d="M20 16H7M10.5 12.5L7 16l3.5 3.5"/>',
  "mezclar":   '<path d="M3.5 7h3c4.5 0 6.5 10 11 10h3M18 14l2.5 3-2.5 3"/><path d="M3.5 17h3c1.6 0 2.8-1.2 3.8-2.8M13.7 9.8c1-1.6 2.2-2.8 3.8-2.8h3M18 4l2.5 3-2.5 3"/>',
  "robar":     '<path d="M12 3v11.5M7.5 10.5L12 15l4.5-4.5"/><path d="M4.5 17v3.5h15V17"/>',
  "anzuelo":   '<path d="M15 3v10.5a5 5 0 0 1-10 0V12"/><path d="M5 12l2.8 2.4"/><circle cx="15" cy="3.4" r="1" fill="currentColor"/>',
  "castigo":   '<rect x="5" y="3.5" width="11" height="15" rx="1.8"/><path d="M19.5 9v6M16.5 12h6"/>',
  "estrella":  '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
}

def icono(nombre, size=4, color="currentColor", trazo=1.7):
    return (f'<svg class="ico" style="width:{size}mm;height:{size}mm;color:{color}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="{trazo}" stroke-linecap="round" stroke-linejoin="round">{_I[nombre]}</svg>')

ICONOS = tuple(_I)


def ficha(items, size=3.6):
    """Banda de material: [("jugadores","2–6"), ("duracion","20–45′"), ("naipes","Española 50"), ...]"""
    return '<div class="ficha">' + "".join(
        f'<div class="fi">{icono(i, size)}<span>{t}</span></div>' for i, t in items) + "</div>"


# ------------------------------------------------------------------ QR al índice
def qr(url=None, size=13, tinta=TINTA, fondo="#FFFFFF"):
    """QR en SVG (módulos como un solo path). Requiere `pip install segno`; sin segno dibuja un recuadro."""
    url = url or INDICE_URL
    try:
        import segno
    except ImportError:
        return (f'<svg class="qr" style="width:{size}mm;height:{size}mm" viewBox="0 0 10 10"><rect x=".5" y=".5" width="9" height="9" '
                f'fill="{fondo}" stroke="{tinta}" stroke-width=".4" stroke-dasharray="1 .6"/><text x="5" y="5.9" font-size="2.4" '
                f'text-anchor="middle" font-family="Archivo Narrow" fill="{tinta}">QR</text></svg>')
    q = segno.make(url, error="m")
    m = q.matrix; n = len(m); b = 2
    d = "".join(f"M{x + b},{y + b}h1v1h-1z" for y, fila in enumerate(m) for x, v in enumerate(fila) if v)
    return (f'<svg class="qr" style="width:{size}mm;height:{size}mm" viewBox="0 0 {n + 2 * b} {n + 2 * b}" shape-rendering="crispEdges">'
            f'<rect width="{n + 2 * b}" height="{n + 2 * b}" fill="{fondo}"/><path d="{d}" fill="{tinta}"/></svg>')

def indice(t=None, size=13, texto="Más juegos y reglas"):
    """Bloque QR + link al índice de Piltrafa. Va en la portada y en la última tarjeta de reglas de cada juego."""
    return (f'<div class="indice">{qr(size=size)}<div class="ix-t"><b>{texto}</b>'
            f'<span>{marca(2.8)} {SELLO}</span><span class="ix-u">{INDICE_TEXTO}</span></div></div>')


# ------------------------------------------------------------------ dados
PIPS = {1: [(50, 50)], 2: [(28, 28), (72, 72)], 3: [(28, 28), (50, 50), (72, 72)],
        4: [(28, 28), (72, 28), (28, 72), (72, 72)], 5: [(28, 28), (72, 28), (50, 50), (28, 72), (72, 72)],
        6: [(28, 26), (72, 26), (28, 50), (72, 50), (28, 74), (72, 74)]}

def dado(cara, size=6, relleno="#FBF7EE", punto=TINTA, borde=None):
    borde = borde or punto
    if isinstance(cara, int):
        r = 9.5 if cara != 6 else 8.5
        dentro = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{punto}"/>' for x, y in PIPS[cara])
    else:
        dentro = (f'<text x="50" y="53" text-anchor="middle" dominant-baseline="central" font-family="Archivo Narrow" '
                  f'font-weight="700" font-size="62" fill="{punto}">{cara}</text>')
    return (f'<svg class="dado" style="width:{size}mm;height:{size}mm" viewBox="0 0 100 100">'
            f'<rect x="5" y="5" width="90" height="90" rx="18" fill="{relleno}" stroke="{borde}" stroke-width="5"/>{dentro}</svg>')


# ------------------------------------------------------------------ componentes de tarjeta
def _vars(t):
    return (f"--acento:{t['acento']};--acento2:{t['acento2']};--fondo:{t['fondo']};--tinta:{t['tinta']};"
            f"--suave:{t['suave']};--oscuro:{t['oscuro']};--sobre:{t['sobre_acento']};"
            f"--f-titulo:{t['fuente_titulo']};--f-texto:{t['fuente_texto']};--cw:{t['cw']}mm;--ch:{t['ch']}mm")

def cinta(t, rotulo=""):
    """Franja superior de todas las tarjetas de frente: sello + Nº de colección + tipo de tarjeta."""
    return (f'<div class="cinta">{marca(3.3, t["sobre_acento"], t["acento"])}'
            f'<span class="ci-s">{SELLO}</span><span class="ci-n">Nº {t["numero"]:02d}</span>'
            f'<span class="ci-r">{rotulo}</span></div>')

def pie(t, n=None, total=None, texto=None):
    num = f'<span class="pi-n">{n}/{total}</span>' if n else ""
    return f'<div class="pie"><span class="pi-j">{texto or t["nombre"]}</span>{num}</div>'

def titulo(txt, sub=None):
    s = f'<div class="t-sub">{sub}</div>' if sub else ""
    return f'<div class="t"><div class="t-t">{txt}</div>{s}</div>'

def carta(t, cuerpo, rotulo="", n=None, total=None, clase="", pie_texto=None, sin_cinta=False):
    """Tarjeta de frente con la retícula común: cinta (5 mm) · cuerpo · pie (5 mm)."""
    c = "" if sin_cinta else cinta(t, rotulo)
    return (f'<div class="carta frente j-{t["clave"]} {clase}" style="{_vars(t)}">{c}'
            f'<div class="cuerpo">{cuerpo}</div>{pie(t, n, total, pie_texto)}</div>')

def dorso(t, ahorro=False, sangrado=False):
    """Dorso común: mantel a cuadros del color del juego + sello + nombre y Nº. Margen de 3 mm de papel
    para que un desfasaje del doble faz no se note."""
    if ahorro:
        return (f'<div class="carta dorso ahorro j-{t["clave"]}" style="{_vars(t)}"><div class="d-in">'
                f'{sello(22, t["acento"], "#FFFFFF", uid="d" + t["clave"] + "h")}'
                f'<div class="d-j">{t["nombre"]}</div><div class="d-n">Nº {t["numero"]:02d}</div></div></div>')
    extra = " sangra" if sangrado else ""
    return (f'<div class="carta dorso{extra} j-{t["clave"]}" style="{_vars(t)}"><div class="d-in">'
            f'{sello(24, t["tinta"], PAPEL, uid="d" + t["clave"])}'
            f'<div class="d-j">{t["nombre"]}</div><div class="d-n">Nº {t["numero"]:02d}</div></div></div>')


# ------------------------------------------------------------------ pliegos A4
def pliego(cartas, titulo_hoja="", formato="poker", espejar=False):
    """Hasta 9 tarjetas (3×3) en un A4 con marcas de corte. espejar=True invierte columnas (dorsos a doble faz)."""
    cw, ch = FORMATOS[formato]; cols, rows = 3, 3
    ml, mt = (A4[0] - cw * cols) / 2, (A4[1] - ch * rows) / 2
    cartas = list(cartas) + ['<div class="carta vacia"></div>'] * (9 - len(cartas))
    if espejar:
        cartas = [c for r in range(rows) for c in reversed(cartas[r * cols:(r + 1) * cols])]
    m = ""
    for x in [ml + cw * i for i in range(cols + 1)]:
        m += f'<i class="cm v" style="left:{x}mm;top:{mt - 7}mm"></i><i class="cm v" style="left:{x}mm;top:{mt + ch * rows + 2}mm"></i>'
    for y in [mt + ch * j for j in range(rows + 1)]:
        m += f'<i class="cm h" style="top:{y}mm;left:{ml - 7}mm"></i><i class="cm h" style="top:{y}mm;left:{ml + cw * cols + 2}mm"></i>'
    return (f'<section class="hoja"><div class="h-t">{SELLO} · {titulo_hoja} · imprimir al 100 % · cortar por las marcas</div>{m}'
            f'<div class="grilla" style="left:{ml}mm;top:{mt}mm;grid-template-columns:repeat(3,{cw}mm);grid-auto-rows:{ch}mm">{"".join(cartas)}</div></section>')

def pliego_dorsos(t, cantidad=9, ahorro=False):
    return pliego([dorso(t, ahorro) for _ in range(cantidad)], f'{t["nombre"]} · dorsos (imprimir del otro lado)', t["formato"], espejar=True)

def sueltas(cartas, formato="poker"):
    """Una tarjeta por página, del tamaño exacto del naipe: para importar a Canva y retocar."""
    cw, ch = FORMATOS[formato]
    # La página del PDF toma el tamaño del naipe (pisa el @page A4 del CSS común).
    pagina = f'<style>@page {{ size: {cw}mm {ch}mm; margin: 0; }} @media print {{ .suelta {{ margin: 0 !important; }} }}</style>'
    return pagina + "".join(f'<section class="suelta" style="width:{cw}mm;height:{ch}mm">{c}</section>' for c in cartas)

def planilla(t, cuerpo, titulo_p="Planilla de partida"):
    """Hoja A4 de puntaje con cabecera editorial."""
    return (f'<section class="hoja planilla j-{t["clave"]}" style="{_vars(t)}"><div class="p-in">'
            f'<div class="p-cab">{sello(19, t["tinta"], PAPEL, uid="p" + t["clave"])}'
            f'<div class="p-tt"><div class="p-k">{SELLO} · Nº {t["numero"]:02d}</div><div class="p-j">{t["nombre"]}</div>'
            f'<div class="p-s">{titulo_p}</div></div></div>{cuerpo}</div></section>')


# ------------------------------------------------------------------ CSS base
def _fuentes(t_list):
    usadas = ["sello"] + [f for t in t_list for f in t["fuentes"]]
    vistas, css = set(), []
    for f in usadas:
        if f in vistas: continue
        vistas.add(f); css.append(open(os.path.join(AQUI, "fuentes", f + ".css")).read())
    return "\n".join(css)

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #888; }
body { -webkit-print-color-adjust: exact; print-color-adjust: exact; color: %(TINTA)s; }
.hoja { position: relative; width: 210mm; height: 297mm; background: #fff; margin: 0 auto 8mm; overflow: hidden; page-break-after: always; }
.h-t { position: absolute; top: 5mm; left: 0; right: 0; text-align: center; font: 600 6.5pt 'Archivo Narrow'; letter-spacing: .16em; text-transform: uppercase; color: %(GRAFITO)s; }
.grilla { position: absolute; display: grid; }
.cm { position: absolute; background: #000; }
.cm.v { width: .2mm; height: 5mm; margin-left: -.1mm; }
.cm.h { height: .2mm; width: 5mm; margin-top: -.1mm; }
.suelta { position: relative; page-break-after: always; overflow: hidden; margin: 0 auto 4mm; background: #fff; }
.suelta .carta { width: 100%%; height: 100%%; }

/* ---- tarjeta: retícula común ---- */
.carta { position: relative; width: var(--cw); height: var(--ch); overflow: hidden; background: var(--fondo); color: var(--tinta);
  outline: .15mm dashed rgba(0,0,0,.12); outline-offset: -.08mm; font-family: var(--f-texto); font-size: 7.6pt; line-height: 1.28; }
.carta.vacia { background: transparent; outline: none; }
.frente { display: flex; flex-direction: column; }
.cinta { flex: 0 0 5mm; display: flex; align-items: center; gap: 1.1mm; padding: 0 3.2mm 0 2.6mm; background: var(--acento); color: var(--sobre);
  font: 600 5.6pt/1 'Archivo Narrow'; letter-spacing: .14em; text-transform: uppercase; }
.cinta .ci-s { font-weight: 700; }
.cinta .ci-n { opacity: .8; }
.cinta .ci-r { margin-left: auto; }
.cuerpo { flex: 1; padding: 3mm 3.5mm 1.5mm; display: flex; flex-direction: column; gap: 1.8mm; min-height: 0; }
.pie { flex: 0 0 5mm; margin: 0 3.5mm; border-top: .2mm solid currentColor; display: flex; align-items: center; justify-content: space-between;
  font: 600 5.4pt/1 'Archivo Narrow'; letter-spacing: .12em; text-transform: uppercase; color: var(--oscuro); opacity: .85; }
.t { text-align: left; }
.t-t { font-family: var(--f-titulo); font-weight: 700; font-size: 12.5pt; line-height: 1.05; color: var(--oscuro); }
.t-sub { font: 600 5.8pt 'Archivo Narrow'; letter-spacing: .12em; text-transform: uppercase; color: var(--acento); margin-top: .8mm; }
.carta b { font-weight: 700; }
.caja { background: var(--suave); border-radius: 1.6mm; padding: 1.8mm 2.2mm; }
.nota { font-size: 6.6pt; color: %(GRAFITO)s; }
.pasos { list-style: none; counter-reset: p; display: flex; flex-direction: column; gap: 1.5mm; }
.pasos li { counter-increment: p; position: relative; padding-left: 5.2mm; }
.pasos li::before { content: counter(p); position: absolute; left: 0; top: -.2mm; width: 3.8mm; height: 3.8mm; border-radius: 50%%;
  background: var(--acento); color: var(--sobre); font: 700 6.2pt/3.8mm 'Archivo Narrow'; text-align: center; }
.tabla { width: 100%%; border-collapse: collapse; }
.tabla td, .tabla th { padding: .9mm .6mm; border-bottom: .15mm solid %(LINEA)s; text-align: left; vertical-align: middle; }
.tabla th { font: 600 5.6pt 'Archivo Narrow'; letter-spacing: .1em; text-transform: uppercase; color: var(--acento); }
.tabla .v { text-align: right; font: 700 9pt 'Archivo Narrow'; }
.tabla tr.hl td { background: var(--suave); }
.ficha { display: grid; grid-template-columns: 1fr 1fr; gap: 1.2mm 2mm; font: 600 6.6pt/1.15 'Archivo Narrow'; }
.ficha .fi { display: flex; align-items: center; gap: 1.2mm; }
.ficha .ico { flex: none; color: var(--acento); }
.ico, .dado, .marca, .sello { display: inline-block; vertical-align: middle; }
.dados { display: inline-flex; gap: .7mm; }

/* ---- QR al índice ---- */
.indice { display: flex; align-items: center; gap: 2mm; margin-top: auto; padding-top: 1.5mm; border-top: .15mm solid %(LINEA)s; }
.indice .qr { flex: none; }
.ix-t { display: flex; flex-direction: column; gap: .5mm; font: 600 5.8pt/1.2 'Archivo Narrow'; }
.ix-t b { font-size: 6.6pt; }
.ix-t span { display: flex; align-items: center; gap: .8mm; letter-spacing: .08em; text-transform: uppercase; }
.ix-t .ix-u { text-transform: none; letter-spacing: 0; color: var(--acento); word-break: break-all; }

/* ---- dorso común ---- */
.dorso { background: #fff; padding: 3mm; }
.dorso .d-in { width: 100%%; height: 100%%; border-radius: 2mm; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2.4mm;
  background-color: var(--acento);
  background-image: linear-gradient(90deg, rgba(255,255,255,.13) 50%%, transparent 50%%), linear-gradient(rgba(255,255,255,.13) 50%%, transparent 50%%);
  background-size: 6mm 6mm; color: var(--sobre); }
.dorso .d-j { font-family: var(--f-titulo); font-weight: 700; font-size: 11pt; background: var(--acento); padding: .6mm 2.4mm; border-radius: 1mm; }
.dorso .d-n { font: 700 6pt 'Archivo Narrow'; letter-spacing: .2em; background: var(--acento); padding: .3mm 1.6mm; }
.dorso.ahorro .d-in { background: #fff; border: .5mm solid var(--acento); color: var(--acento); }
.dorso.ahorro .d-j, .dorso.ahorro .d-n { background: #fff; }
/* imprenta: el mantel llega al borde del sangrado (sin papel blanco) */
.dorso.sangra { width: calc(var(--cw) + 6mm); height: calc(var(--ch) + 6mm); padding: 0; outline: none; }
.dorso.sangra .d-in { border-radius: 0; }

/* ---- planilla ---- */
.planilla .p-in { position: absolute; inset: 12mm; display: flex; flex-direction: column; gap: 5mm; color: var(--tinta); font-family: var(--f-texto); }
.p-cab { display: flex; align-items: center; gap: 5mm; padding-bottom: 4mm; border-bottom: .6mm solid var(--acento); }
.p-k { font: 600 7pt 'Archivo Narrow'; letter-spacing: .18em; text-transform: uppercase; color: var(--acento); }
.p-j { font-family: var(--f-titulo); font-weight: 700; font-size: 24pt; line-height: 1.05; color: var(--oscuro); }
.p-s { font: 600 9pt 'Archivo Narrow'; letter-spacing: .12em; text-transform: uppercase; }
.score { width: 100%%; border-collapse: collapse; font-family: 'Archivo Narrow'; }
.score th, .score td { border: .25mm solid %(LINEA)s; height: 8.4mm; }
.score th { background: var(--suave); font: 600 7pt 'Archivo Narrow'; text-transform: uppercase; letter-spacing: .1em; height: 12mm; vertical-align: bottom; padding: 1mm; text-align: left; color: var(--oscuro); }
.score td.r { width: 13mm; text-align: center; font-size: 8pt; color: %(GRAFITO)s; }
.score tr.tot td { border-top: .7mm solid var(--acento); height: 10mm; font-weight: 700; }

/* ---- logotipo ---- */
.logotipo { display: inline-flex; align-items: center; gap: 2.4mm; }
.lt-n { font-family: 'Fraunces'; font-weight: 800; letter-spacing: -.01em; line-height: 1; }
.logotipo > div { display: inline-grid; }
/* bajada al ancho justo del nombre (v0.3): cada letra es un ítem y el flex las reparte */
.lt-b { font: 600 6.6pt 'Archivo Narrow'; text-transform: uppercase; margin-top: .6mm; display: flex; justify-content: space-between; width: 0; min-width: 100%%; }

@media print { html, body { background: none; } .hoja, .suelta { margin: 0; } .carta { outline: none; } }
""" % dict(TINTA=TINTA, GRAFITO=GRAFITO, LINEA=LINEA)


def documento(temas, secciones, css_extra="", titulo_doc=None):
    temas = temas if isinstance(temas, (list, tuple)) else [temas]
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            f'<title>{titulo_doc or temas[0]["nombre"]} · {SELLO}</title>'
            f'<style>{_fuentes(temas)}\n{CSS}\n{css_extra}</style></head><body>{"".join(secciones)}</body></html>')


def guardar(html_txt, salida_html, pdf=True, chrome="google-chrome"):
    """Escribe el HTML y, si pdf=True, el PDF al lado (Chrome headless)."""
    open(salida_html, "w", encoding="utf-8").write(html_txt)
    if pdf:
        salida_pdf = re.sub(r"\.html?$", "", salida_html) + ".pdf"
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={os.path.abspath(salida_pdf)}", "file://" + os.path.abspath(salida_html)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return salida_pdf


# ------------------------------------------------------------------ imprenta (sangrado + pliegos)
# Versión para mandar a una imprenta: cada tarjeta con 3 mm de sangrado, una página por cara
# (frente, dorso, frente, dorso…) y pliegos A3 imponibles con marcas de corte. Ver GUIA.md §6c.
# Requiere `pip install pikepdf`. Trabaja sobre PDF, así que sirve también para generadores que no usan
# este módulo (Taberna, Dash): basta con que exporten una tarjeta por página del tamaño del naipe.
SANGRADO = 3        # mm por lado
SEGURIDAD = 3       # mm: margen interior donde no conviene poner texto
_PT = 72 / 25.4     # puntos por mm
_BORDE = .25        # mm del borde de la tarjeta que se estira para fabricar el sangrado

def sueltas_imprenta(cartas, formato="poker", ya_con_sangrado=False):
    """Como sueltas(), sin márgenes ni contornos. Con ya_con_sangrado=True la página mide naipe + 6 mm
    (para piezas que se dibujan con su propio sangrado, como dorso(t, sangrado=True))."""
    cw, ch = FORMATOS[formato]
    if ya_con_sangrado: cw, ch = cw + 2 * SANGRADO, ch + 2 * SANGRADO
    # La página es 2 mm más grande que la pieza: Chrome redondea el tamaño de página (±0,2 mm) y así nada
    # queda cortado. imprenta() toma la pieza desde la esquina superior izquierda con su medida nominal.
    pagina = (f'<style>@page {{ size: {cw + 2}mm {ch + 2}mm; margin: 0; }} html, body {{ background: #fff !important; }}'
              f' .suelta {{ position: relative; margin: 0 !important; page-break-after: always; overflow: hidden; }}'
              f' .carta, .card {{ outline: none !important; }}</style>')
    return pagina + "".join(f'<section class="suelta" style="width:{cw}mm;height:{ch}mm">{c}</section>' for c in cartas)

def _pdf_de_html(html_txt, ruta_pdf, chrome="google-chrome"):
    tmp = re.sub(r"\.pdf$", "", ruta_pdf) + ".html"
    guardar(html_txt, tmp, pdf=True, chrome=chrome)
    os.remove(tmp)
    return ruta_pdf

def _con_sangrado(pdf_out, pagina_src, formato):
    """Página nueva de naipe + sangrado. Si la fuente mide solo el naipe, el sangrado se fabrica estirando
    los últimos 0,25 mm de cada borde (vectorial: el fondo, la cinta y las bandas siguen hasta el corte)."""
    import pikepdf
    cw, ch = (v * _PT for v in FORMATOS[formato]); b = SANGRADO * _PT
    x0, y0, x1, y1 = (float(v) for v in pagina_src.mediabox)
    W, H = cw + 2 * b, ch + 2 * b
    # la pieza está arriba a la izquierda; la página puede ser exacta o un poco más grande (sueltas_imprenta)
    w, h = (W, H) if (x1 - x0) > cw + 4 * _PT else (cw, ch)
    if (x1 - x0) < w - 1 or (y1 - y0) < h - 1:
        raise ValueError(f"página de {(x1 - x0) / _PT:.1f}×{(y1 - y0) / _PT:.1f} mm: se esperaba {FORMATOS[formato]} mm")
    y0 = y1 - h; x1 = x0 + w
    fx = pdf_out.copy_foreign(pikepdf.Page(pagina_src).as_form_xobject())
    ops = []
    def dibujar(a, d, e, f, clip):
        cx, cy, cwid, chei = clip
        ops.append(f"q {cx:.3f} {cy:.3f} {cwid:.3f} {chei:.3f} re W n {a:.6f} 0 0 {d:.6f} {e:.4f} {f:.4f} cm /F Do Q")
    if w == W:                                        # ya trae sangrado
        dibujar(1, 1, -x0, -y0, (0, 0, W, H))
    else:
        # d: los últimos 0,2 mm que dibuja Chrome pueden salir con un filete claro (redondeo a píxel): se tapan.
        e, d, s = _BORDE * _PT, .2 * _PT, .3 * _PT     # e: franja que se estira · s: solapamiento entre piezas
        k = (b + d) / e
        cols = [(k, -(x0 + d) * k, 0, b + d + s), (1, b - x0, b, w), (k, b + w - d - (x1 - d - e) * k, b + w - d - s, b + d + s)]
        filas = [(k, -(y0 + d) * k, 0, b + d + s), (1, b - y0, b, h), (k, b + h - d - (y1 - d - e) * k, b + h - d - s, b + d + s)]
        for j, (sy, ty, cy, hh) in enumerate(filas):
            for i, (sx, tx, cx, ww) in enumerate(cols):
                if i == 1 and j == 1: continue
                dibujar(sx, sy, tx, ty, (cx, cy, ww, hh))
        dibujar(1, 1, b - x0, b - y0, (b + d, b + d, w - 2 * d, h - 2 * d))
    pag = pikepdf.Dictionary(Type=pikepdf.Name.Page, MediaBox=[0, 0, W, H], BleedBox=[0, 0, W, H],
                             TrimBox=[b, b, b + cw, b + ch], CropBox=[0, 0, W, H],
                             Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(F=fx)),
                             Contents=pdf_out.make_stream("\n".join(ops).encode()))
    pdf_out.pages.append(pikepdf.Page(pag))

def _marcas(x_cortes, y_cortes, gx0, gy0, gx1, gy1):
    """Marcas de corte fuera de la grilla (5 mm, a 2 mm del sangrado), en negro 100 % K."""
    L, g = 5 * _PT, 2 * _PT
    o = ["q 0 0 0 1 K 0.25 w"]
    for x in x_cortes:
        o += [f"{x:.3f} {gy1 + g:.3f} m {x:.3f} {gy1 + g + L:.3f} l S", f"{x:.3f} {gy0 - g:.3f} m {x:.3f} {gy0 - g - L:.3f} l S"]
    for y in y_cortes:
        o += [f"{gx0 - g:.3f} {y:.3f} m {gx0 - g - L:.3f} {y:.3f} l S", f"{gx1 + g:.3f} {y:.3f} m {gx1 + g + L:.3f} {y:.3f} l S"]
    return o + ["Q"]

def imprenta(frentes_pdf, dorsos_pdf, salida, formato="poker", pliego="A3", titulo=""):
    """Arma la versión de imprenta a partir de PDFs de una tarjeta por página.
    frentes_pdf: frentes (tamaño naipe o ya con sangrado). dorsos_pdf: 1 página (dorso común) o una por frente.
    Escribe <salida>-carta-a-carta.pdf (F1, D1, F2, D2…, con TrimBox/BleedBox) y
    <salida>-pliegos-<pliego>.pdf (frentes y dorsos impuestos, dorsos espejados para girar por el borde largo)."""
    import pikepdf
    src_f = pikepdf.open(frentes_pdf); src_d = pikepdf.open(dorsos_pdf)
    nf, nd = len(src_f.pages), len(src_d.pages)
    if nd not in (1, nf): raise ValueError("dorsos: 1 página o una por frente")
    caras = pikepdf.new()
    for i in range(nf):
        _con_sangrado(caras, src_f.pages[i], formato)
        _con_sangrado(caras, src_d.pages[i if nd > 1 else 0], formato)
    caras.docinfo["/Title"] = f"{titulo} · imprenta carta a carta"
    caras.docinfo["/Creator"] = f"{SELLO} · estilo.py"
    a = f"{salida}-carta-a-carta.pdf"; caras.save(a)

    # pliegos imponibles
    PW, PH = {"A3": (297, 420), "SA3": (320, 450), "A4": (210, 297)}[pliego]
    cw, ch = FORMATOS[formato]; pw, ph = cw + 2 * SANGRADO, ch + 2 * SANGRADO
    cols, filas = int((PW - 20) // pw), int((PH - 20) // ph)
    gx0 = (PW - cols * pw) / 2 * _PT; gy0 = (PH - filas * ph) / 2 * _PT
    gx1, gy1 = gx0 + cols * pw * _PT, gy0 + filas * ph * _PT
    xc = sorted({gx0 + (c * pw + SANGRADO + d) * _PT for c in range(cols) for d in (0, cw)})
    yc = sorted({gy0 + (r * ph + SANGRADO + d) * _PT for r in range(filas) for d in (0, ch)})
    pl = pikepdf.new(); n = cols * filas
    fx = [pl.copy_foreign(p.as_form_xobject()) for p in caras.pages]
    for ini in range(0, nf, n):
        for lado in (0, 1):  # 0 frentes, 1 dorsos
            ops, xo = [], pikepdf.Dictionary()
            for k, i in enumerate(range(ini, min(ini + n, nf))):
                r, c = divmod(k, cols)
                if lado: c = cols - 1 - c
                x = gx0 + c * pw * _PT; y = gy1 - (r + 1) * ph * _PT
                nombre = f"/C{k}"; xo[nombre] = fx[2 * i + lado]
                ops.append(f"q 1 0 0 1 {x:.3f} {y:.3f} cm {nombre} Do Q")
            ops += _marcas(xc, yc, gx0, gy0, gx1, gy1)
            pag = pikepdf.Dictionary(Type=pikepdf.Name.Page, MediaBox=[0, 0, PW * _PT, PH * _PT],
                                     Resources=pikepdf.Dictionary(XObject=xo),
                                     Contents=pl.make_stream("\n".join(ops).encode()))
            pl.pages.append(pikepdf.Page(pag))
    pl.docinfo["/Title"] = f"{titulo} · pliegos {pliego} ({cols}×{filas}, frente y dorso)"
    b = f"{salida}-pliegos-{pliego}.pdf"; pl.save(b)
    return a, b, dict(tarjetas=nf, por_pliego=n, pliegos=-(-nf // n))

def imprenta_desde_html(cabeza_html, frentes, dorso_html, carpeta, nombre, formato="poker", titulo=None):
    """Para generadores con su propio CSS (Taberna, Dash): cabeza_html = '<!DOCTYPE html>…<style>…</style></head>'.
    Las tarjetas se exportan a tamaño naipe y el sangrado se fabrica estirando el borde."""
    os.makedirs(carpeta, exist_ok=True)
    base = os.path.join(carpeta, nombre)
    tf, td = base + ".frentes.tmp.pdf", base + ".dorso.tmp.pdf"
    _pdf_de_html(cabeza_html + "<body>" + sueltas_imprenta(frentes, formato) + "</body></html>", tf)
    _pdf_de_html(cabeza_html + "<body>" + sueltas_imprenta([dorso_html], formato) + "</body></html>", td)
    r = imprenta(tf, td, base, formato, titulo=titulo or nombre)
    os.remove(tf); os.remove(td)
    return r

def exportar_imprenta(temas, frentes, dorso_html, css, carpeta, nombre, formato="poker", titulo=None, dorso_con_sangrado=True):
    """Atajo para generadores que usan este módulo: HTML de frentes + un dorso → carpeta imprenta/.
    dorso_html: normalmente dorso(tema, sangrado=True)."""
    os.makedirs(carpeta, exist_ok=True)
    base = os.path.join(carpeta, nombre)
    tf, td = base + ".frentes.tmp.pdf", base + ".dorso.tmp.pdf"
    _pdf_de_html(documento(temas, [sueltas_imprenta(frentes, formato)], css), tf)
    _pdf_de_html(documento(temas, [sueltas_imprenta([dorso_html], formato, ya_con_sangrado=dorso_con_sangrado)], css), td)
    r = imprenta(tf, td, base, formato, titulo=titulo or nombre)
    os.remove(tf); os.remove(td)
    return r
