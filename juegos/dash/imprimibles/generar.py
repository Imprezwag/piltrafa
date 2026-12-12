# Generador de imprimibles: Dash
# Uso: python3 generar.py <salida.html> [fonts-dash.css] [ayudas|mazo]
#   ayudas (por defecto): tarjetas de reglas, especiales, ayudas, dorsos y planilla.
#   mazo: las 50 cartas del mazo propio de Dash + 4 ayudas rápidas, y dorsos.
#   imprenta: arma ../imprenta/ (ayudas y mazo con sangrado 3 mm, carta a carta y pliegos A3). La salida html no se usa.
# Tarjetas de póker 63x88 mm, 9 por A4 con marcas de corte + dorsos + planilla A4.
# Los colores y tipografías están arriba (TOKENS) para poder cambiarlos por el estilo común de juegos/_estilo/.
import sys

OUT = sys.argv[1]
FONTS = open(sys.argv[2]).read() if len(sys.argv) > 2 else ""
MODO = sys.argv[3] if len(sys.argv) > 3 else "ayudas"

# ---------- TOKENS de estilo ----------
INK = "#1c2233"      # noche: texto y dorso
PAPER = "#f6f0e4"    # papel
PAPER2 = "#ece3d0"   # papel sombra
MUTED = "#6b6a72"
ACC = "#e0503a"      # coral: acento de marca
DISPLAY = "'Fraunces', 'DejaVu Serif', serif"
TEXT = "'Inter', 'Liberation Sans', sans-serif"

# Las 5 especiales: carta, nombre, color, verbo, poder
ESPECIALES = [
    dict(k="dj", carta="7", nombre="DJ", col="#7a4fa3", verbo="Mezclar",
         poder="Mezclás las cartas de <b>otro jugador</b> y se las dejás en su cuadrado. Ya no sabe cuál es cuál.",
         tip="Ideal contra el que tiene todo memorizado."),
    dict(k="pescador", carta="9", nombre="Pescador", col="#2f8a7e", verbo="Pescar",
         poder="Robás una carta del mazo y la sumás a <b>tus</b> cartas <b>sin mirarla</b>.",
         tip="Es un castigo: si lo sacás, pensá si no te conviene quedártelo. Solo con mazo de 50."),
    dict(k="cientifico", carta="Sota", nombre="Científico", col="#d9912a", verbo="Mirarte",
         poder="Mirás <b>una de tus</b> cartas y la volvés a dejar en su lugar.",
         tip="Usalo en las de arriba, las que nunca viste."),
    dict(k="detective", carta="Caballo", nombre="Detective", col="#2f67b0", verbo="Espiar",
         poder="Mirás <b>una carta de otro</b> jugador sin que la vean los demás.",
         tip="Sirve para saber a quién robarle con el Rey."),
    dict(k="ladron", carta="Rey", nombre="Ladrón", col=ACC, verbo="Cambiar",
         poder="Cambiás <b>una de tus</b> cartas por <b>una de otro</b> jugador, sin mirar ninguna.",
         tip="Sacate de encima esa carta que sabés que es alta."),
]
ESP = {e["k"]: e for e in ESPECIALES}

CW, CH = 63, 88
COLS, ROWS = 3, 3
PW, PH = 210, 297
ML = (PW - CW * COLS) / 2
MT = (PH - CH * ROWS) / 2

# ---------- íconos SVG (diseño propio, trazo simple) ----------
def svg(body, size, vb="0 0 48 48", cls="ic"):
    return f'<svg class="{cls}" style="width:{size}mm;height:{size}mm" viewBox="{vb}">{body}</svg>'

def icon(k, col, size=10, bg=True):
    s = f'fill="none" stroke="{PAPER if bg else col}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
    f = PAPER if bg else col
    circ = f'<circle cx="24" cy="24" r="23" fill="{col}"/>' if bg else ""
    paths = {
        # mezclar: dos flechas cruzadas
        "dj": f'<path {s} d="M10 16h7c6 0 8 16 14 16h7M10 32h7c6 0 8-16 14-16h7"/><path {s} d="M34 12l4 4-4 4M34 28l4 4-4 4"/>',
        # pescar: anzuelo
        "pescador": f'<rect {s} x="12" y="15" width="16" height="22" rx="3"/><path {s} d="M20 22v0M17.5 24a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.5v.6"/><circle cx="20" cy="32" r="1.3" fill="{f}"/><path {s} d="M35 10v12M29 16h12"/>',
        # mirarte: ojo
        "cientifico": f'<path {s} d="M7 24c4-7 10-11 17-11s13 4 17 11c-4 7-10 11-17 11S11 31 7 24z"/><circle cx="24" cy="24" r="5" fill="{f}"/>',
        # espiar: lupa
        "detective": f'<circle {s} cx="21" cy="21" r="10"/><path {s} d="M28.5 28.5l10 10"/><circle cx="21" cy="21" r="3" fill="{f}"/>',
        # cambiar: flechas de intercambio
        "ladron": f'<path {s} d="M11 18h26l-6-6M37 30H11l6 6"/>',
    }
    return svg(circ + paths[k], size)

def mini(label="", state="hidden", w=9, col=INK, sub=""):
    """Carta chica de diagrama. state: hidden (dorso), seen (vista), face (con valor)."""
    h = w * 1.4
    if state == "hidden":
        inner = (f'<rect x="1" y="1" width="38" height="54" rx="5" fill="{INK}"/>'
                 f'<rect x="5" y="5" width="30" height="46" rx="3" fill="none" stroke="{ACC}" stroke-width="1.4" stroke-dasharray="3 2.4"/>'
                 f'<text x="20" y="30" text-anchor="middle" dominant-baseline="central" font-family="Fraunces" font-weight="900" font-size="20" fill="{PAPER}">{label or "?"}</text>')
    else:
        stroke = col
        inner = (f'<rect x="1" y="1" width="38" height="54" rx="5" fill="#fffaf0" stroke="{stroke}" stroke-width="2"/>'
                 f'<text x="20" y="29" text-anchor="middle" dominant-baseline="central" font-family="Fraunces" font-weight="900" font-size="{22 if len(label)<3 else 13}" fill="{col}">{label}</text>')
        if state == "seen":
            inner += f'<circle cx="32" cy="9" r="4" fill="{ACC}"/>'
    return f'<span class="mini" style="width:{w}mm">{svg(inner, w, "0 0 40 56", "mc")}{f"<i>{sub}</i>" if sub else ""}</span>'

def logo(size=18, light=False):
    """Marca: 2x2 de cartas, dos vistas (abajo) y dos ocultas (arriba)."""
    a = PAPER if light else INK
    b = ACC
    body = (f'<rect x="2" y="2" width="20" height="28" rx="3.5" fill="{a}"/>'
            f'<rect x="26" y="2" width="20" height="28" rx="3.5" fill="{a}"/>'
            f'<rect x="2" y="34" width="20" height="28" rx="3.5" fill="none" stroke="{b}" stroke-width="3"/>'
            f'<rect x="26" y="34" width="20" height="28" rx="3.5" fill="{b}"/>')
    return svg(body, size, "0 0 48 64", "logo")

# ---------- piezas de tarjeta ----------
def card(body, cls="", band=ACC):
    return (f'<div class="card {cls}" style="--band:{band}"><div class="in">{body}</div></div>')

def head(title, kicker=None, n=None):
    k = f'<div class="kick">{kicker}</div>' if kicker else ""
    num = f'<span class="num">{n}</span>' if n else ""
    return f'<div class="hd">{k}<div class="ttl">{num}{title}</div></div>'

def foot(txt):
    return f'<div class="ft"><span class="dash">DASH</span><span>{txt}</span></div>'

# ---------- hoja 1: reglas ----------
def t_portada():
    return card(
        '<div class="cover">'
        f'<div class="clogo">{logo(17)}</div>'
        '<div class="ctitle">Dash<span>—</span></div>'
        '<div class="csub">Cuatro cartas, dos recuerdos<br>y la suma más baja.</div>'
        '<table class="kv">'
        '<tr><th>Jugadores</th><td>2 a 6</td></tr>'
        '<tr><th>Duración</th><td>20 a 45 min</td></tr>'
        '<tr><th>Mazo</th><td>Español de 50 (o 40)</td></tr>'
        '<tr><th>Además</th><td>Papel y lapicera</td></tr>'
        '</table>'
        '<p class="obj">Cada mano, terminá con la suma más baja. Quien pasa el límite de puntos pierde la partida.</p>'
        '</div>' + foot("Reglas 1/9"), "cv")

def t_preparacion():
    grid = (f'<div class="g22"><div class="row">{mini(state="hidden")}{mini(state="hidden")}</div>'
            f'<div class="row">{mini("3","seen")}{mini("11","seen")}</div><div class="you">vos</div></div>')
    return card(head("Preparación", None, "1") +
        f'<div class="prep">{grid}<ul class="dots">'
        '<li>Repartí <b>4 cartas boca abajo</b> a cada uno, en un cuadrado de 2 × 2.</li>'
        '<li>Cada uno mira <b>una sola vez</b> las <b>2 de abajo</b>, las más cercanas.</li>'
        '<li>Las de arriba no se miran.</li></ul></div>'
        '<div class="box"><b>No se tocan.</b> Desde ahí, las cartas solo se mueven para cambiarlas o tirarlas.</div>'
        '<p class="sm">Se da vuelta la primera del mazo para empezar el pozo.</p>'
        + foot("Reglas 2/9"))

def t_turno():
    return card(head("Tu turno", "hacé una sola cosa", "2") +
        '<ol class="opts">'
        '<li><b>Robá del mazo</b> y mirala. Cambiala por una tuya (la tuya va al pozo sin mirarla) o tirala al pozo. Si es especial y la tirás, <b>se activa</b>.</li>'
        '<li><b>Tomá la del pozo.</b> Tenés que cambiarla por una tuya. No activa poder.</li>'
        '<li><b>Cantá ¡Dash!</b> si creés que sumás 6 o menos.</li>'
        '</ol>'
        '<p class="sm">Se juega hacia la derecha, como el truco. Si robaste diciendo que la tirabas, la tirás.</p>'
        + foot("Reglas 3/9"))

def t_cortar():
    return card(head("Espejito", "descarte fuera de turno", "3") +
        f'<div class="cut">{mini("5","face",10.5, sub="pozo")}<span class="eqs">=</span>{mini("5","face",10.5,ACC, sub="tuya")}</div>'
        '<p class="body">Cuando la carta de arriba del pozo tiene <b>el mismo número</b> que una tuya, tirala encima, aunque no sea tu turno. Te queda una menos.</p>'
        '<div class="box warn"><b>¿Le erraste?</b> La devolvés y robás <b>2 cartas de castigo</b> sin mirarlas.</div>'
        '<p class="sm">Vale el primero que la tira. De espejito, las especiales no activan poder. Se puede hacer desde que termina el primer turno del que dio.</p>'
        + foot("Reglas 4/9"))

def t_valores():
    rows = [("Comodín", "0", None), ("1 a 6", "su número", None), ("7", "7", "dj"), ("8", "8", None), ("9", "9", "pescador"),
            ("Sota", "10", "cientifico"), ("Caballo", "11", "detective"), ("Rey", "12", "ladron")]
    tr = ""
    for c, v, k in rows:
        ic = icon(k, ESP[k]["col"], 4.2) if k else ""
        nm = f'<span class="pw" style="color:{ESP[k]["col"]}">{ESP[k]["nombre"]}</span>' if k else ""
        tc = "v t" if len(v) > 2 else "v"
        tr += f'<tr><td class="c">{c}</td><td class="i">{ic}</td><td>{nm}</td><td class="{tc}">{v}</td></tr>'
    return card(head("Valores", "cuanto menos, mejor", "4") +
        f'<table class="vals">{tr}</table>'
        '<p class="sm">Con mazo de 40 no hay 8, 9 ni comodines: se juega sin Pescador.</p>'
        + foot("Reglas 5/9"))

def t_especiales():
    tr = "".join(
        f'<tr><td>{icon(e["k"], e["col"], 6.2)}</td><td><b>{e["carta"]}</b> · <span style="color:{e["col"]}">{e["nombre"]}</span><br><i>{e["verbo"]}</i></td></tr>'
        for e in ESPECIALES)
    return card(head("Especiales", "se activan al tirarlas", "5") +
        f'<table class="esp">{tr}</table>'
        '<ul class="dots tight">'
        '<li>Solo si salen <b>del mazo</b> y las tirás <b>en tu turno</b>.</li>'
        '<li>Cualquiera te puede exigir que cumplas el poder.</li>'
        '<li>No valen en el <b>primer ni el último</b> turno de cada uno.</li></ul>'
        + foot("Reglas 6/9"))

def t_dash():
    return card(head("¡Dash!", "cerrar la mano", "6") +
        '<p class="body">En tu turno, si creés que sumás <b>6 o menos</b>, cantá <b>¡Dash!</b> en vez de jugar. Los demás juegan una vuelta más y se da vuelta todo.</p>'
        '<table class="res"><tr><th colspan="2">Si cantaste y sumás…</th></tr>'
        '<tr class="good"><td>0</td><td><b>−10</b></td></tr>'
        '<tr class="good"><td>1 a 5</td><td>tu suma <b>−10</b> (3 → −7)</td></tr>'
        '<tr><td>justo 6</td><td><b>0</b></td></tr>'
        '<tr class="bad"><td>7 a 10</td><td><b>+10</b> de castigo</td></tr>'
        '<tr class="bad"><td>11 o más</td><td><b>+20</b> de castigo</td></tr></table>'
        '<p class="sm">El que cantó anota solo lo de la tabla. Los demás suman lo que tienen. Sin cartas, sumás 0.</p>'
        + foot("Reglas 7/9"))

def t_castigos():
    return card(head("Castigos", "cartas a ciegas", "7") +
        '<table class="pen">'
        '<tr><td>Mirar una carta de más, o antes de tiempo</td><td class="v">+1</td></tr>'
        '<tr><td>Espejito con una carta que no coincide</td><td class="v">+2</td></tr>'
        '<tr><td>Levantar una carta sin poder, moverla de lugar u otra trampa</td><td class="v">+1</td></tr>'
        '</table>'
        f'<div class="pencards">{mini(state="hidden", w=8)}{mini(state="hidden", w=8)}<span>al costado,<br>boca abajo</span></div>'
        '<p class="sm">Las cartas de castigo van al lado de tu cuadrado y no se miran nunca. Se pueden cambiar o tirar de espejito como cualquier otra.</p>'
        + foot("Reglas 8/9"))

def t_fin():
    return card(head("Fin de partida", None, "8") +
        '<div class="lim"><div><b>80</b><span>clásica</span></div><div><b>40</b><span>rápida</span></div></div>'
        '<p class="body">Anotá los puntos de cada mano. Cuando alguien <b>supera el límite</b>, termina la partida: gana quien tiene <b>menos puntos</b>.</p>'
        '<div class="box"><b>Prenda.</b> Pacten antes una prenda para el que se pase. Si no la cumple, no juega la próxima.</div>'
        '<p class="sm">Opcional: el Rey de oros vale 0.</p>'
        + foot("Reglas 9/9"))

# ---------- hoja 2: especiales grandes + ayudas ----------
def t_especial(e):
    c = e["col"]
    return card(
        f'<div class="sp" style="--c:{c}">'
        f'<div class="sptop"><span class="spcard">{e["carta"]}</span><span class="spverb">{e["verbo"]}</span></div>'
        f'<div class="spic">{icon(e["k"], c, 21)}</div>'
        f'<div class="spname">{e["nombre"]}</div>'
        f'<p class="sppw">{e["poder"]}</p>'
        f'<p class="sptip">{e["tip"]}</p>'
        '</div>' + foot("Carta especial"), "spc", c)

def t_poker():
    rows = "".join(
        f'<tr><td>{icon(e["k"], e["col"], 4.2)}</td><td>{e["nombre"]}</td><td class="v">{p}</td></tr>'
        for e, p in zip(ESPECIALES, ["7", "9", "J", "Q", "K"]))
    return card(head("Con mazo de póker", "sin baraja española", "♠") +
        '<table class="vals">'
        '<tr><td class="c">Comodín</td><td class="v">0</td></tr>'
        '<tr><td class="c">As</td><td class="v">1</td></tr>'
        '<tr><td class="c">2 a 10</td><td class="v t">su número</td></tr>'
        '<tr><td class="c">J · Q · K</td><td class="v">11 · 12 · 13</td></tr></table>'
        f'<table class="esp mini2">{rows}</table>'
        '<p class="sm">Opcional: las K rojas valen 0.</p>'
        + foot("Variante"))

def t_ayuda():
    sp = " ".join(f'<span class="chip" style="--c:{e["col"]}"><b>{e["carta"][0] if len(e["carta"])>1 else e["carta"]}</b>{e["verbo"].lower()}</span>' for e in ESPECIALES)
    return card(
        f'<div class="ay"><div class="aytop">{logo(6)}<span>Ayuda rápida</span></div>'
        '<div class="aysec"><h4>Tu turno</h4>'
        '<p><b>Mazo</b> → cambiala o tirala.<br><b>Pozo</b> → cambiala sí o sí.<br><b>¡Dash!</b> → si sumás 6 o menos.</p></div>'
        f'<div class="aysec"><h4>Especiales</h4><div class="chips">{sp}</div><p class="xs">S = Sota · C = Caballo · R = Rey. Solo del mazo, en tu turno.</p></div>'
        '<div class="aysec"><h4>Espejito</h4><p>Mismo número que el pozo → tirala. Error = <b>+2 a ciegas</b>.</p></div>'
        '<div class="aysec"><h4>¡Dash!</h4><p>0 <b>−10</b> · 1–5 <b>suma −10</b> · 6 <b>0</b> · 7–10 <b>+10</b> · 11+ <b>+20</b></p></div>'
        '<div class="aysec last"><h4>Valores</h4><p>Comodín 0 · número = su valor · Sota 10 · Caballo 11 · Rey 12</p></div>'
        '</div>' + foot("Una por jugador"), "ayc", INK)

# ---------- dorso ----------
def dorso():
    pattern = "".join(
        f'<rect x="{x}" y="{y}" width="5" height="7" rx="1" fill="none" stroke="#2d3550" stroke-width=".7"/>'
        for x in range(0, 70, 7) for y in range(0, 100, 9))
    return ('<div class="card back"><div class="bin">'
            f'<svg class="bpat" viewBox="0 0 63 88" preserveAspectRatio="xMidYMid slice">{pattern}</svg>'
            f'<div class="bc">{logo(15, light=True)}<div class="bt">Dash<span>—</span></div></div></div></div>')

# ---------- página ----------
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
    cols, rows = 6, 16
    hc = "".join('<th><div class="pl">Jugador</div></th>' for _ in range(cols))
    cell = '<td><i class="ck" title="cantó"></i></td>'
    body = "".join(f'<tr><td class="r">{r}</td>' + cell * cols + '</tr>' for r in range(1, rows + 1))
    return ('<section class="page planilla"><div class="pframe">'
            f'<div class="phead">{logo(12)}<div><div class="ptitle">Dash<span>—</span></div><div class="psub">Planilla de partida</div></div>'
            '<div class="pmeta"><span>Límite: ☐ 80 ☐ 40</span><span>Prenda: ________________</span><span>Fecha: __________</span></div></div>'
            f'<table class="score"><tr><th class="r">Mano</th>{hc}</tr>{body}'
            '<tr class="tot"><td class="r">Total</td>' + '<td></td>' * cols + '</tr></table>'
            '<p class="ptip">Anotá el acumulado de cada jugador al final de cada mano. Marcá el cuadradito si ese jugador cantó ¡Dash!</p>'
            '<div class="prem"><b>Cantó ¡Dash!</b> 0 = −10 · 1 a 5 = su suma −10 · 6 = 0 · 7–10 = +10 · 11 o más = +20 &nbsp;·&nbsp; '
            '<b>Los demás</b> suman sus cartas &nbsp;·&nbsp; <b>Comodín</b> 0 · <b>Sota</b> 10 · <b>Caballo</b> 11 · <b>Rey</b> 12</div>'
            '</div></section>')


# ---------- MAZO PROPIO ----------
# 4 palos de diseño propio (inspirados en los de la baraja española, dibujados simples).
PALOS = [("oros", "Oros"), ("copas", "Copas"), ("espadas", "Espadas"), ("bastos", "Bastos")]
FIG = {10: "Sota", 11: "Caballo", 12: "Rey"}
ESP_POR_NUM = {7: "dj", 9: "pescador", 10: "cientifico", 11: "detective", 12: "ladron"}

def palo(k, size, col=INK, hole=PAPER):
    sw = 'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    b = {
        "oros": f'<circle cx="24" cy="24" r="17" fill="{col}"/><circle cx="24" cy="24" r="10" fill="none" stroke="{hole}" stroke-width="2.4"/><circle cx="24" cy="24" r="3" fill="{hole}"/>',
        "copas": f'<path d="M11 9h26c0 11-5 18-13 18S11 20 11 9z" fill="{col}"/><path d="M24 27v9" stroke="{col}" {sw} stroke-width="4"/><path d="M15 40h18" stroke="{col}" {sw} stroke-width="4"/>',
        "espadas": f'<path d="M24 4l4 6v22h-8V10z" fill="{col}"/><path d="M13 33h22" stroke="{col}" {sw} stroke-width="4"/><path d="M24 34v8" stroke="{col}" {sw} stroke-width="4.5"/><circle cx="24" cy="44" r="2.6" fill="{col}"/>',
        "bastos": f'<path d="M19 43l4-37c3 0 8 2 8 7l-5 30z" fill="{col}"/><circle cx="29" cy="15" r="2" fill="{hole}"/><circle cx="25.5" cy="26" r="1.8" fill="{hole}"/><path d="M17 44h12" stroke="{col}" {sw} stroke-width="3.6"/>',
    }[k]
    return svg(b, size, cls="palo")

def idx(num, pk, col, light=False):
    c = "#fff" if light else col
    hole = col if light else "#fffaf0"
    u = ' class="u"' if num in (6, 9) else ""
    return (f'<div class="ix" style="color:{c}"><b{u}>{num}</b>{palo(pk, 3.6, c, hole)}</div>')

def corners(num, pk, col, light=False, light_bottom=None):
    lb = light if light_bottom is None else light_bottom
    return (f'<div class="cn tl">{idx(num, pk, col, light)}</div>'
            f'<div class="cn br">{idx(num, pk, col, lb)}</div>')

def d_numero(n, pk, pnom):
    return (f'<div class="dk num_c">{corners(n, pk, INK)}'
            f'<div class="dkc"><div class="bign">{n}</div>{palo(pk, 13, INK, "#fffaf0")}'
            f'<div class="dkp">{n} de {pnom.lower()}</div></div>'
            f'<div class="dkv">vale {n}</div></div>')

def d_especial(n, pk, pnom):
    e = ESP[ESP_POR_NUM[n]]
    fig = FIG.get(n)
    tit = f"{fig} de {pnom.lower()}" if fig else f"{n} de {pnom.lower()}"
    return (f'<div class="dk esp_c" style="--c:{e["col"]}">'
            f'<div class="eband"></div>{corners(n, pk, e["col"], True, False)}'
            f'<div class="ehead"><div class="efig">{fig or ""}</div></div>'
            f'<div class="eic">{icon(e["k"], e["col"], 16.5)}</div>'
            f'<div class="enom">{e["nombre"]}</div>'
            f'<div class="everb">{e["verbo"]}</div>'
            f'<p class="epw">{e["poder"]}</p>'
            f'<div class="emeta"><span>{tit}</span><span>vale <b>{n}</b></span></div></div>')

def d_comodin():
    return ('<div class="dk com_c">'
            '<div class="cn tl"><div class="ix" style="color:#fff"><b>0</b></div></div>'
            '<div class="cn br"><div class="ix" style="color:#fff"><b>0</b></div></div>'
            f'<div class="dkc">{logo(15, light=True)}<div class="comn">Comodín</div><div class="comv">vale 0</div>'
            '<p class="comt">La mejor carta del mazo. Guardala.</p></div></div>')

def mazo():
    cartas = []
    for pk, pnom in PALOS:
        for n in range(1, 13):
            if n in ESP_POR_NUM:
                cartas.append(d_especial(n, pk, pnom))
            else:
                cartas.append(d_numero(n, pk, pnom))
    cartas += [d_comodin(), d_comodin()]
    return [f'<div class="card deck">{c}</div>' for c in cartas]

CSS = f"""
{FONTS}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #ccc; }}
body {{ font-family: {TEXT}; color: {INK}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
b {{ font-weight: 600; }}
.page {{ width: {PW}mm; height: {PH}mm; position: relative; background: #fff; margin: 0 auto 8mm; page-break-after: always; overflow: hidden; }}
@media print {{ html, body {{ background: #fff; }} .page {{ margin: 0; }} }}
.pt {{ position: absolute; top: 5mm; left: 0; right: 0; text-align: center; font: 600 7pt {TEXT}; letter-spacing: .12em; color: #999; }}
.sheet {{ position: absolute; left: {ML}mm; top: {MT}mm; width: {CW*COLS}mm; height: {CH*ROWS}mm; display: grid; grid-template-columns: repeat({COLS}, {CW}mm); grid-template-rows: repeat({ROWS}, {CH}mm); }}
.cm {{ position: absolute; background: #000; }}
.cm.v {{ width: .2mm; height: 5mm; margin-left: -.1mm; }}
.cm.h {{ height: .2mm; width: 5mm; margin-top: -.1mm; }}
svg {{ display: block; }}

.card {{ width: {CW}mm; height: {CH}mm; position: relative; background: {PAPER}; outline: .1mm dashed #ccc; outline-offset: -.05mm; overflow: hidden; }}
.card:before {{ content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: 2.2mm; background: var(--band); }}
.in {{ position: absolute; inset: 3.2mm 3.4mm 3mm 5.4mm; display: flex; flex-direction: column; }}
.hd {{ margin-bottom: 2.2mm; }}
.kick {{ font: 600 5.6pt {TEXT}; letter-spacing: .14em; text-transform: uppercase; color: {MUTED}; margin-bottom: .4mm; }}
.ttl {{ font: 900 15pt/1 {DISPLAY}; letter-spacing: -.01em; display: flex; align-items: center; gap: 1.6mm; }}
.num {{ font: 800 7pt {TEXT}; background: {INK}; color: {PAPER}; border-radius: 50%; width: 4.6mm; height: 4.6mm; display: inline-flex; align-items: center; justify-content: center; flex: none; }}
.ft {{ margin-top: auto; display: flex; justify-content: space-between; font: 600 5.2pt {TEXT}; letter-spacing: .12em; text-transform: uppercase; color: {MUTED}; border-top: .2mm solid #d8ccb4; padding-top: 1mm; }}
.ft .dash {{ font: 900 6pt {DISPLAY}; letter-spacing: .06em; color: {INK}; }}
.body {{ font-size: 8.1pt; line-height: 1.32; margin-bottom: 2mm; }}
.sm {{ font-size: 6.9pt; line-height: 1.3; color: #4b4a52; margin-top: 1.6mm; }}
.xs {{ font-size: 5.6pt; color: {MUTED}; margin-top: .6mm; }}
.box {{ font-size: 7.5pt; line-height: 1.3; background: #fff; border-left: .8mm solid {INK}; padding: 1.4mm 1.8mm; border-radius: 0 1mm 1mm 0; margin-top: 1mm; }}
.box.warn {{ border-color: {ACC}; }}
.dots {{ list-style: none; font-size: 7.7pt; line-height: 1.3; }}
.dots li {{ padding-left: 2.6mm; position: relative; margin-bottom: 1mm; }}
.dots li:before {{ content: ''; position: absolute; left: 0; top: 1.3mm; width: 1.2mm; height: 1.2mm; background: {ACC}; border-radius: 50%; }}
.dots.tight {{ font-size: 7pt; margin-top: 1.6mm; }}
.dots.tight li {{ margin-bottom: .6mm; }}

.mini {{ display: inline-flex; flex-direction: column; align-items: center; }}
.mini i {{ font: italic 5.4pt {TEXT}; color: {MUTED}; margin-top: .4mm; }}

/* portada */
.cv .in {{ inset: 4mm 4mm 3mm 6mm; }}
.cover {{ display: flex; flex-direction: column; height: 100%; }}
.clogo {{ margin-bottom: 2mm; }}
.ctitle {{ font: 900 34pt/0.9 {DISPLAY}; letter-spacing: -.03em; }}
.ctitle span, .bt span, .ptitle span {{ color: {ACC}; }}
.csub {{ font: 600 8pt/1.25 {DISPLAY}; color: #4b4a52; margin: 2mm 0 3mm; font-style: italic; }}
.kv {{ border-collapse: collapse; width: 100%; font-size: 7.6pt; }}
.kv th {{ text-align: left; font: 600 5.6pt {TEXT}; letter-spacing: .1em; text-transform: uppercase; color: {MUTED}; padding: .8mm 0; width: 18mm; border-top: .2mm solid #d8ccb4; }}
.kv td {{ padding: .8mm 0; border-top: .2mm solid #d8ccb4; font-weight: 600; }}
.obj {{ font-size: 7.6pt; line-height: 1.3; margin-top: 2.4mm; }}

/* preparación */
.prep {{ display: flex; gap: 2.6mm; align-items: flex-start; margin-bottom: 1.6mm; }}
.g22 {{ display: flex; flex-direction: column; gap: 1mm; align-items: center; flex: none; }}
.g22 .row {{ display: flex; gap: 1mm; }}
.g22 .you {{ font: 600 5.4pt {TEXT}; letter-spacing: .12em; text-transform: uppercase; color: {ACC}; border-top: .3mm solid {ACC}; width: 100%; text-align: center; padding-top: .4mm; }}
.prep .dots {{ font-size: 7.2pt; }}

/* turno */
.opts {{ list-style: none; counter-reset: o; font-size: 7.9pt; line-height: 1.3; }}
.opts li {{ counter-increment: o; position: relative; padding-left: 6mm; margin-bottom: 2mm; }}
.opts li:before {{ content: counter(o); position: absolute; left: 0; top: -.2mm; width: 4.2mm; height: 4.2mm; border: .35mm solid {INK}; border-radius: 50%; font: 900 7pt/4.2mm {DISPLAY}; text-align: center; }}
.opts li:last-child:before {{ background: {ACC}; border-color: {ACC}; color: #fff; }}

/* cortar */
.cut {{ display: flex; align-items: center; justify-content: center; gap: 3mm; margin: 0 0 2mm; }}
.eqs {{ font: 900 16pt {DISPLAY}; color: {ACC}; }}

/* valores */
.vals {{ width: 100%; border-collapse: collapse; font-size: 7.6pt; }}
.vals .v.t {{ font: 600 6.6pt {TEXT}; }}
.vals td {{ padding: .75mm .4mm; border-bottom: .2mm solid #ddd2bd; vertical-align: middle; }}
.vals .c {{ font-weight: 600; }}
.vals .i {{ width: 5mm; }}
.vals .pw {{ font-size: 6.2pt; font-weight: 600; }}
.vals .v {{ text-align: right; font: 900 9pt {DISPLAY}; }}

/* especiales resumen */
.esp {{ width: 100%; border-collapse: collapse; font-size: 7.3pt; line-height: 1.15; }}
.esp td {{ padding: .55mm .5mm; vertical-align: middle; }}
.esp td:first-child {{ width: 7.5mm; }}
.esp i {{ color: {MUTED}; font-size: 6pt; }}
.esp.mini2 {{ margin-top: 1.6mm; font-size: 6.6pt; }}
.esp.mini2 td {{ padding: .3mm .4mm; border-bottom: .2mm solid #ddd2bd; }}
.esp.mini2 td:first-child {{ width: 5.5mm; }}
.esp.mini2 .v {{ text-align: right; font: 900 8.5pt {DISPLAY}; }}

/* dash */
.res {{ width: 100%; border-collapse: collapse; font-size: 7.7pt; background: #fff; border-radius: 1mm; overflow: hidden; }}
.res th {{ font: 600 5.6pt {TEXT}; letter-spacing: .1em; text-transform: uppercase; color: {MUTED}; text-align: left; padding: 1mm 1.6mm .6mm; }}
.res td {{ padding: .9mm 1.6mm; border-top: .2mm solid #eee4d2; }}
.res td:first-child {{ font-weight: 600; width: 16mm; }}
.res tr.good td:last-child b {{ color: #2f8a7e; }}
.res tr.bad td:last-child b {{ color: {ACC}; }}

/* castigos */
.pen {{ width: 100%; border-collapse: collapse; font-size: 7.5pt; line-height: 1.25; }}
.pen td {{ padding: 1.1mm .4mm; border-bottom: .2mm solid #ddd2bd; vertical-align: middle; }}
.pen .v {{ font: 900 11pt {DISPLAY}; color: {ACC}; text-align: right; width: 8mm; }}
.pencards {{ display: flex; gap: 1mm; align-items: center; margin-top: 2.2mm; }}
.pencards span {{ font: italic 6pt/1.2 {TEXT}; color: {MUTED}; margin-left: 1.2mm; }}

/* fin */
.lim {{ display: flex; gap: 2mm; margin-bottom: 2mm; }}
.lim div {{ flex: 1; background: {INK}; color: {PAPER}; border-radius: 1.4mm; padding: 1.4mm 0 1.2mm; text-align: center; }}
.lim div + div {{ background: {ACC}; }}
.lim b {{ display: block; font: 900 17pt/1 {DISPLAY}; }}
.lim span {{ font: 600 5.4pt {TEXT}; letter-spacing: .14em; text-transform: uppercase; }}

/* tarjeta especial grande */
.spc {{ background: {PAPER}; }}
.spc:before {{ width: 100%; height: 25mm; bottom: auto; background: var(--band); }}
.sp {{ display: flex; flex-direction: column; align-items: center; text-align: center; height: 100%; position: relative; }}
.spc .in {{ inset: 3mm 3.6mm 3mm 3.6mm; }}
.sptop {{ width: 100%; display: flex; justify-content: space-between; align-items: baseline; color: #fff; }}
.spcard {{ font: 900 16pt/1 {DISPLAY}; }}
.spverb {{ font: 600 6pt {TEXT}; letter-spacing: .16em; text-transform: uppercase; }}
.spic {{ margin-top: 2.6mm; border-radius: 50%; box-shadow: 0 0 0 1.4mm {PAPER}; }}
.spname {{ font: 900 18pt/1 {DISPLAY}; color: var(--c); margin: 4mm 0 2.6mm; }}
.sppw {{ font-size: 8.8pt; line-height: 1.34; }}
.sptip {{ font: italic 7.2pt/1.32 {TEXT}; color: {MUTED}; margin-top: 3mm; padding-top: 2.2mm; border-top: .2mm solid #d8ccb4; }}
.spc .ft {{ width: 100%; }}

/* ayuda rápida */
.ayc {{ background: #fff; }}
.ayc .in {{ inset: 3mm 3.2mm 3mm 5.2mm; }}
.ay {{ display: flex; flex-direction: column; }}
.aytop {{ display: flex; align-items: center; gap: 1.6mm; font: 900 10pt {DISPLAY}; margin-bottom: 1.4mm; }}
.aysec {{ border-top: .2mm solid #e3d9c5; padding: 1mm 0 1.1mm; }}
.aysec h4 {{ font: 600 5.4pt {TEXT}; letter-spacing: .14em; text-transform: uppercase; color: {ACC}; margin-bottom: .5mm; }}
.aysec p {{ font-size: 7pt; line-height: 1.3; }}
.chips {{ display: flex; flex-wrap: wrap; gap: .8mm; }}
.chip {{ font-size: 6pt; border: .3mm solid var(--c); color: var(--c); border-radius: 3mm; padding: .2mm 1.4mm .2mm .4mm; display: inline-flex; align-items: center; gap: .8mm; font-weight: 600; }}
.chip b {{ background: var(--c); color: #fff; border-radius: 50%; width: 3.4mm; height: 3.4mm; display: inline-flex; align-items: center; justify-content: center; font: 900 5.6pt {DISPLAY}; }}

/* dorso */
.back {{ background: {INK}; outline: .1mm dashed #888; }}
.back:before {{ display: none; }}
.bin {{ position: absolute; inset: 3mm; border: .4mm solid {ACC}; border-radius: 2mm; overflow: hidden; display: flex; align-items: center; justify-content: center; }}
.bpat {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.bc {{ position: relative; background: {INK}; padding: 4mm 6mm 3mm; border-radius: 2mm; display: flex; flex-direction: column; align-items: center; gap: 2mm; }}
.bt {{ font: 900 20pt/1 {DISPLAY}; color: {PAPER}; letter-spacing: -.02em; }}

/* planilla */
.planilla {{ padding: 12mm; }}
.pframe {{ height: 100%; border-left: 3mm solid {ACC}; background: {PAPER}; padding: 8mm 8mm 7mm; display: flex; flex-direction: column; }}
.phead {{ display: flex; align-items: center; gap: 4mm; margin-bottom: 5mm; }}
.ptitle {{ font: 900 28pt/1 {DISPLAY}; letter-spacing: -.02em; }}
.psub {{ font: 600 7.5pt {TEXT}; letter-spacing: .16em; text-transform: uppercase; color: {MUTED}; }}
.pmeta {{ margin-left: auto; display: flex; flex-direction: column; gap: 1.6mm; font: 600 9pt {TEXT}; }}
.score {{ width: 100%; border-collapse: collapse; table-layout: fixed; background: #fff; }}
.score th, .score td {{ border: .3mm solid #b9ad97; height: 11mm; position: relative; }}
.score th {{ height: 12mm; text-align: left; padding: 1mm 1.6mm; vertical-align: top; background: {INK}; color: {PAPER}; border-color: {INK}; }}
.score .pl {{ font: 600 6.5pt {TEXT}; letter-spacing: .12em; text-transform: uppercase; opacity: .7; }}
.score .r {{ width: 15mm; text-align: center; font: 900 11pt {DISPLAY}; vertical-align: middle; background: {PAPER2}; }}
.score th.r {{ font: 600 6.5pt {TEXT}; letter-spacing: .12em; text-transform: uppercase; background: {INK}; }}
.score .ck {{ position: absolute; right: 1mm; top: 1mm; width: 2.6mm; height: 2.6mm; border: .3mm solid {ACC}; border-radius: .5mm; }}
.score tr.tot td {{ height: 13mm; border-top: .9mm solid {INK}; }}
.score tr.tot .r {{ font-size: 9pt; }}
.ptip {{ font-size: 8.5pt; font-style: italic; color: #4b4a52; margin: 3mm 0 2.5mm; }}
.prem {{ font-size: 8.5pt; line-height: 1.4; background: #fff; border-left: 1mm solid {INK}; padding: 2mm 3mm; margin-top: auto; }}

/* mazo */
.deck {{ background: #fffaf0; }}
.deck:before {{ display: none; }}
.dk {{ position: absolute; inset: 0; }}
.cn {{ position: absolute; }}
.cn.tl {{ left: 3mm; top: 3mm; }}
.cn.br {{ right: 3mm; bottom: 3mm; transform: rotate(180deg); }}
.ix {{ display: flex; flex-direction: column; align-items: center; gap: .6mm; }}
.ix b {{ font: 900 13pt/1 {DISPLAY}; }}
.ix b.u {{ text-decoration: underline; text-underline-offset: .5mm; text-decoration-thickness: .4mm; }}
.dkc {{ position: absolute; inset: 14mm 6mm; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2mm; }}
.bign {{ font: 900 54pt/.85 {DISPLAY}; letter-spacing: -.03em; color: {INK}; }}
.dkp {{ font: 600 5.6pt {TEXT}; letter-spacing: .14em; text-transform: uppercase; color: {MUTED}; }}
.dkv {{ position: absolute; left: 0; right: 0; bottom: 4mm; text-align: center; font: 600 5.6pt {TEXT}; letter-spacing: .14em; text-transform: uppercase; color: {MUTED}; }}
.num_c {{ border: .5mm solid {INK}; border-radius: 3mm; inset: 1.6mm; }}
.num_c .cn.tl {{ left: 1.6mm; top: 1.6mm; }} .num_c .cn.br {{ right: 1.6mm; bottom: 1.6mm; }}
.esp_c {{ inset: 1.6mm; border: .5mm solid var(--c); border-radius: 3mm; overflow: hidden; text-align: center; }}
.esp_c .cn.tl {{ left: 1.6mm; top: 1.6mm; }} .esp_c .cn.br {{ right: 1.6mm; bottom: 1.6mm; }}
.eband {{ position: absolute; left: 0; right: 0; top: 0; height: 22mm; background: var(--c); }}
.ehead {{ position: relative; height: 14.5mm; padding-top: 3.4mm; }}
.efig {{ font: 900 13pt/1 {DISPLAY}; color: #fff; }}
.eic {{ position: relative; display: flex; justify-content: center; }}
.eic .ic {{ border-radius: 50%; box-shadow: 0 0 0 1.2mm #fffaf0; }}
.enom {{ font: 900 17pt/1 {DISPLAY}; color: var(--c); margin-top: 3.4mm; }}
.everb {{ font: 600 5.6pt {TEXT}; letter-spacing: .16em; text-transform: uppercase; color: {MUTED}; margin: 1.2mm 0 2.4mm; }}
.epw {{ font-size: 8.2pt; line-height: 1.32; padding: 0 4mm; }}
.emeta {{ position: absolute; left: 8mm; right: 9mm; bottom: 2.6mm; display: flex; justify-content: space-between; font: 600 5.2pt {TEXT}; letter-spacing: .1em; text-transform: uppercase; color: {MUTED}; border-top: .2mm solid #ddd2bd; padding-top: .8mm; }}
.emeta b {{ font: 900 7pt {DISPLAY}; color: {INK}; }}
.com_c {{ inset: 1.6mm; background: {INK}; border-radius: 3mm; }}
.com_c .cn.tl {{ left: 2mm; top: 2mm; }} .com_c .cn.br {{ right: 2mm; bottom: 2mm; }}
.com_c .ix b {{ color: {ACC}; font-size: 16pt; }}
.comn {{ font: 900 20pt/1 {DISPLAY}; color: {PAPER}; margin-top: 2mm; }}
.comv {{ font: 600 6.4pt {TEXT}; letter-spacing: .16em; text-transform: uppercase; color: {ACC}; }}
.comt {{ font: italic 7pt {TEXT}; color: #b9bccb; text-align: center; margin-top: 2mm; }}
"""

reglas = [t_portada(), t_preparacion(), t_turno(), t_cortar(), t_valores(), t_especiales(), t_dash(), t_castigos(), t_fin()]
hoja2 = [t_especial(e) for e in ESPECIALES] + [t_poker()] + [t_ayuda() for _ in range(3)]


# ---------- imprenta: sangrado 3 mm, carta a carta + pliegos A3 (juegos/_estilo/estilo.py) ----------
def _imprenta(nombre, frentes, titulo):
    import os
    aqui = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(aqui, "..", "..", "_estilo"))
    import estilo as E
    cabeza = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title><style>{CSS}</style></head>'
    print(E.imprenta_desde_html(cabeza, frentes, dorso(), os.path.join(aqui, "..", "imprenta"), nombre, titulo=titulo))

if MODO == "imprenta":
    _imprenta("dash-ayudas-imprenta", reglas + hoja2, "Dash · reglas y ayudas · Piltrafa Nº 02")
    _imprenta("dash-mazo-imprenta", mazo() + [t_ayuda() for _ in range(4)], "Dash · mazo de 50 + 4 ayudas · Piltrafa Nº 02")
    sys.exit()

if MODO == "mazo":
    cartas = mazo() + [t_ayuda() for _ in range(4)]
    hojas = [cartas[i:i + 9] for i in range(0, len(cartas), 9)]
    body = "".join(page(h, f"DASH · MAZO · HOJA {k + 1} DE {len(hojas)} · cortá por las marcas") for k, h in enumerate(hojas))
    body += page([dorso() for _ in range(9)], f"DASH · DORSOS · imprimir esta hoja {len(hojas)} veces, al dorso de cada hoja del mazo (doble faz, giro por borde largo)")
    htmlout = ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Dash · Mazo</title>'
               f'<style>{CSS}</style></head><body>' + body + '</body></html>')
    open(OUT, "w").write(htmlout)
    print("ok", OUT)
    sys.exit()

htmlout = (
    '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Dash · Imprimibles</title>'
    f'<style>{CSS}</style></head><body>'
    + page(reglas, "DASH · HOJA 1 · REGLAS · cortá por las marcas")
    + page(hoja2, "DASH · HOJA 2 · ESPECIALES Y AYUDAS · cortá por las marcas")
    + page([dorso() for _ in range(9)], "DASH · DORSOS · imprimir al dorso de las hojas 1 y 2 (doble faz, giro por borde largo)")
    + planilla()
    + '</body></html>')
open(OUT, "w").write(htmlout)
print("ok", OUT)
