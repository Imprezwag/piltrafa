# -*- coding: utf-8 -*-
# Mazo de reglas: juegos con baraja española · Piltrafa
# Tarjetas póker 63 × 88 para guardar en la caja junto a un mazo español.
# Uso: python3 generar.py → mazo-reglas-espanola.html/.pdf (pliegos + dorsos) y mazo-reglas-espanola-sueltas.html/.pdf (Canva).
# Fuente de las reglas: juegos/<juego>/reglas.md. Si cambian las reglas, cambiar el texto acá y regenerar.
# Estilo común: ../../_estilo/estilo.py (ver ../../_estilo/GUIA.md). Requiere `pip install segno` para el QR.
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "_estilo"))
import estilo as E

SALIDA = "mazo-reglas-espanola"
# Un solo acento para todo el mazo (así los dorsos son iguales y se mezcla bien en la caja).
# Azul tinta: no lo usa otro juego (vino 01, noche/coral 02, verde paño 03).
ACENTO = "#2B4C7E"
KW = dict(acento=ACENTO, acento2="#B23A2E", fuente_titulo="'Fraunces', serif",
          fuente_texto="'Inter', sans-serif", fuentes=["inter"], formato="poker")

MAZO = E.tema("mazo", "Baraja española", 0, **KW)          # portada, índice y ayudas comunes
# Cada juego tiene su color en el frente (cinta, títulos) para separarlos de un vistazo; el dorso es uno solo.
JUEGOS = {  # clave: (nombre, Nº de colección del índice, acento)
    "truco": ("Truco", 6, "#2B4C7E"), "escoba": ("Escoba del 15", 7, "#5C6B1A"), "chinchon": ("Chinchón", 8, "#5E3A78"),
    "desconfio": ("Desconfío", 9, "#3E4A55"), "jodete": ("Jodete", 10, "#A0481A"), "chin": ("Chin", 11, "#1F6A78"),
    "bazas": ("Bazas", 12, "#7A3E5C"),
}
T = {k: E.tema(k, n, num, **dict(KW, acento=ac, fuentes=["inter"] + (["boceto"] if k == "truco" else []))) for k, (n, num, ac) in JUEGOS.items()}


# ------------------------------------------------------------------ ayudas
def tabla(filas, cab=None, clase=""):
    h = f'<tr>{"".join(f"<th>{c}</th>" for c in cab)}</tr>' if cab else ""
    out = ""
    for f in filas:
        hl = ' class="hl"' if f[0].startswith("!") else ""
        celdas = [f[0].lstrip("!")] + list(f[1:])
        out += f"<tr{hl}>" + "".join(
            f'<td class="v">{c}</td>' if i == len(celdas) - 1 and len(celdas) > 1 else f"<td>{c}</td>"
            for i, c in enumerate(celdas)) + "</tr>"
    return f'<table class="tabla {clase}">{h}{out}</table>'

def pasos(*items):
    return '<ol class="pasos">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

def lista(*items):
    return '<ul class="lista">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def caja(txt): return f'<div class="caja">{txt}</div>'
def nota(txt): return f'<p class="nota">{txt}</p>'
def ver(txt): return f'<p class="ver">{txt}</p>'

def portada(k, sub, ficha, objetivo, extra=""):
    t = T[k]
    return (f'<div class="t-t portada">{t["nombre"]}</div><div class="t-sub">{sub}</div>'
            + E.ficha(ficha) + caja(objetivo) + extra + E.indice(t, size=12, texto="Reglas completas y más juegos"))


# ------------------------------------------------------------------ contenido
JERARQUIA = [
    ("1", "1 de espada", "el macho"), ("2", "1 de basto", "la hembra"), ("3", "7 de espada", ""),
    ("4", "7 de oro", ""), ("5", "los 3", ""), ("6", "los 2", ""), ("7", "1 de copa y de oro", "anchos falsos"),
    ("8", "los 12", ""), ("9", "los 11", ""), ("10", "los 10", ""), ("11", "7 de copa y de basto", "sietes falsos"),
    ("12", "los 6", ""), ("13", "los 5", ""), ("14", "los 4", "la más baja"),
]

def c_jerarquia():
    filas = "".join(f'<tr{" class=hl" if int(i) <= 4 else ""}><td class="jn">{i}</td><td>{c}</td><td class="ja">{a}</td></tr>'
                    for i, c, a in JERARQUIA)
    return (E.titulo("Jerarquía del truco", "de mayor a menor · Truco y Bazas")
            + f'<table class="tabla jer">{filas}</table>'
            + nota("Mismo escalón = empate (parda en el Truco)."))


# ---- Señas del truco: caritas simples, el gesto en rojo
ROJO = "#D3261E"
MARCADOR = "#EE4026"   # rojo marcador del estilo boceto
def cara(gesto, size=17, boceto=False):
    """Carita de línea (tinta suave); solo el gesto de la seña va en rojo. Vista de frente, como ves a tu compañero.
    boceto=True: trazo de lápiz tembleque + marcador rojo con flechas, en un recuadro apaisado."""
    T_, R_ = ("#262626", MARCADOR) if boceto else ("#3A322C", ROJO)
    g = f'stroke="{T_}" stroke-width="1.1" fill="none" stroke-linecap="round"'
    r = f'stroke="{R_}" stroke-width="1.9" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if boceto:
        g = f'stroke="{T_}" stroke-width=".85" fill="none" stroke-linecap="round" filter="url(#lapiz)"'
        r = f'stroke="{R_}" stroke-width="1.9" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#marcador)"'
    ojoI = f'<circle cx="14.5" cy="19" r="1.4" fill="{T_}"/>'; ojoD = f'<circle cx="25.5" cy="19" r="1.4" fill="{T_}"/>'
    cejas = f'<path d="M11.5 14.6 Q14.5 13.4 17 14.4 M23 14.4 Q25.5 13.4 28.5 14.6" {g}/>'
    boca = f'<path d="M15.5 28.5 Q20 29.6 24.5 28.5" {g}/>'
    cab, rot = f'<circle cx="20" cy="21" r="15" {g}/>', ""
    fx = ' filter="url(#marcador)"' if boceto else ""
    extra = ""
    if gesto == "cejas":
        cejas = f'<path d="M11 12 Q14.5 9 17.5 11.4 M22.5 11.4 Q25.5 9 29 12" {r}/>'
        extra = f'<path d="M14.3 7.6 V4.2 M12.8 5.6 L14.3 4.1 L15.8 5.6 M25.7 7.6 V4.2 M24.2 5.6 L25.7 4.1 L27.2 5.6" {r} stroke-width="1.3"/>'
    elif gesto == "guino":
        ojoI = f'<path d="M12 19.3 Q14.5 21.3 17 19.3" {r}/>'
    elif gesto in ("boca-izq", "boca-der"):
        # labios pintados, torcidos hacia un costado (boca-der = a SU derecha = tu izquierda)
        ang, dx = (22, -1.6) if gesto == "boca-der" else (-22, 1.6)
        boca = (f'<g transform="translate({dx} -.4) rotate({ang} 20 29)">'
                f'<path d="{LABIOS_CERRADOS}" fill="{R_}"{fx}/>'
                f'<path d="M16.2 28.7 Q20 29.3 23.8 28.7" stroke="{T_}" stroke-width=".5" fill="none" stroke-linecap="round"/>'
                f'<path d="M18.4 30.3 Q19.4 30.7 20.4 30.6" {BRILLO}/></g>')
    elif gesto == "muerde":
        boca = (f'<path d="M15.6 28.4 C16.8 26.6 18.6 26.4 20 27.4 C21.4 26.4 23.2 26.6 24.4 28.4 C22 28.9 18 28.9 15.6 28.4 Z" fill="{R_}"{fx}/>'
                f'<path d="M16.2 29.6 C18 29.2 22 29.2 23.8 29.6 C23 31.6 21.5 32.2 20 32.2 C18.5 32.2 17 31.6 16.2 29.6 Z" fill="{R_}"{fx}/>'
                f'<path d="M17.4 28.6 H22.6 V30.2 Q20 30.8 17.4 30.2 Z" fill="#fff" stroke="{T_}" stroke-width=".35"/>'
                f'<path d="M19.1 28.7 V30.5 M20.9 28.7 V30.5" stroke="{T_}" stroke-width=".3"/>'
                f'<path d="M18.6 31.4 Q19.4 31.8 20.4 31.7" {BRILLO}/>')
    elif gesto == "beso":
        labios = ('M16.4 28.5 C17.3 26.3 18.8 25.9 20 27.2 C21.2 25.9 22.7 26.3 23.6 28.5 C22 29 18 29 16.4 28.5 Z '
                  'M16.4 28.8 C18 29.3 22 29.3 23.6 28.8 C23 31.3 21.5 32 20 32 C18.5 32 17 31.3 16.4 28.8 Z')
        boca = (f'<path d="{labios}" fill="{R_}"{fx}/>'
                f'<path d="M17 28.65 Q20 29.4 23 28.65" stroke="{T_}" stroke-width=".5" fill="none" stroke-linecap="round"/>'
                f'<path d="M18.6 30.4 Q19.4 30.9 20.4 30.8" {BRILLO}/>')
        extra = (f'<g transform="translate(31.2 24.4) rotate(-18) scale(.55) translate(-20 -29)" opacity=".9">'
                 f'<path d="{labios}" fill="{R_}"{fx}/></g>')
    elif gesto == "abre":
        boca = (f'<path d="M15.6 29.4 C15.6 25.9 18 25.3 20 26.6 C22 25.3 24.4 25.9 24.4 29.4 C24.4 33 22 34 20 34 C18 34 15.6 33 15.6 29.4 Z" fill="{R_}"{fx}/>'
                f'<ellipse cx="20" cy="29.9" rx="2.5" ry="2.4" fill="#3A1414"/>'
                f'<path d="M18.4 32.9 Q19.4 33.3 20.4 33.2" {BRILLO}/>')
    elif gesto == "ciego":
        ojoI = f'<path d="M12 19.3 Q14.5 21.3 17 19.3" {r}/>'; ojoD = f'<path d="M23 19.3 Q25.5 21.3 28 19.3" {r}/>'
    elif gesto == "ladea":
        rot = ' transform="rotate(-16 20 21)"'
        extra = f'<path d="M31.5 6.5 Q36.5 10.5 37 16.5 M34.6 15.6 L37 16.8 L38.4 14.4" {r} stroke-width="1.4"/>'
    elif gesto == "cachetes":
        extra = (f'<path d="M24.8 24.2 Q32 22.6 32.4 27 Q31.8 31 25.2 30.4" {r}/>'
                 f'<path d="M15.2 24.2 Q8 22.6 7.6 27 Q8.2 31 14.8 30.4" {r}/>')
        boca = f'<ellipse cx="20" cy="28.6" rx="1.6" ry="1.2" {g}/>'
    elif gesto == "nariz":
        extra = (f'<path d="M20 21.8 L18.4 25.6 Q20 26.5 21.6 25.6" {r}/>'
                 f'<path d="M18.4 18.2 q.8 -.7 1.6 0 t1.6 0 M18.4 20.2 q.8 -.7 1.6 0 t1.6 0" {r} stroke-width="1"/>')
        ojoI = f'<path d="M12.6 19.6 Q14.5 18.2 16.4 19.6" {g} stroke-width="1.5"/>'
        ojoD = f'<path d="M23.6 19.6 Q25.5 18.2 27.4 19.6" {g} stroke-width="1.5"/>'
    if gesto in ("boca-izq", "boca-der", "muerde", "beso", "abre"):
        boca = f'<g transform="translate(20 29.4) scale(1.22) translate(-20 -29.4)">{boca}</g>'   # labios pintados, más grandes
    if boceto:
        cab = (f'<path d="M20 6.2 C29.5 5.8 35.4 12.5 35 21.5 C34.6 30.5 28.5 36.2 20 36 C11 35.8 5.2 29.6 5.2 21 C5.2 12.4 11 6.4 20.6 6.1" {g}/>'
               f'<path d="M7.6 27 l2.2 -3.2 M8.8 29.4 l2.4 -3.4 M10.4 31.6 l2.6 -3.6 M12.4 33.4 l2.4 -3.3" {g} stroke-width=".45" opacity=".55"/>')
        flechas = "".join(_flecha(*f, r) for f in FLECHAS.get(gesto, []))
        return (f'<svg class="cara bc" viewBox="0 0 60 26">{DEFS_BOCETO}'
                f'<path d="M1 1.2 L59 .8 L59.2 25 L.8 25.2 Z" {g} stroke-width=".5"/><path d="M1.6 .9 L58.6 1.3 L58.8 25.4 L1.2 24.8 Z" {g} stroke-width=".3" opacity=".5"/>'
                f'<g transform="translate(15.6 -1.9) scale(.72)">'
                f'<g{rot} transform="translate(.45 .3)" opacity=".42" filter="url(#lapiz2)">{cab}{cejas}{ojoI}{ojoD}</g>'
                f'<g{rot}>{cab}{cejas}{ojoI}{ojoD}{boca}</g>{extra}{flechas}</g></svg>')
    return (f'<svg class="cara" style="width:{size}mm;height:{size}mm" viewBox="0 0 40 40">'
            f'<g{rot}>{cab}{cejas}{ojoI}{ojoD}{boca}</g>{extra}</svg>')

LABIOS_CERRADOS = ('M16 28.6 C17.1 26.9 18.7 26.7 20 27.6 C21.3 26.7 22.9 26.9 24 28.6 C22 29 18 29 16 28.6 Z '
                   'M16 28.8 C18 29.2 22 29.2 24 28.8 C23.1 30.7 21.5 31.2 20 31.2 C18.5 31.2 16.9 30.7 16 28.8 Z')
BRILLO = 'stroke="#fff" stroke-width=".45" fill="none" stroke-linecap="round" opacity=".8"'

def _flecha(x1, y1, x2, y2, r):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 2.4
    hx1, hy1 = x2 - L * math.cos(a - .55), y2 - L * math.sin(a - .55)
    hx2, hy2 = x2 - L * math.cos(a + .55), y2 - L * math.sin(a + .55)
    return f'<path d="M{x1} {y1} L{x2} {y2} M{hx1:.2f} {hy1:.2f} L{x2} {y2} L{hx2:.2f} {hy2:.2f}" {r} stroke-width="1.4"/>'

# Flechas de marcador que señalan el gesto (coordenadas de la carita, 40 × 40).
FLECHAS = {"guino": [(2, 28, 10.5, 21.5)], "boca-der": [(2, 36, 12, 29.5)], "boca-izq": [(38, 36, 28, 29.5)],
           "muerde": [(4, 38, 14.5, 32.5), (20, 40.5, 20, 34)], "beso": [(2, 34, 14.8, 30)],
           "abre": [(37.5, 37, 25, 31)], "ciego": [(-1, 12, 10.5, 17.6), (41, 12, 29.5, 17.6)],
           "cachetes": [(8.5, 27, 0.5, 27), (31.5, 27, 39.5, 27)], "nariz": [(4, 36, 16.5, 26), (36, 36, 23.5, 26)]}

DEFS_BOCETO = ('<defs><filter id="lapiz" x="-10%" y="-10%" width="120%" height="120%">'
               '<feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="3" result="w"/>'
               '<feDisplacementMap in="SourceGraphic" in2="w" scale="2" result="d"/>'
               '<feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="7" result="g"/>'
               '<feDisplacementMap in="d" in2="g" scale=".8"/></filter><filter id="lapiz2" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="21" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="2.6"/></filter>'
               '<filter id="marcador" x="-10%" y="-10%" width="120%" height="120%">'
               '<feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="11" result="w"/>'
               '<feDisplacementMap in="SourceGraphic" in2="w" scale="1.1"/></filter></defs>')

def senas_bc(items, cols=2):
    return f'<div class="senas-bc c{cols}">' + "".join(
        f'<div class="sb">{cara(g, boceto=True)}<div class="sb-c">{c}</div><div class="sb-g">{t}</div></div>' for g, c, t in items) + "</div>"

def titulo_bc(txt, sub):
    return f'<div class="tbc"><span class="tbc-t">{txt}</span><span class="tbc-s">{sub}</span></div>'

def senas(items):
    return '<div class="senas">' + "".join(
        f'<div class="sn">{cara(g)}<div class="sn-c">{c}</div><div class="sn-g">{t}</div></div>' for g, c, t in items) + "</div>"


CARTAS = []   # (tema, rotulo, cuerpo)
def add(t, rotulo, cuerpo): CARTAS.append((t, rotulo, cuerpo))

# ---- Mazo: portada e índice
add(MAZO, "Portada",
    '<div class="mz-sello">' + E.sello(16, E.TINTA, E.PAPEL, uid="mz") + '</div>'
    + '<div class="t-t portada c">Juegos con<br>baraja española</div>'
    + '<div class="t-sub c">mazo de reglas · 7 juegos</div>'
    + caja('Guardalo en la caja con un <b>mazo español</b>. Cada juego tiene su portada con lo que hace falta; '
           'la <b>jerarquía del truco</b> sirve para Truco y Bazas.')
    + nota('Mazo de 40 = sin 8, 9 ni comodines. Mazo de 50 = con 8, 9 y 2 comodines.')
    + E.indice(MAZO, size=12, texto="Índice de juegos y reglas"))

add(MAZO, "Índice",
    E.titulo("Qué jugar", "según lo que hay a mano")
    + tabla([("Truco", "40 · lápiz", "2·4·6"), ("Escoba del 15", "40 · lápiz", "2–4"),
             ("Chinchón", "40+2 com. · lápiz", "2–6"), ("Desconfío", "40 o 50", "3–8"),
             ("Jodete", "50 · lápiz", "2–6"), ("Chin", "40 o 50", "2"), ("Bazas", "40 · lápiz", "2–10"),
             ("!Dash", "50 · lápiz", "2–6")], cab=("Juego", "Mazo", "Jug."), clase="idx")
    + nota('<b>Dash</b> tiene su propio mazo de ayudas (Nº 02): juego de memoria, gana la suma más baja.'))

add(MAZO, "Ayuda", c_jerarquia())

# ---- Truco (Nº 06)
add(T["truco"], "Portada", portada("truco", "manos y apuestas · sin flor",
    [("jugadores", "2, 4 o 6"), ("duracion", "20–40′ a 30 puntos"), ("naipes", "Española 40"), ("lapiz", "Lápiz o maíz")],
    "Ganá <b>2 de 3 manos</b> y apostá con <b>envido</b> y <b>truco</b>. Gana quien llega a <b>30</b> (15 malas + 15 buenas) o a 15."))

add(T["truco"], "Reglas", E.titulo("La mano: 3 rondas")
    + pasos("<b>3 cartas</b> a cada uno, hacia la derecha. El de la derecha del que da es <b>mano</b>: inicia el juego y gana los empates.",
            "Se juega <b>una carta por vez</b>: cada vuelta es una <b>ronda</b> y la gana la carta más alta (ver <b>jerarquía</b>). El que gana inicia la siguiente.",
            "Gana <b>el truco</b> (la mano) quien gana <b>2 de 3 rondas</b>: 1 punto si no se cantó truco.")
    + caja("<b>Parda en la 1ª:</b> define la 2ª (y si no, la 3ª; si todo es parda, gana el mano). <b>Parda en la 2ª o 3ª:</b> gana quien ganó la 1ª."))

add(T["truco"], "Reglas", E.titulo("Irse al mazo")
    + lista("En cualquier momento podés <b>irte al mazo</b>: el rival gana lo que estaba en juego.",
            "Si te vas en la <b>1ª ronda sin envido cantado</b>, el rival suma <b>2</b>."))
# Equipos en tarjeta propia (corrección de Aldana en Canva, 14/12/2026)
add(T["truco"], "Reglas", E.titulo("Equipos")
    + lista("<b>2 vs 2 o 3 vs 3</b>, sentados alternados.",
            "El primero de cada equipo es su <b>mano</b>: desempata el envido. El último es el <b>pie</b>: dirige y canta el truco y el envido.",
            "<b>Señas</b> entre compañeros para pasarse qué cartas tiene cada uno: ver las dos tarjetas de <b>señas</b>.",
            "<b>Pica-pica</b> o <b>punta y hacha</b> (6): de las 5 malas a las 5 buenas se alternan manos de a 6 con duelos mano a mano."))

add(T["truco"], "Señas", titulo_bc("Señas", "las que importan")
    + senas_bc([("cejas", "1 de espada", "el macho: cejas arriba"), ("guino", "1 de basto", "la hembra: un guiño"),
                ("boca-der", "7 de espada", "boca torcida a su derecha"), ("boca-izq", "7 de oro", "boca torcida a su izquierda"),
                ("muerde", "Cualquier 3", "se muerde el labio"), ("beso", "Cualquier 2", "un besito disimulado")])
    )

add(T["truco"], "Señas", titulo_bc("Señas", "y la letra chica")
    + senas_bc([("abre", "Ancho falso", "boca de pescado"), ("ciego", "Nada", "ojos cerrados: muerto"),
                ("nariz", "Envido 30+", "nariz arrugada"), ("cachetes", "Flor", "cachetes inflados")])
    + lista("Hacela cuando los rivales miran sus cartas, no a vos. Pasá las señas que sirven: no hace falta pasar toda la mano.",
            "Si te la junan, es de ellos. La trucha vale, pero también lo engañás a tu compañero.",
            "Mano a mano no hay señas. La flor, solo si juegan con flor.")
    )

add(T["truco"], "Envido", E.titulo("Envido: los tantos")
    + lista("<b>Dos del mismo palo:</b> 20 + sus valores. Las figuras valen 0. Máximo: <b>33</b> (7 y 6).",
            "<b>Tres del mismo palo:</b> las dos más altas.",
            "<b>Ninguna del mismo palo:</b> vale la carta más alta (figuras 0).")
    + caja("Se canta <b>una vez</b>, solo en la <b>1ª ronda</b>. Si cantan truco, podés contestar <b>«el envido está primero»</b>.")
    + lista("Canta los tantos primero el mano; los demás dicen el suyo solo si ganan, o <b>«son buenas»</b>.",
            "<b>Empate:</b> gana el mano, o el más cercano a él por la derecha. Si te lo piden, mostrás los tantos al final."))

add(T["truco"], "Puntos", E.titulo("Envido: puntos")
    + tabla([("Envido", "2", "1"), ("Envido + envido", "4", "2"), ("Real envido", "3", "1"),
             ("Envido + real", "5", "2"), ("Env. + env. + real", "7", "4"),
             ("!Falta envido", "lo que falta", "lo previo")], cab=("Canto", "Quiero", "No"), clase="t3")
    + nota("<b>Falta envido:</b> el ganador suma lo que le falta al que va adelante para llegar a 30. "
           "Variante: si el puntero está en malas, gana la partida."))

add(T["truco"], "Puntos", E.titulo("Truco: puntos")
    + tabla([("Truco", "2", "1"), ("Retruco", "3", "2"), ("Vale cuatro", "4", "3")], cab=("Canto", "Quiero", "No"), clase="t3")
    + lista("Se canta en cualquier momento de la mano, en tu turno.",
            "Se contesta <b>quiero</b>, <b>no quiero</b> o se sube.",
            "Solo sube el que <b>aceptó</b> el último canto (tiene el quiero).",
            "No querido: termina la mano y el que cantó cobra.")
    + nota("Flor: no se juega (opcional, ver reglas completas)."))

add(T["truco"], "Ayuda", E.titulo("Anotar", "cuadrados de 5")
    + '<div class="porotos">' + "".join(f'<span class="pq{" d" if i == 4 else ""}"></span>' for i in range(5)) + '</div>'
    + lista("Se anota con palitos en <b>cuadrados de 5</b>: cuatro lados y la diagonal. O con porotos o <b>granos de maíz</b> (opcional).",
            "A 30: tres cuadrados son las <b>malas</b>, raya, y tres más las <b>buenas</b>.",
            "Variantes que se acuerdan antes: partida a 15, falta envido en malas, irse al mazo en la 1ª.")
    + E.indice(T["truco"], size=12, texto="Reglas completas"))

# ---- Escoba del 15 (Nº 07)
add(T["escoba"], "Portada", portada("escoba", "levantar sumando 15",
    [("jugadores", "2–4 (6 en parejas)"), ("duracion", "15–30′"), ("naipes", "Española 40"), ("lapiz", "Papel y lápiz")],
    "Levantá cartas de la mesa que <b>sumen 15</b> con la tuya. Gana quien llega primero a <b>15 puntos</b>."))

add(T["escoba"], "Reglas", E.titulo("Valores y reparto")
    + tabla([("1 a 7", "su número"), ("Sota (10)", "8"), ("Caballo (11)", "9"), ("Rey (12)", "10")], cab=("Carta", "Vale"))
    + pasos("<b>3 cartas</b> a cada uno y <b>4 boca arriba</b> en la mesa.",
            "Si la mesa suma <b>15</b>, el que dio se la lleva: <b>escoba</b>. Si suma <b>30</b>, dos escobas.",
            "Cuando todos se quedan sin cartas, se reparten 3 más (nada a la mesa) hasta terminar el mazo."))

add(T["escoba"], "Reglas", E.titulo("El turno")
    + lista("Jugás <b>una carta</b>. Si con ella y una o varias de la mesa sumás <b>exactamente 15</b>, levantás todas.",
            "Una sola combinación por turno. Lo levantado va boca abajo a tu montón.",
            "Si no podés o no querés, la dejás en la mesa.")
    + caja("<b>Escoba:</b> si levantando dejás la mesa vacía. Marcala con la carta cruzada en tu montón.")
    + nota("Al final del mazo, lo que queda en la mesa se lo lleva el <b>último que levantó</b> (no es escoba)."))

add(T["escoba"], "Puntos", E.titulo("Puntos de la mano")
    + tabla([("Cada escoba", "1"), ("Más cartas (21+)", "1"), ("Más oros (6+)", "1"),
             ("Siete de oro", "1"), ("La setenta (más sietes)", "1")])
    + lista("<b>Empate</b> en cartas, oros o sietes: ese punto no es de nadie.",
            "Gana quien llega o pasa <b>15</b> al terminar una mano; si son varios, el que más tiene.")
    + nota("Variantes: a 21 o 31 · parejas suman juntas · escoba obligada · 10 oros = 2 puntos.")
    + E.indice(T["escoba"], size=11, texto="Reglas completas"))

# ---- Chinchón (Nº 08)
add(T["chinchon"], "Portada", portada("chinchon", "combinar escaleras y piernas",
    [("jugadores", "2–6"), ("duracion", "30–60′"), ("naipes", "Española 40 + 2 comodines"), ("lapiz", "Papel y lápiz")],
    "Combiná tus 7 cartas y cerrá con poco suelto. Lo que no combinás suma; quien pasa <b>100</b> queda afuera."))

add(T["chinchon"], "Reglas", E.titulo("Combinaciones y turno")
    + lista("<b>Escalera:</b> 3+ del <b>mismo palo</b> seguidas (…7-10-11…). No da la vuelta.",
            "<b>Pierna:</b> 3 o 4 del <b>mismo número</b>.",
            "<b>Comodín:</b> reemplaza cualquier carta; uno por combinación.")
    + pasos("<b>7 cartas</b> a cada uno; una boca arriba empieza el pozo.",
            "En tu turno <b>robás</b> del mazo o la de arriba del pozo…",
            "…y <b>descartás</b> una. Siempre te quedan 7."))

add(T["chinchon"], "Reglas", E.titulo("Cerrar")
    + caja("Después de robar podés <b>cerrar</b> si te queda <b>a lo sumo 1 carta suelta</b> que valga <b>5 o menos</b>.")
    + lista("Descartás boca abajo y bajás tus combinaciones.",
            "Los demás bajan las suyas y pueden <b>colgar</b> sueltas en las del que cerró.")
    + tabla([("Cerrar sin nada suelto", "−10"), ("Chinchón con comodín", "−25"),
             ("!Chinchón: escalera de 7 sin comodín", "gana")]))

add(T["chinchon"], "Puntos", E.titulo("Puntos y final")
    + tabla([("1 a 7", "su número"), ("Sota, caballo, rey", "10·11·12"), ("Comodín suelto", "25")], cab=("Suelta", "Suma"))
    + lista("Cada uno suma sus cartas <b>sin combinar</b>. Se anota.",
            "Quien pasa <b>100</b> queda eliminado. Gana el último que queda.",
            "<b>Reenganche:</b> el eliminado puede volver una vez con los puntos del que más tiene (no si quedan 2)."))

add(T["chinchon"], "Variantes", E.titulo("Variantes", "acordar antes de empezar")
    + tabla([("Cerrar con", "5 · 3 · 7"), ("Figuras", "10-11-12 · todas 10"), ("Comodín suelto", "25 · 50"),
             ("Mazo", "40+2 · 40 · 50"), ("Eliminación", "100 · 50 · 150"), ("Colgar", "solo al que cerró · a todos"),
             ("1ª vuelta", "se cierra · no")], cab=("Tema", "Opciones (base primero)"), clase="var")
    + E.indice(T["chinchon"], size=11, texto="Reglas completas"))

# ---- Desconfío (Nº 09)
add(T["desconfio"], "Portada", portada("desconfio", "bluff · quedarse sin cartas",
    [("jugadores", "3–8"), ("duracion", "10–25′"), ("naipes", "Española 40 o 50"), ("lapiz", "Sin papel")],
    "Tirá cartas boca abajo diciendo qué son. Si te descubren mintiendo, te comés la pila. Gana el primero <b>sin cartas</b>."))

add(T["desconfio"], "Reglas", E.titulo("El turno", "y ¡desconfío!")
    + pasos("Se reparten <b>todas</b> las cartas.",
            "En tu turno tirás <b>las que quieras</b> boca abajo y <b>declarás</b> qué son: «dos cincos». Podés mentir con el número.",
            "Antes de que juegue el siguiente, cualquiera puede gritar <b>«¡Desconfío!»</b> y se da vuelta la última jugada.")
    + caja("<b>Era mentira:</b> el que tiró se lleva toda la pila.<br><b>Era verdad:</b> se la lleva el que desconfió.")
    + nota("Empieza la pila nueva el que no se la llevó."))

add(T["desconfio"], "Variantes", E.titulo("Variantes del canto")
    + tabla([("!Libre (la de la casa)", "cualquier número"), ("Mismo número", "todos el del primero, o pasar"),
             ("Escalera", "1, 2, 3… sin pasar"), ("±1", "igual, uno más o uno menos")], cab=("Variante", "Qué se canta"))
    + lista("Ganás al tirar tu última carta si nadie desconfía, o si desconfían y era verdad.",
            "Opcional: máximo 4 cartas por jugada; comodines siempre son verdad.")
    + E.indice(T["desconfio"], size=11, texto="Reglas completas"))

# ---- Jodete (Nº 10)
add(T["jodete"], "Portada", portada("jodete", "descarte por palo o número",
    [("jugadores", "2–6"), ("duracion", "5–10′ por mano"), ("naipes", "Española 50"), ("lapiz", "Lápiz si es a puntos")],
    "Quedate <b>sin cartas</b> primero, tirando del mismo palo o número. Las especiales castigan al siguiente."))

add(T["jodete"], "Reglas", E.titulo("El turno")
    + pasos("<b>7 cartas</b> a cada uno (5 si son 5 o 6). Una boca arriba empieza el pozo.",
            "Tirás una del <b>mismo palo o número</b> que la de arriba.",
            "Si no podés, <b>robás 1</b>: si sirve la tirás, si no decís «paso».")
    + caja("Con <b>una carta</b> decí <b>«¡Una!»</b>. Si otro grita antes <b>«¡Jodete!»</b>, robás <b>5</b>.")
    + nota("Jugar o robar fuera de turno: 2 de castigo. Si se acaba el mazo, se mezcla el pozo menos la de arriba."))

add(T["jodete"], "Especiales", E.titulo("Cartas especiales")
    + tabla([("2", "el siguiente <b>roba 2</b>; con otro 2 se acumula"), ("7", "el siguiente <b>roba 1</b>"),
             ("4", "<b>tirás de nuevo</b>"), ("1 (as)", "<b>cambiás el palo</b>; va sobre cualquiera"),
             ("11", "<b>cambia el sentido</b>"), ("12", "<b>saltea</b> al siguiente"),
             ("Comodín", "los demás roban 1 y volvés a tirar")], cab=("Carta", "Efecto"), clase="esp"))

add(T["jodete"], "Puntos", E.titulo("Espejito y puntos")
    + caja("<b>Espejito</b> (con 2 mazos): si tiran una carta y tenés <b>la misma exacta</b>, la tirás encima al instante. Sigue el que está después de vos.")
    + tabla([("El que sale", "−10"), ("1 y 2", "20"), ("Figuras", "10"), ("Comodín", "50"), ("Resto", "su nº")], cab=("Al terminar la mano", "Suma"))
    + nota("Quien pasa <b>100</b> pierde. Sin anotar: al mejor de 3.")
    + E.indice(T["jodete"], size=10, texto="Reglas completas"))

# ---- Chin (Nº 11)
add(T["chin"], "Portada", portada("chin", "velocidad · sin turnos",
    [("jugadores", "2"), ("duracion", "3–10′"), ("naipes", "Española 40 o 50"), ("lapiz", "Sin papel")],
    "Los dos a la vez: tirá cartas <b>un número arriba o abajo</b> sobre dos pilas del centro. Gana el primero <b>sin cartas</b>."))

add(T["chin"], "Reglas", E.titulo("Cómo se juega")
    + pasos("Media baraja boca abajo para cada uno: tu <b>mazo</b>. Das vuelta <b>4</b> en fila frente a vos.",
            "A la cuenta de 3, cada uno pone una carta de su mazo en el centro: las <b>2 pilas</b>.",
            "Sin turnos: tirá de tu fila sobre <b>cualquier pila</b> si es <b>±1</b> de la de arriba (sobre un 5, un 4 o un 6). Reponé robando.")
    + caja("Las pilas son <b>acumulativas</b>: siempre cuenta solo la de arriba. Del 12 se pasa al 1.")
    + nota("Una mano, una carta por vez. Si tiran juntos, vale la primera."))

add(T["chin"], "Reglas", E.titulo("¡Chin!")
    + caja("Si las dos pilas muestran el <b>mismo número</b>, el primero que canta <b>«¡Chin!»</b> y golpea entre las pilas gana: <b>el otro se lleva las dos pilas</b> a su mazo.")
    + lista("<b>Chin falso:</b> te las llevás vos.",
            "<b>Trabados</b> (nadie puede jugar): se juntan las pilas <b>menos la de arriba</b> de cada una, se mezclan y vuelven al mazo del que se roba.",
            "Gana el primero sin mazo ni fila.")
    + nota("Variante: para ganar, cantar «¡Chin final!» golpeando entre las pilas.")
    + E.indice(T["chin"], size=11, texto="Reglas completas"))

# ---- Bazas (Nº 12)
add(T["bazas"], "Portada", portada("bazas", "apostar manos exactas",
    [("jugadores", "2–10"), ("duracion", "20–40′"), ("naipes", "Española 40"), ("lapiz", "Papel y lápiz")],
    "Mirá tus 4 cartas y decí <b>cuántas manos vas a ganar</b>. Si acertás, no sumás. Gana el que <b>menos suma</b>."))

add(T["bazas"], "Reglas", E.titulo("Apuesta y manos")
    + pasos("<b>4 cartas</b> a cada uno, todas las rondas. El que da rota.",
            "Desde la derecha del que da, cada uno dice cuántas manos gana (0 a 4). Se anota.",
            "Sale el de la derecha del que da. Una carta cada uno: gana la más alta de la <b>jerarquía del truco</b>. Sin triunfo ni seguir palo.",
            "El que gana se guarda la mano y sale en la siguiente.")
    + nota("Empate de escalón: gana la primera que se tiró."))

add(T["bazas"], "Puntos", E.titulo("Puntos y final")
    + tabla([("!Acertaste justo", "0"), ("Le erraste", "la diferencia")], cab=("Resultado", "Suma"))
    + nota("Dijiste 2 y ganaste 0 → sumás 2.")
    + lista("<b>Final</b> (a probar): cada uno da 2 veces, o termina cuando alguien llega a 10. Gana el que menos tiene.",
            "<b>Más picante:</b> el que da no puede apostar un número que haga sumar 4 entre todos.")
    + E.indice(T["bazas"], size=11, texto="Reglas completas"))


# ------------------------------------------------------------------ armado
def numerar(cartas):
    """n/total por juego en el pie."""
    tot, idx, out = {}, {}, []
    for t, *_ in cartas: tot[t["clave"]] = tot.get(t["clave"], 0) + 1
    for t, rot, cuerpo in cartas:
        idx[t["clave"]] = idx.get(t["clave"], 0) + 1
        rot = rot if t is MAZO else f'{t["nombre"]} · {rot}'
        html = E.carta(t, cuerpo, rot, idx[t["clave"]], tot[t["clave"]], clase="c-" + t["clave"])
        if t is MAZO: html = html.replace("Nº 00", "Reglas")
        out.append(html)
    return out

CSS = """
.carta { font-size: 7pt; line-height: 1.27; }
.cuerpo { gap: 1.5mm; padding-top: 2.6mm; }
.t-t { font-size: 11.5pt; }
.t-t.portada { font-family: 'Fraunces', serif; font-weight: 800; font-size: 19pt; line-height: 1; }
.t-t.portada.c, .t-sub.c { text-align: center; }
.c-mazo .t-t.portada.c { font-size: 15pt; }
.mz-sello { display: flex; justify-content: center; margin-top: 1mm; }
.ficha { font-size: 6.4pt; }
.caja { padding: 1.5mm 2mm; }
.lista { list-style: none; display: flex; flex-direction: column; gap: 1.1mm; }
.lista li { position: relative; padding-left: 2.6mm; }
.lista li::before { content: ""; position: absolute; left: .3mm; top: 1.25mm; width: 1.2mm; height: 1.2mm; border-radius: 50%; background: var(--acento); }
.pasos { gap: 1.2mm; }
.tabla td, .tabla th { padding: .7mm .6mm; }
.tabla .v { font: 700 7.4pt 'Archivo Narrow'; white-space: nowrap; }
.tabla.t3 td:nth-child(2) { text-align: right; font: 700 7.4pt 'Archivo Narrow'; }
.tabla.t3 th:nth-child(2), .tabla.t3 th:last-child { text-align: right; }
.tabla.esp td:first-child { font: 700 8pt 'Archivo Narrow'; color: var(--acento); white-space: nowrap; width: 12mm; }
.tabla.esp .v { font: 400 7pt 'Inter'; text-align: left; white-space: normal; }
.tabla.var .v { font: 600 6.8pt 'Archivo Narrow'; }
.tabla.idx td { padding: .9mm .6mm; }
.tabla.idx td:nth-child(2) { font: 600 6.6pt 'Archivo Narrow'; color: #6B625A; }
.tabla.jer td { padding: .42mm .6mm; }
.tabla.jer .jn { font: 700 6.8pt 'Archivo Narrow'; color: var(--acento); width: 4.5mm; text-align: right; }
.tabla.jer .ja { font: italic 400 6.2pt 'Inter'; color: #6B625A; text-align: right; }
.porotos { display: flex; justify-content: center; padding: 1mm 0; }
.pq { display: none; }
.porotos::before { content: ""; width: 9mm; height: 9mm; border: .5mm solid var(--tinta);
  background: linear-gradient(45deg, transparent calc(50% - .25mm), var(--tinta) calc(50% - .25mm), var(--tinta) calc(50% + .25mm), transparent calc(50% + .25mm)); }
.senas { display: grid; grid-template-columns: 1fr 1fr; gap: 1.2mm 1.5mm; }
.senas .sn { display: grid; grid-template-columns: 11.5mm 1fr; grid-template-rows: auto 1fr; column-gap: 1.3mm; align-items: center;
  background: #fff; border: .25mm solid #E4DCCB; border-radius: 1.4mm; padding: 1mm .9mm; min-height: 17mm; }
.senas .cara { grid-row: 1 / 3; width: 11.5mm !important; height: 11.5mm !important; }
.senas .sn-c { font: 700 7.6pt 'Archivo Narrow'; color: var(--acento); align-self: end; line-height: 1.05; }
.senas .sn-g { font-size: 6.2pt; line-height: 1.15; align-self: start; color: #3A322C; }
.tbc { display: flex; align-items: baseline; gap: 2mm; margin-bottom: .4mm; }
.tbc-t { font: 400 21pt/0.9 'Archivo Black'; text-transform: uppercase; letter-spacing: -.02em; color: #111; }
.tbc-s { font: 400 8pt 'Permanent Marker'; color: #EE4026; transform: rotate(-4deg); white-space: nowrap; }
.senas-bc { display: grid; grid-template-columns: 1fr 1fr; gap: 1.6mm 2.2mm; }
.senas-bc .cara.bc { width: 100%; height: auto; display: block; background: #fff; }
.senas-bc .sb-c { font: 400 6.6pt/1 'Archivo Black'; text-transform: uppercase; color: #111; margin-top: .9mm; letter-spacing: -.01em; }
.senas-bc .sb-g { font: 400 6.4pt/1.05 'Permanent Marker'; color: #EE4026; transform: rotate(-3deg); transform-origin: left top;
  margin: .5mm 0 0 2.5mm; }
.nbc { font: 400 6.4pt 'Permanent Marker'; color: #555; text-align: center; margin-top: .6mm; }
.c-truco .senas-bc + .lista { margin-top: .6mm; } .c-truco .senas-bc + .lista li { font-size: 6.2pt; line-height: 1.22; }
.indice { gap: 1.8mm; padding-top: 1.2mm; }
"""


if __name__ == "__main__":
    frentes = numerar(CARTAS)


    hojas = []
    for i in range(0, len(frentes), 9):
        grupo = frentes[i:i + 9]
        hojas.append(E.pliego(grupo, f"Reglas · baraja española · hoja {i // 9 + 1}"))
        hojas.append(E.pliego_dorsos(MAZO, len(grupo)).replace("Nº 00", "Reglas"))

    temas = [MAZO] + list(T.values())
    E.guardar(E.documento(temas, hojas, CSS, "Mazo de reglas · baraja española"), os.path.join(AQUI, SALIDA + ".html"))
    # Páginas del tamaño del naipe (el CSS común deja A4).
    SUELTAS_CSS = "@page { size: 63mm 88mm; margin: 0; } html, body { background: #fff; } .suelta { margin: 0; }"
    sueltas = E.sueltas(frentes + [E.dorso(MAZO).replace("Nº 00", "Reglas")])
    E.guardar(E.documento(temas, [sueltas], CSS + SUELTAS_CSS, "Mazo de reglas · baraja española · sueltas"), os.path.join(AQUI, SALIDA + "-sueltas.html"))
    print(len(frentes), "tarjetas")

    # Imprenta: sangrado 3 mm, carta a carta + pliegos A3 (ver juegos/_estilo/GUIA.md §6c y ../imprenta/README.md)
    print(E.exportar_imprenta(temas, frentes, E.dorso(MAZO, sangrado=True).replace("Nº 00", "Reglas"), CSS,
                              os.path.join(AQUI, "..", "imprenta"), "mazo-reglas-espanola-imprenta",
                              titulo="Mazo de reglas · baraja española · Piltrafa"))
