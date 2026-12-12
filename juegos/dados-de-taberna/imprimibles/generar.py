# Generador de imprimibles: Dados de Taberna
# Uso: python3 generar.py <salida.html> [fonts-inline.css] [imprenta]
#   imprenta: además arma ../imprenta/ (sangrado 3 mm, carta a carta y pliegos A3).
# Tarjetas de póker 63x88 mm, 9 por A4 con marcas de corte.
import sys, html

OUT = sys.argv[1]
FONTS = open(sys.argv[2]).read() if len(sys.argv) > 2 else ""

CW, CH = 63, 88            # tamaño de tarjeta (mm)
COLS, ROWS = 3, 3
PW, PH = 210, 297
ML = (PW - CW * COLS) / 2  # 10.5
MT = (PH - CH * ROWS) / 2  # 16.5

INK = "#3b2614"

# ---------- dados en SVG ----------
PIPS = {
    1: [(50, 50)],
    2: [(28, 28), (72, 72)],
    3: [(28, 28), (50, 50), (72, 72)],
    4: [(28, 28), (72, 28), (28, 72), (72, 72)],
    5: [(28, 28), (72, 28), (50, 50), (28, 72), (72, 72)],
    6: [(28, 26), (72, 26), (28, 50), (72, 50), (28, 74), (72, 74)],
}

def die(face, fill="#fbf6ea", pip=INK, size=6, stroke=None, glyph_color=None):
    stroke = stroke or INK
    inner = ""
    if isinstance(face, int):
        r = 9.5 if face != 6 else 8.5
        inner = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pip}"/>' for x, y in PIPS[face])
    else:
        g = {"*": "★", "r": "↻", "?": "?", "x": "–"}.get(face, face)
        fs = 60 if face != "r" else 62
        inner = (f'<text x="50" y="52" text-anchor="middle" dominant-baseline="central" '
                 f'font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" fill="{glyph_color or pip}">{g}</text>')
    return (f'<svg class="die" style="width:{size}mm;height:{size}mm" viewBox="0 0 100 100">'
            f'<rect x="5" y="5" width="90" height="90" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'
            f'{inner}</svg>')

def dice(faces, size=5, **kw):
    return '<span class="dice">' + "".join(die(f, size=size, **kw) for f in faces) + "</span>"

# ---------- datos de los dados trucados ----------
# map: cara -> (resultado, tipo) ; tipo: "=" igual, "a" automático, "o" opcional
DADOS = [
    dict(key="diablo", nombre="Cabeza de Diablo", color="Set rojo", fill="#cf1f2a", pip="#ffffff",
         tag="Comodín", sello=1, uso="1 dado por tirada",
         efecto="En cada tirada, <b>un 1</b> puede ser <b>comodín</b>: cualquier número que te falte para completar un <b>trío, repetición o escalera</b> de esa tirada. Si no, vale 100 como siempre.",
         nota="El comodín no sirve como 1 o 5 suelto.",
         mapa={1: ("*", "o")}),
    dict(key="suerte", nombre="Dado de la Suerte", color="Set amarillo", fill="#f3be1a", pip="#ffffff",
         tag="Bendición", sello=1, uso="1 dado por tirada",
         efecto="En cada tirada podés convertir <b>un dado</b>: un <b>2 en 1</b> o un <b>3 en 5</b>.",
         nota="Girá el dado a la cara nueva antes de apartar.",
         mapa={2: (1, "o"), 3: (5, "o")}),
    dict(key="impar", nombre="Dado Impar", color="Set verde", fill="#3c9a3a", pip="#ffffff",
         tag="Bendición", sello=3, uso="1 dado por tirada",
         efecto="En cada tirada podés <b>relanzar un dado par</b> (2, 4 o 6) antes de apartar. El nuevo resultado queda, sea cual sea.",
         nota="Si el relanzamiento te salva del fallo, no es fallo.",
         mapa={2: ("r", "o"), 4: ("r", "o"), 6: ("r", "o")}),
    dict(key="par", nombre="Dado Par", color="Set azul", fill="#1f4fb0", pip="#ffffff",
         tag="Pares", sello=4, uso="2 dados por tirada",
         efecto="En cada tirada podés <b>sumarle 1</b> a <b>hasta dos dados</b> impares: 1→2, 3→4, 5→6. Ideal para tríos y repeticiones de pares.",
         nota="Ojo: un 1 o un 5 convertido deja de puntuar suelto.",
         mapa={1: (2, "o"), 3: (4, "o"), 5: (6, "o")}),
    dict(key="antioco", nombre="Dado de San Antíoco", color="Set violeta", fill="#5e2d8e", pip="#ffffff",
         tag="Imán de 3", sello=3, uso="1 dado por tirada",
         efecto="En cada tirada, <b>un 2 o un 4</b> puede pasar a <b>3</b>. Los <b>tríos de 3</b> valen el doble: 600.",
         nota="El doble se aplica también a 4, 5 y 6 treses.",
         mapa={2: (3, "o"), 4: (3, "o")}),
    dict(key="pesado", nombre="Dado Pesado", color="Set naranja", fill="#f0761c", pip="#ffffff",
         tag="Cargado", sello=1, uso="1 dado por tirada",
         efecto="Pesan del lado del 6 y tienden a caer en 1. En cada tirada, <b>un 6</b> se da vuelta y pasa a <b>1</b>.",
         nota="Girá el dado: el 1 está del lado opuesto al 6.",
         mapa={6: (1, "o")}),
    dict(key="balatro", nombre="Dado Comodín", color="Set cyan", fill="#4cc0e8", pip="#ffffff",
         tag="Comodín", sello="?", uso="1 vez por turno",
         efecto="<b>Una vez por turno</b>, después de tirar, elegís libremente qué número (1 a 6) muestra <b>un dado</b>, pero <b>solo para completar un trío, repetición o escalera</b>.",
         nota="No sirve para fabricar un 1 o 5 suelto.",
         mapa={f: ("?", "o") for f in range(1, 7)}),
    dict(key="trinidad", nombre="Santísima Trinidad", color="Set magenta", fill="#e23a8e", pip="#ffffff",
         tag="Trío sagrado", sello=3, uso="2 dados por tirada",
         efecto="En cada tirada, <b>hasta dos dados</b> que salgan <b>1 o 2</b> pueden contar como <b>3</b>, para armar tríos, repeticiones o escaleras.",
         nota="Un 1 convertido en 3 deja de valer 100.",
         mapa={1: (3, "o"), 2: (3, "o")}),
    dict(key="maldicion", nombre="Dado Maldito", color="Set negro", fill="#1c1f26", pip="#ffffff",
         tag="Maldición", sello=2, uso="Todos, siempre",
         efecto="Hándicap. En <b>todos</b> los dados y siempre: <b>1 pasa a 2</b> y <b>6 pasa a 5</b>. Te quedás sin unos.",
         nota="Para el que perdió la apuesta, el campeón o el que quiera un desafío.",
         mapa={1: (2, "a"), 6: (5, "a")}),
]

def conv_table(d):
    tops, bots, marks = [], [], []
    for f in range(1, 7):
        tops.append(f'<td>{die(f, size=6.8)}</td>')
        if f in d["mapa"]:
            res, t = d["mapa"][f]
            bots.append(f'<td>{die(res, fill=d["fill"], pip=d["pip"], size=6.8, stroke="#2a1a0c")}</td>')
            marks.append(f'<td class="mk {"opt" if t=="o" else "auto"}">{"puede" if t=="o" else "pasa a"}</td>')
        else:
            bots.append(f'<td>{die(f, fill=d["fill"], pip=d["pip"], size=6.8, stroke="#2a1a0c")}</td>')
            marks.append('<td class="mk same">igual</td>')
    return ('<table class="conv"><tr class="lbl"><th colspan="6">Sale ▸ cuenta como</th></tr>'
            f'<tr>{"".join(tops)}</tr><tr>{"".join(marks)}</tr><tr>{"".join(bots)}</tr></table>')

def card(body, cls=""):
    return f'<div class="card {cls}"><div class="frame"><i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i>{body}</div></div>'

def head(title, sub=None):
    s = f'<div class="sub">{sub}</div>' if sub else ""
    return f'<div class="hd"><div class="ttl">{title}</div>{s}</div><div class="rule"><span>◆</span></div>'

def foot(n, total, txt="Dados de Taberna"):
    return f'<div class="ft">{txt} · {n}/{total}</div>'

TOTAL = 18

def dice_card(i, d):
    body = (head(d["nombre"], d["color"]) +
            f'<div class="dz"><div class="big">{die(d["sello"], fill=d["fill"], pip=d["pip"], size=16, stroke="#2a1a0c")}</div>'
            f'<div class="tagbox"><span class="tag">{d["tag"]}</span><span class="odds">Uso:<br><b>{d["uso"]}</b></span></div></div>'
            f'<p class="fx">{d["efecto"]}</p>' + conv_table(d) +
            f'<p class="nt">{d["nota"]}</p>' + foot(9 + i, TOTAL, "Set trucado"))
    return card(body, "dc")

# ---------- tarjetas de reglas ----------
def t_portada():
    return card(
        '<div class="cover">'
        '<div class="ctop">— Juego de dados —</div>'
        '<div class="ctitle">Dados<br>de<br>Taberna</div>'
        f'<div class="cdice">{dice([1,5,1,5,1,5], size=5.2)}</div>'
        '<div class="rule"><span>◆</span></div>'
        '<table class="kv">'
        '<tr><th>Jugadores</th><td>2 o más</td></tr>'
        '<tr><th>Material</th><td>6 dados del mismo color por jugador, lápiz y planilla</td></tr>'
        '<tr><th>Meta</th><td>Rápida <b>1.500</b> · Estándar <b>2.000</b> · Larga <b>4.000</b></td></tr>'
        '<tr><th>Empieza</th><td>Cada uno tira un dado: el más alto abre</td></tr>'
        '</table>'
        '<p class="obj">Gana quien primero llega o supera la meta pactada.</p>'
        '</div>' + foot(1, TOTAL), "cv")

def t_turno():
    return card(head("El turno") +
        '<ol class="steps">'
        '<li><b>Tirá los 6 dados.</b></li>'
        '<li><b>Apartá</b> al menos un dado o jugada que puntúe. Sus puntos van al <i>pozo del turno</i>.</li>'
        '<li><b>Plantate</b> y anotá el pozo en tu marcador, <b>o arriesgá</b> y tirá los dados que te quedan.</li>'
        '<li><b>Dados calientes:</b> si apartaste los 6, recuperalos todos y seguí tirando con el pozo intacto.</li>'
        '<li><b>Fallo:</b> si una tirada no da nada que puntúe, perdés todo el pozo del turno. Tu marcador no baja.</li>'
        '</ol>' + foot(2, TOTAL))

def t_sueltos():
    return card(head("Dados sueltos") +
        '<table class="pts">'
        f'<tr><td>{die(1,size=7)}</td><td class="eq">Cada 1</td><td class="v">100</td></tr>'
        f'<tr><td>{die(5,size=7)}</td><td class="eq">Cada 5</td><td class="v">50</td></tr>'
        f'<tr><td>{dice([2,3,4,6],size=4.4)}</td><td class="eq">Sueltos</td><td class="v">0</td></tr>'
        '</table>'
        '<div class="box"><b>Regla de oro.</b> Toda jugada sale <b>servida en una misma tirada</b>. No se suman dados de tiradas anteriores.</div>'
        '<p class="sm">En una tirada podés apartar varias jugadas a la vez: escalera menor + un 5 = 550.</p>'
        + foot(3, TOTAL))

def t_trios():
    rows = ""
    base = {1: 1000, 2: 200, 3: 300, 4: 400, 5: 500, 6: 600}
    fmt = lambda n: f"{n:,}".replace(",", ".")
    for f in range(1, 7):
        b = base[f]
        rows += (f'<tr{" class=hl" if f==1 else ""}><td>{die(f,size=4.6)}</td>'
                 f'<td>{fmt(b)}</td><td>{fmt(b*2)}</td><td>{fmt(b*4)}</td><td>{fmt(b*8)}</td></tr>')
    return card(head("Tríos y repeticiones", "iguales en la misma tirada") +
        '<table class="grid"><tr><th></th><th>×3</th><th>×4</th><th>×5</th><th>×6</th></tr>' + rows + '</table>'
        '<p class="sm">Trío de 1 = <b>1.000</b>; el resto, número × 100. Cada dado igual extra <b>duplica</b>: 4 iguales ×2, 5 iguales ×4, 6 iguales ×8.</p>'
        + foot(4, TOTAL))

def t_escaleras():
    return card(head("Escaleras", "servidas en una sola tirada") +
        '<div class="esc">'
        f'<div><span class="nm">Menor</span>{dice([1,2,3,4,5],size=4.6)}<span class="v">500</span></div>'
        f'<div><span class="nm">Mayor</span>{dice([2,3,4,5,6],size=4.6)}<span class="v">750</span></div>'
        f'<div><span class="nm">Completa</span>{dice([1,2,3,4,5,6],size=4.6)}<span class="v">1.500</span></div>'
        '</div>'
        '<p class="sm">Siempre ascendentes y sin dar la vuelta: 5-6-1-2-3 <b>no vale</b>. Con 1-2-3-4-5-6 se cobra solo la completa.</p>'
        + foot(5, TOTAL))

def t_ejemplos():
    return card(head("Ejemplos") +
        '<div class="ex">'
        f'<div>{dice([1,1,1,5,3,4],size=4.3)}<p>Tres 1 + un 5 = <b>1.050</b>. Te quedan 2 dados.</p></div>'
        f'<div>{dice([5,5,5,5,2,3],size=4.3)}<p>Cuatro 5 = 500 × 2 = <b>1.000</b>.</p></div>'
        f'<div>{dice([2,3,4,5,6,6],size=4.3)}<p>Escalera mayor = <b>750</b>. El 6 extra no puntúa: lo relanzás.</p></div>'
        f'<div>{dice([1,1],size=4.3)}<p>Ya tenías un 1 apartado y salen dos 1: no es trío, son <b>200</b>.</p></div>'
        '</div>' + foot(6, TOTAL))

def t_opcionales():
    return card(head("Reglas de mesa", "opcionales: pactarlas antes") +
        '<ul class="opt">'
        '<li><b>Revancha.</b> Cuando alguien llega a la meta, los demás juegan un último turno. Gana el puntaje más alto.</li>'
        '<li><b>Abrir marcador.</b> Para anotar por primera vez necesitás 300 o 500 en un solo turno.</li>'
        '<li><b>Apuesta.</b> Todos ponen lo mismo al pozo antes de empezar. El ganador se lleva todo.</li>'
        '</ul>' + foot(7, TOTAL))

def t_trucados():
    return card(head("Sets trucados", "un color por jugador") +
        '<ol class="steps sm2">'
        '<li><b>Elegí un color</b> y tirá siempre tus 6 dados de ese color. Blanco = dados comunes.</li>'
        '<li><b>Dejá tu tarjeta a la vista</b> para que todos sepan qué hace tu set.</li>'
        '<li><b>Usá el poder</b> después de tirar y <b>girá el dado</b> a su cara nueva antes de apartar.</li>'
        '<li>Un dado convertido <b>no vuelve a transformarse</b>.</li>'
        '<li>El fallo se mira <b>después</b> de usar el poder.</li>'
        '</ol>'
        '<div class="box"><b>Sin dados de colores:</b> todos tiran los mismos 6 dados y cada jugador elige o saca al azar una tarjeta de set, que define su poder.</div>'
        + foot(8, TOTAL))

def t_indice():
    rows = "".join(
        f'<tr><td>{die(d["sello"], fill=d["fill"], pip=d["pip"], size=4.4, stroke="#2a1a0c")}</td><td><b>{d["nombre"]}</b></td><td>{d["color"].replace("Set ","").capitalize()}</td></tr>'
        for d in DADOS)
    rows = f'<tr><td>{die(6, size=4.4)}</td><td><b>Dado común</b></td><td>Blanco</td></tr>' + rows
    return card(head("Los diez sets") + f'<table class="idx">{rows}</table>' + foot(9, TOTAL))

# orden de la hoja 1 (reglas): 9 tarjetas
reglas = [t_portada(), t_turno(), t_sueltos(), t_trios(), t_escaleras(), t_ejemplos(), t_opcionales(), t_trucados(), t_indice()]
# arreglar numeración del índice: los dados van 10..18
dados = [dice_card(i + 1, d) for i, d in enumerate(DADOS)]

def dorso():
    return ('<div class="card back"><div class="bframe">'
            f'<div class="bcenter"><div class="bdie">{die(5, fill="#f4ead5", pip="#5a3a1c", size=16, stroke="#5a3a1c")}</div>'
            '<div class="btitle">Dados<br>de Taberna</div></div></div></div>')

def page(cards, title):
    marks = ""
    xs = [ML + CW * i for i in range(COLS + 1)]
    ys = [MT + CH * j for j in range(ROWS + 1)]
    for x in xs:
        marks += f'<i class="cm v" style="left:{x}mm;top:{MT-7}mm"></i><i class="cm v" style="left:{x}mm;top:{MT+CH*ROWS+2}mm"></i>'
    for y in ys:
        marks += f'<i class="cm h" style="top:{y}mm;left:{ML-7}mm"></i><i class="cm h" style="top:{y}mm;left:{ML+CW*COLS+2}mm"></i>'
    return (f'<section class="page"><div class="pt">{title}</div>{marks}'
            f'<div class="sheet">{"".join(cards)}</div></section>')

def planilla():
    cols = 6
    rows = 19
    head_cells = "".join('<th><div class="pl">Jugador</div><div class="pd">Color del set</div></th>' for _ in range(cols))
    body = "".join(f'<tr><td class="r">{r}</td>' + '<td></td>' * cols + '</tr>' for r in range(1, rows + 1))
    return ('<section class="page planilla"><div class="pframe">'
            '<div class="ptitle">Planilla de partida</div><div class="psub">Dados de Taberna</div><div class="rule"><span>◆</span></div>'
            '<div class="pmeta"><span>Meta: ☐ 1.500 ☐ 2.000 ☐ 4.000 ☐ ______</span><span>Apuesta: __________</span><span>Pozo: __________</span><span>Fecha: ________</span></div>'
            f'<table class="score"><tr><th class="r">Ronda</th>{head_cells}</tr>{body}'
            '<tr class="tot"><td class="r">Total</td>' + '<td></td>' * cols + '</tr></table>'
            '<p class="ptip">Anotá el acumulado de cada jugador al final de su turno. Un fallo se anota como “—”.</p>'
            '<div class="prem"><b>Recordatorio:</b> 1 = 100 · 5 = 50 · Tres 1 = 1.000 · Tres 2 a 6 = número × 100 · 4, 5 y 6 iguales = ×2, ×4, ×8 · '
            'Escalera 1-5 = 500 · 2-6 = 750 · 1-6 = 1.500</div>'
            '</div></section>')

CSS = f"""
{FONTS}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #ddd; }}
body {{ font-family: 'EB Garamond', 'Liberation Serif', serif; color: {INK}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.page {{ width: {PW}mm; height: {PH}mm; position: relative; background: #fff; margin: 0 auto 8mm; page-break-after: always; overflow: hidden; }}
@media print {{ html, body {{ background: #fff; }} .page {{ margin: 0; }} }}
.pt {{ position: absolute; top: 5mm; left: 0; right: 0; text-align: center; font: 600 8pt 'Cinzel', serif; letter-spacing: .08em; color: #8a7357; }}
.sheet {{ position: absolute; left: {ML}mm; top: {MT}mm; width: {CW*COLS}mm; height: {CH*ROWS}mm; display: grid; grid-template-columns: repeat({COLS}, {CW}mm); grid-template-rows: repeat({ROWS}, {CH}mm); }}
.cm {{ position: absolute; background: #000; }}
.cm.v {{ width: .2mm; height: 5mm; margin-left: -.1mm; }}
.cm.h {{ height: .2mm; width: 5mm; margin-top: -.1mm; }}
.card {{ width: {CW}mm; height: {CH}mm; position: relative; padding: 2.6mm;
  background: radial-gradient(ellipse at 50% 40%, #fbf4e2 0%, #f3e6c8 70%, #ead9b4 100%);
  outline: .1mm dashed #c9b48f; outline-offset: -.05mm; }}
.frame {{ position: relative; height: 100%; border: .55mm solid #5a3a1c; border-radius: 1.6mm; padding: 2.2mm 2.6mm 5mm;
  box-shadow: inset 0 0 0 .7mm #f3e6c8, inset 0 0 0 .9mm #8a6a44; display: flex; flex-direction: column; }}
.c {{ position: absolute; width: 2.4mm; height: 2.4mm; background: #5a3a1c; transform: rotate(45deg); }}
.c.tl {{ top: -1.5mm; left: -1.5mm; }} .c.tr {{ top: -1.5mm; right: -1.5mm; }}
.c.bl {{ bottom: -1.5mm; left: -1.5mm; }} .c.br {{ bottom: -1.5mm; right: -1.5mm; }}
.hd {{ text-align: center; }}
.ttl {{ font: 800 10.2pt/1.05 'Cinzel', serif; letter-spacing: .02em; color: #4a2c12; }}
.sub {{ font: italic 7.6pt/1.1 'EB Garamond', serif; color: #6d5032; margin-top: .4mm; }}
.rule {{ display: flex; align-items: center; gap: 1.2mm; height: 2.6mm; margin: .6mm 3mm 1.6mm; }}
.rule:before, .rule:after {{ content: ''; flex: 1; border-top: .25mm solid #8a6a44; }}
.rule span {{ font: 5.5pt/1 'DejaVu Sans', sans-serif; color: #5a3a1c; }}
.ft {{ position: absolute; bottom: 1.3mm; left: 0; right: 0; text-align: center; font: 600 5pt 'Cinzel', serif; letter-spacing: .1em; color: #9b8263; }}
.die {{ display: inline-block; vertical-align: middle; }}
.dice {{ display: inline-flex; gap: .6mm; }}
b {{ font-weight: 700; color: #2e1a08; }}
p, li, td {{ font-size: 8.4pt; line-height: 1.18; }}
.sm {{ font-size: 7.6pt; margin-top: 1.6mm; text-align: center; }}
.box {{ margin-top: 2mm; border: .3mm solid #8a6a44; background: rgba(255,250,235,.7); border-radius: 1mm; padding: 1.4mm 1.8mm; font-size: 8pt; line-height: 1.2; text-align: center; }}
/* portada */
.cv .frame {{ padding-top: 3mm; }}
.cover {{ text-align: center; }}
.ctop {{ font: italic 7.5pt 'EB Garamond', serif; color: #6d5032; }}
.ctitle {{ font: 800 17pt/1 'Cinzel', serif; color: #6b1f14; margin: 1.5mm 0 1.8mm; letter-spacing: .03em; }}
.cdice {{ margin-bottom: .4mm; }}
.kv {{ width: 100%; border-collapse: collapse; text-align: left; }}
.kv th {{ font: 600 6pt 'Cinzel', serif; color: #6d5032; padding: .55mm 1mm .55mm 0; vertical-align: top; white-space: nowrap; }}
.kv td {{ font-size: 7.6pt; padding: .35mm 0; line-height: 1.12; }}
.obj {{ margin-top: 1.6mm; font-style: italic; font-size: 7.8pt; }}
/* pasos */
.steps {{ padding-left: 4.2mm; }}
.steps li {{ margin-bottom: 1.25mm; padding-left: .5mm; }}
.steps li::marker {{ font: 800 8pt 'Cinzel', serif; color: #6b1f14; }}
.steps.sm2 li {{ font-size: 8pt; margin-bottom: 1.1mm; }}
/* puntos */
.pts {{ width: 100%; border-collapse: collapse; margin-top: 1mm; }}
.pts td {{ padding: 1.1mm .5mm; border-bottom: .2mm dotted #a88b62; vertical-align: middle; }}
.pts .eq {{ font-size: 9pt; padding-left: 2mm; }}
.pts .v, .esc .v {{ font: 800 11pt 'Cinzel', serif; text-align: right; color: #6b1f14; }}
.grid {{ width: 100%; border-collapse: collapse; margin-top: .5mm; text-align: center; }}
.grid th {{ font: 800 7.6pt 'Cinzel', serif; color: #6b1f14; padding-bottom: .6mm; border-bottom: .3mm solid #8a6a44; }}
.grid td {{ font: 600 8.2pt 'EB Garamond', serif; padding: .45mm 0; border-bottom: .2mm dotted #b49a72; }}
.grid tr.hl td {{ background: rgba(160,60,30,.09); }}
.grid td:nth-child(2) {{ font-weight: 700; }}
.esc div {{ display: grid; grid-template-columns: 11mm 1fr 8.5mm; align-items: center; padding: 1.3mm 0; border-bottom: .2mm dotted #a88b62; }}
.esc .nm {{ font: 600 5.6pt 'Cinzel', serif; }}
.esc .dice {{ gap: .4mm; }}
.esc .v {{ font-size: 9.5pt; }}
.ex > div {{ margin-bottom: 1.35mm; padding-bottom: 1.1mm; border-bottom: .2mm dotted #a88b62; }}
.ex > div:last-child {{ border: 0; }}
.ex p {{ font-size: 7.8pt; margin-top: .5mm; }}
.opt {{ list-style: none; }}
.opt li {{ margin-bottom: 1.8mm; padding-left: 3mm; text-indent: -3mm; }}
.opt li:before {{ content: '◆ '; color: #6b1f14; font-size: 6pt; }}
.idx {{ width: 100%; border-collapse: collapse; }}
.idx td {{ padding: .5mm .6mm; border-bottom: .2mm dotted #b49a72; font-size: 7.6pt; vertical-align: middle; }}
.idx td:last-child {{ font-style: italic; color: #6d5032; text-align: right; font-size: 7pt; }}
/* tarjetas de dado */
.dc .frame {{ padding-top: 2mm; }}
.dz {{ display: flex; align-items: center; justify-content: center; gap: 3mm; margin: -.4mm 0 1.2mm; }}
.big .die {{ filter: drop-shadow(.4mm .6mm .4mm rgba(60,30,10,.35)); }}
.tagbox {{ display: flex; flex-direction: column; gap: 1mm; align-items: flex-start; }}
.tag {{ font: 800 6.4pt 'Cinzel', serif; letter-spacing: .06em; text-transform: uppercase; background: #5a3a1c; color: #f6ecd4; padding: .5mm 1.6mm; border-radius: .8mm; }}
.odds {{ font-size: 7.6pt; line-height: 1.1; }}
.fx {{ font-size: 8.5pt; line-height: 1.17; text-align: center; }}
.conv {{ width: 100%; border-collapse: collapse; margin-top: 1.4mm; text-align: center; border: .25mm solid #8a6a44; border-radius: 1mm; background: rgba(255,250,235,.55); }}
.conv th {{ font: 600 6pt 'Cinzel', serif; letter-spacing: .05em; color: #6d5032; padding: .5mm 0 .2mm; }}
.conv td {{ padding: 0 .2mm; line-height: 0; }}
.conv td.mk {{ font: italic 6.2pt/1.7 'EB Garamond', serif; color: #8a7357; }}
.conv td.mk.auto {{ color: #6b1f14; font-weight: 700; font-style: normal; }}
.conv td.mk.opt {{ color: #1f56a0; font-weight: 700; }}
.conv tr:last-child td {{ padding-bottom: .8mm; }}
.nt {{ font-size: 7.6pt; font-style: italic; text-align: center; margin-top: 1.1mm; color: #5a3f24; line-height: 1.15; }}
/* dorso */
.back {{ background: #5a3a1c; padding: 2.6mm; outline: .1mm dashed #c9b48f; outline-offset: -.05mm; }}
.bframe {{ height: 100%; border: .5mm solid #e6cf9f; border-radius: 1.6mm; display: flex; align-items: center; justify-content: center;
  background: repeating-linear-gradient(45deg, #5a3a1c 0 2.2mm, #634122 2.2mm 4.4mm); box-shadow: inset 0 0 0 1.3mm #5a3a1c, inset 0 0 0 1.6mm #c9a96e; }}
.bcenter {{ text-align: center; background: #5a3a1c; border: .4mm solid #e6cf9f; border-radius: 50%; width: 38mm; height: 38mm; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 1.5mm; }}
.btitle {{ font: 800 8.4pt/1.05 'Cinzel', serif; color: #f1ddb0; letter-spacing: .05em; }}
/* planilla */
.planilla {{ padding: 12mm; background: #fff; }}
.pframe {{ height: 100%; border: .7mm solid #5a3a1c; border-radius: 2mm; padding: 6mm 7mm; box-shadow: inset 0 0 0 1mm #fff, inset 0 0 0 1.3mm #8a6a44;
  background: radial-gradient(ellipse at 50% 30%, #fbf4e2 0%, #f3e6c8 75%, #ead9b4 100%); }}
.ptitle {{ font: 800 20pt 'Cinzel', serif; text-align: center; color: #4a2c12; }}
.psub {{ font: italic 11pt 'EB Garamond', serif; text-align: center; color: #6d5032; }}
.planilla .rule span {{ background: #f6ecd4; }}
.pmeta {{ display: flex; justify-content: space-between; font: 600 9.5pt 'EB Garamond', serif; margin: 2mm 0 4mm; }}
.score {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
.score th, .score td {{ border: .3mm solid #6d5032; height: 9.4mm; }}
.score th {{ height: 13mm; text-align: left; padding: 1mm 1.5mm; vertical-align: top; background: rgba(90,58,28,.08); }}
.score .pl {{ font: 600 7pt 'Cinzel', serif; }}
.score .pd {{ font: italic 7pt 'EB Garamond', serif; color: #6d5032; margin-top: 4.5mm; border-top: .2mm dotted #8a6a44; padding-top: .3mm; }}
.score .r {{ width: 15mm; text-align: center; font: 800 10pt 'Cinzel', serif; vertical-align: middle; }}
.score th.r {{ font-size: 8pt; text-align: center; vertical-align: middle; }}
.score tr.tot td {{ height: 13mm; border-top: .9mm double #5a3a1c; }}
.score tr.tot .r {{ font-size: 8.5pt; }}
.ptip {{ font-size: 9pt; font-style: italic; text-align: center; margin: 3mm 0 2.5mm; }}
.prem {{ font-size: 9pt; text-align: center; border: .3mm solid #8a6a44; border-radius: 1.2mm; padding: 2mm 3mm; background: rgba(255,250,235,.7); line-height: 1.3; }}
"""


# ---------- imprenta: sangrado 3 mm, carta a carta + pliegos A3 (juegos/_estilo/estilo.py) ----------
# Sin sombras con desenfoque: Chrome las convierte en imagen y en imprenta conviene que todo sea vectorial.
CSS_IMPRENTA = ".big .die { filter: none !important; }"

def _imprenta(nombre, frentes, titulo):
    import os
    aqui = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(aqui, "..", "..", "_estilo"))
    import estilo as E
    cabeza = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title><style>{CSS}{CSS_IMPRENTA}</style></head>'
    print(E.imprenta_desde_html(cabeza, frentes, dorso(), os.path.join(aqui, "..", "imprenta"), nombre, titulo=titulo))

if len(sys.argv) > 3 and sys.argv[3] == "imprenta":
    _imprenta("dados-de-taberna-imprenta", reglas + dados, "Dados de Taberna · Piltrafa Nº 01")

htmlout = (
    '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Dados de Taberna · Imprimibles</title>'
    f'<style>{CSS}</style></head><body>'
    + page(reglas, "DADOS DE TABERNA · HOJA 1 · REGLAS · cortá por las marcas")
    + page(dados, "DADOS DE TABERNA · HOJA 2 · SETS TRUCADOS · cortá por las marcas")
    + page([dorso() for _ in range(9)], "DORSOS · imprimir al dorso de las hojas 1 y 2 (doble faz, giro por borde largo)")
    + planilla()
    + '</body></html>')
open(OUT, "w").write(htmlout)
print("ok", OUT)
