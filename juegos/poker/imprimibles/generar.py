# -*- coding: utf-8 -*-
# Generador de imprimibles: Póker (Texas Hold'em) · Piltrafa Nº 03
# Uso: python3 generar.py  → poker-imprimibles.html/.pdf y poker-sueltas.html/.pdf (para Canva) al lado.
# Estilo común: ../../_estilo/estilo.py (ver ../../_estilo/GUIA.md)
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "_estilo"))
import estilo as E

# Acento: verde paño (no lo usa otro juego). Acento 2: rojo para corazones y diamantes.
TEMA = E.tema("poker", "Póker", 3, acento="#1E5A43", acento2="#B8322E",
              fuente_titulo="'Fraunces', serif", fuente_texto="'Inter', sans-serif",
              fuentes=["inter"], formato="poker")

ROJOS = "♥♦"
def naipes(txt):
    """'A♠ K♠ Q♠' → fila de mini naipes."""
    out = []
    for c in txt.split():
        cls = "mn r" if c[-1] in ROJOS else ("mn x" if c == "·" else "mn")
        out.append(f'<span class="{cls}">{c}</span>')
    return f'<span class="mns">{"".join(out)}</span>'

RANKING = [
    ("Escalera real", "A♠ K♠ Q♠ J♠ 10♠"),
    ("Escalera de color", "9♥ 8♥ 7♥ 6♥ 5♥"),
    ("Póker", "Q♣ Q♦ Q♥ Q♠ 7♦"),
    ("Full", "8♠ 8♦ 8♣ K♥ K♠"),
    ("Color", "A♦ J♦ 9♦ 6♦ 3♦"),
    ("Escalera", "10♣ 9♦ 8♠ 7♥ 6♣"),
    ("Trío", "7♠ 7♥ 7♦ K♣ 2♠"),
    ("Doble par", "J♥ J♣ 4♠ 4♦ A♣"),
    ("Par", "10♠ 10♥ A♦ 8♣ 3♠"),
    ("Carta alta", "A♣ Q♦ 9♠ 6♥ 2♣"),
]

def carta_ranking(n=None, total=None, pie_texto=None):
    filas = "".join(f'<tr><td class="rk-n">{i}</td><td class="rk-m">{m}</td><td class="rk-c">{naipes(c)}</td></tr>'
                    for i, (m, c) in enumerate(RANKING, 1))
    return E.carta(TEMA, E.titulo("Ranking de manos", "de mayor a menor")
                   + f'<table class="rk">{filas}</table>'
                   + '<p class="nota">Siempre cuentan 5 cartas. Los palos no desempatan. A-2-3-4-5 es escalera (la más baja).</p>',
                   "Ayuda", n, total, clase="c-rk", pie_texto=pie_texto)

TOTAL = 9
frentes = [
    # 1 Portada
    E.carta(TEMA,
            '<div class="t-t portada">Póker</div><div class="t-sub">Texas Hold\'em · sin límite</div>'
            + E.ficha([("jugadores", "2–10 (ideal 4–8)"), ("duracion", "Torneo de 6: ~1 h 30"),
                       ("naipes", "Mazo de póker 52, sin comodines"), ("lapiz", "Fichas, porotos o papel")])
            + f'<div class="portada-mns">{naipes("A♠ A♥")}</div>'
            + '<div class="caja">Armá la <b>mejor mano de 5 cartas</b> con tus 2 y las 5 de la mesa, o hacé que los demás se retiren. Gana quien se queda con todas las fichas.</div>'
            + E.indice(TEMA, size=12),
            "Portada", 1, TOTAL),
    # 2 Ranking
    carta_ranking(2, TOTAL),
    # 3 Desempates
    E.carta(TEMA, E.titulo("Desempates", "misma categoría de mano")
            + '<ol class="pasos">'
              '<li>Gana el valor más alto de lo que forma la mano: trío de K le gana a trío de 9.</li>'
              '<li><b>Full:</b> manda el trío; si empata, el par.</li>'
              '<li><b>Doble par:</b> par alto, después el segundo, después la quinta carta.</li>'
              '<li>Si sigue igual deciden las <b>cartas sueltas</b> (kickers), de mayor a menor, hasta completar 5.</li>'
              '</ol>'
            + '<div class="caja">Todo igual: se <b>reparte el pozo</b>. La ficha que sobra va al primero a la izquierda del botón.</div>'
            + '<p class="nota">A va arriba (A-K-Q-J-10) o abajo (A-2-3-4-5). Q-K-A-2-3 no es escalera.</p>',
            "Reglas", 3, TOTAL),
    # 4 La mano
    E.carta(TEMA, E.titulo("Una mano", "cuatro calles")
            + '<table class="tabla calles"><tr><th>Calle</th><th>Se reparte</th></tr>'
              '<tr><td><b>Pre-flop</b></td><td>2 propias boca abajo</td></tr>'
              '<tr><td><b>Flop</b></td><td>3 a la mesa</td></tr>'
              '<tr><td><b>Turn</b></td><td>1 más (van 4)</td></tr>'
              '<tr><td><b>River</b></td><td>1 más (van 5)</td></tr></table>'
            + '<ol class="pasos"><li>Antes de repartir: <b>ciega chica</b> (izq. del botón) y <b>ciega grande</b> (el siguiente).</li>'
              '<li>Después de cada reparto, <b>ronda de apuestas</b>.</li>'
              '<li>Pre-flop habla primero el de la izq. de la ciega grande; después, el primero a la izq. del botón.</li></ol>'
            + '<p class="nota">Se quema 1 carta antes del flop, el turn y el river. El botón pasa a la izquierda en cada mano.</p>',
            "Reglas", 4, TOTAL),
    # 5 Apuestas
    E.carta(TEMA, E.titulo("Tu turno de hablar", "ronda de apuestas")
            + '<table class="tabla acc">'
              '<tr><td><b>Pasar</b></td><td>Si nadie apostó en la ronda.</td></tr>'
              '<tr><td><b>Apostar</b></td><td>Mínimo: la ciega grande.</td></tr>'
              '<tr><td><b>Igualar</b></td><td>Poner lo mismo que la apuesta más alta.</td></tr>'
              '<tr><td><b>Subir</b></td><td>Igualar y poner al menos lo mismo que la última subida.</td></tr>'
              '<tr><td><b>Retirarse</b></td><td>Tirás las cartas; perdés lo que pusiste.</td></tr>'
              '<tr class="hl"><td><b>All-in</b></td><td>Todas tus fichas. Siempre se puede.</td></tr></table>'
            + '<div class="caja">La ronda termina cuando todos los que siguen pusieron lo mismo. Si queda uno solo, se lleva el pozo sin mostrar.</div>',
            "Reglas", 5, TOTAL),
    # 6 All-in y muestra
    E.carta(TEMA, E.titulo("All-in y muestra")
            + '<p>Quien va all-in solo le puede ganar a cada rival <b>lo mismo que puso</b>. Lo que los demás apuesten encima arma un <b>pozo secundario</b> solo para ellos.</p>'
            + '<div class="caja"><b>Ej.:</b> A va all-in con 20; B y C igualan y apuestan 50 más. Pozo principal 60 (A, B, C) · secundario 100 (B y C).</div>'
            + '<p><b>Muestra:</b> enseña primero el último que apostó en el river; si todos pasaron, el primero a la izq. del botón.</p>'
            + '<p class="nota">Podés usar 2, 1 o ninguna de tus cartas. Si la mejor mano es la mesa, "juega la mesa".</p>',
            "Reglas", 6, TOTAL),
    # 7 Fichas
    E.carta(TEMA, E.titulo("Fichas", "100 por jugador")
            + '<table class="tabla"><tr><th>Valor</th><th>Cant.</th><th>Sin fichas</th></tr>'
              '<tr><td class="v">1</td><td>10</td><td>porotos blancos o fósforos</td></tr>'
              '<tr><td class="v">5</td><td>8</td><td>porotos negros o garbanzos</td></tr>'
              '<tr><td class="v">25</td><td>2</td><td>monedas</td></tr></table>'
            + '<div class="caja"><b>Sin nada:</b> papel y lapicera. Cada uno tiene su saldo; las apuestas se dicen en voz alta y alguien anota al cerrar cada mano.</div>'
            + '<p class="nota">Para elegir el primer botón, cada uno saca una carta: la más alta reparte.</p>',
            "Material", 7, TOTAL),
    # 8 Torneo
    E.carta(TEMA, E.titulo("Torneo casero", "ciegas que suben")
            + '<table class="tabla niv"><tr><th>Nivel</th><th>Ciegas</th><th>Nivel</th><th>Ciegas</th></tr>'
              '<tr><td>1</td><td class="v">1 / 2</td><td>5</td><td class="v">5 / 10</td></tr>'
              '<tr><td>2</td><td class="v">2 / 4</td><td>6</td><td class="v">8 / 16</td></tr>'
              '<tr><td>3</td><td class="v">3 / 6</td><td>7</td><td class="v">10 / 20</td></tr>'
              '<tr><td>4</td><td class="v">4 / 8</td><td>8</td><td class="v">15 / 30</td></tr></table>'
            + '<div class="caja">Suben cada <b>15 minutos</b> (o cada 10 manos). El que se queda sin fichas sale. Gana el último en pie.</div>'
            + '<p class="nota">Mano a mano: el botón pone la ciega chica y habla primero antes del flop. Para cortar antes: a la hora pactada, gana quien tenga más fichas.</p>',
            "Reglas", 8, TOTAL),
    # 9 Variantes
    E.carta(TEMA, E.titulo("Variantes")
            + '<div class="var"><div class="var-t">Omaha</div><p>Como Hold\'em, pero recibís <b>4 propias</b> y tenés que usar <b>exactamente 2</b> de ellas y <b>3 de la mesa</b>. Se juega con límite de pozo: la apuesta máxima es el pozo.</p></div>'
            + '<div class="var"><div class="var-t">Póker cerrado</div><p><b>5 cartas</b> propias, sin mesa. Apuesta, <b>cambio de 0 a 3</b> cartas (4 si mostrás un As), segunda apuesta y muestra. Casero: <b>jotas o mejor para abrir</b>.</p></div>'
            + E.indice(TEMA, size=12, texto="Reglas completas y más juegos"),
            "Variantes", 9, TOTAL),
]

# Hoja 2: una tarjeta de ranking por jugador (ayuda de mesa)
ayudas = [carta_ranking(pie_texto="Póker · ayuda de mesa") for _ in range(9)]

CSS = """
.j-poker .t-t { font-weight: 800; letter-spacing: -.01em; }
.j-poker .t-t.portada { font-size: 30pt; line-height: .95; }
.j-poker .cuerpo { gap: 1.6mm; }
.j-poker p { font-size: 7pt; }
.mns { display: inline-flex; gap: .45mm; }
.mn { display: inline-block; min-width: 4.1mm; height: 4.5mm; padding: 0 .3mm; border: .18mm solid #B9AE9C; border-radius: .6mm; background: #FFFDF8;
  font: 700 5.4pt/4.2mm 'Archivo Narrow'; text-align: center; color: #1F1A17; letter-spacing: -.02em; }
.mn.r { color: var(--acento2); }
.portada-mns .mn { min-width: 8mm; height: 11mm; font-size: 10pt; line-height: 10.5mm; border-radius: 1.4mm; box-shadow: .4mm .4mm 0 rgba(0,0,0,.12); }
.portada-mns { display: flex; justify-content: center; padding: .6mm 0; }
.portada-mns .mns { gap: 1.6mm; }
.rk { width: 100%; border-collapse: collapse; }
.rk td { padding: .38mm 0; border-bottom: .15mm solid #D6CAB6; vertical-align: middle; }
.rk-n { width: 3.6mm; font: 700 6.4pt 'Archivo Narrow'; color: var(--acento); }
.rk-m { font: 700 6.8pt/1.05 'Archivo Narrow'; }
.rk-c { text-align: right; }
.c-rk .cuerpo { gap: 1.2mm; padding-top: 2.6mm; }
.c-rk .t-t { font-size: 11.5pt; }
.c-rk .nota { font-size: 6.2pt; line-height: 1.2; }
.calles td, .acc td { font-size: 6.8pt; }
.acc td:first-child { width: 13mm; }
.niv td { font-size: 7pt; }
.niv td.v, .niv th:nth-child(2), .niv th:nth-child(4) { text-align: center; }
.niv td:nth-child(2) { border-right: .15mm solid #D6CAB6; }
.j-poker .tabla td.v + td { padding-left: 2mm; }
.var { border-left: .7mm solid var(--acento); padding-left: 2mm; }
.var-t { font: 700 6.4pt 'Archivo Narrow'; letter-spacing: .12em; text-transform: uppercase; color: var(--acento); margin-bottom: .4mm; }
.var p { font-size: 6.9pt; }
"""

hojas = [E.pliego(frentes, "Póker · reglas"), E.pliego_dorsos(TEMA, 9),
         E.pliego(ayudas, "Póker · ranking de manos, una por jugador"), E.pliego_dorsos(TEMA, 9)]
E.guardar(E.documento(TEMA, hojas, CSS), os.path.join(AQUI, "poker-imprimibles.html"))
E.guardar(E.documento(TEMA, [E.sueltas(frentes + [E.dorso(TEMA)])], CSS), os.path.join(AQUI, "poker-sueltas.html"))

# Imprenta: sangrado 3 mm, carta a carta + pliegos A3 (ver juegos/_estilo/GUIA.md §6c y ../imprenta/README.md)
print(E.exportar_imprenta(TEMA, frentes + ayudas[:1], E.dorso(TEMA, sangrado=True), CSS,
                          os.path.join(AQUI, "..", "imprenta"), "poker-imprenta", titulo="Póker · Piltrafa Nº 03"))
