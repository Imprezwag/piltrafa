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
T = {k: E.tema(k, n, num, **dict(KW, acento=ac)) for k, (n, num, ac) in JUEGOS.items()}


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
    [("jugadores", "2, 4 o 6"), ("duracion", "20–40′ a 30"), ("naipes", "Española 40"), ("lapiz", "Lápiz o porotos")],
    "Ganá <b>2 de 3 manos</b> y apostá con <b>envido</b> y <b>truco</b>. Gana quien llega a <b>30</b> (15 malas + 15 buenas) o a 15."))

add(T["truco"], "Reglas", E.titulo("Reparto y manos")
    + pasos("<b>3 cartas</b> a cada uno, hacia la derecha. El de la derecha del que da es <b>mano</b>: sale primero y gana los empates.",
            "Se juega <b>una carta por vez</b>: cada vuelta es una <b>mano</b> y la gana la carta más alta (ver <b>jerarquía</b>). El que gana sale en la siguiente.",
            "Gana <b>el truco</b> quien gana <b>2 de 3 manos</b>: 1 punto si no se cantó truco.")
    + caja("<b>Parda en la 1ª:</b> define la 2ª (y si no, la 3ª; si todo es parda, gana el mano). <b>Parda en la 2ª o 3ª:</b> gana quien ganó la 1ª."))

add(T["truco"], "Reglas", E.titulo("Irse al mazo", "y equipos")
    + lista("En cualquier momento podés <b>irte al mazo</b>: el rival gana lo que estaba en juego.",
            "Si te vas en la <b>1ª mano sin envido cantado</b>, el rival suma <b>2</b>.",
            "<b>Equipos</b> (2 vs 2 o 3 vs 3) sentados alternados. El último de cada equipo es el <b>pie</b> y dirige.",
            "<b>Señas</b> entre compañeros: guiño = un 3, morro = 1 de espada, cejas = 1 de basto… Si te ven, las usan.",
            "<b>Pica-pica</b> (6): en la mitad de la partida se alternan rondas de a 6 con duelos mano a mano."))

add(T["truco"], "Envido", E.titulo("Envido: los tantos")
    + lista("<b>Dos del mismo palo:</b> 20 + sus valores. Las figuras valen 0. Máximo: <b>33</b> (7 y 6).",
            "<b>Tres del mismo palo:</b> las dos más altas.",
            "<b>Ninguna del mismo palo:</b> vale la carta más alta (figuras 0).")
    + caja("Se canta <b>una vez</b>, solo en la <b>1ª mano</b>. Si cantan truco, podés contestar <b>«el envido está primero»</b>.")
    + lista("Canta los tantos primero el mano; los demás dicen el suyo solo si ganan, o <b>«son buenas»</b>.",
            "<b>Empate:</b> gana el mano. Si te lo piden, mostrás los tantos al final."))

add(T["truco"], "Puntos", E.titulo("Envido: puntos")
    + tabla([("Envido", "2", "1"), ("Envido + envido", "4", "2"), ("Real envido", "3", "1"),
             ("Envido + real", "5", "2"), ("Env. + env. + real", "7", "4"),
             ("!Falta envido", "lo que falta", "lo previo")], cab=("Canto", "Quiero", "No"), clase="t3")
    + nota("<b>Falta envido:</b> el ganador suma lo que le falta al que va adelante para llegar a 30. "
           "Variante: si el puntero está en malas, gana la partida."))

add(T["truco"], "Puntos", E.titulo("Truco: puntos")
    + tabla([("Truco", "2", "1"), ("Retruco", "3", "2"), ("Vale cuatro", "4", "3")], cab=("Canto", "Quiero", "No"), clase="t3")
    + lista("Se canta en cualquier momento de la ronda, en tu turno.",
            "Se contesta <b>quiero</b>, <b>no quiero</b> o se sube.",
            "Solo sube el que <b>aceptó</b> el último canto (tiene el quiero).",
            "No querido: termina la ronda y el que cantó cobra.")
    + nota("Flor: no se juega (opcional, ver reglas completas)."))

add(T["truco"], "Ayuda", E.titulo("Anotar", "cuadrados de 5")
    + '<div class="porotos">' + "".join(f'<span class="pq{" d" if i == 4 else ""}"></span>' for i in range(5)) + '</div>'
    + lista("Se anota con palitos en <b>cuadrados de 5</b>: cuatro lados y la diagonal. O con porotos.",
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

frentes = numerar(CARTAS)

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
.indice { gap: 1.8mm; padding-top: 1.2mm; }
"""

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
