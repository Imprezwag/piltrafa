# -*- coding: utf-8 -*-
# Generador de imprimibles: <Nombre del juego>
# Uso: python3 generar.py      → deja <juego>.html/.pdf y <juego>-sueltas.pdf (para Canva) al lado.
# Estilo común: ../../_estilo/estilo.py  (leer ../../_estilo/GUIA.md antes de diseñar)
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "_estilo"))
import estilo as E

# 1. Tema: número de colección (siguiente libre en juegos/README.md), acento propio y fuentes.
#    fuentes=[...] son archivos de _estilo/fuentes/ (sin .css). Fraunces y Archivo Narrow ya vienen.
TEMA = E.tema("clave", "Nombre del juego", 99, acento="#2F6B4F",
              fuente_titulo="'Fraunces', serif", fuente_texto="'Archivo Narrow', sans-serif",
              fuentes=[], formato="poker")

# 2. Tarjetas de frente
TOTAL = 3
frentes = [
    E.carta(TEMA,
            f'<div class="t-t" style="font-size:22pt">{TEMA["nombre"]}</div>'
            + E.ficha([("jugadores", "2–4"), ("duracion", "20 min"), ("naipes", "Mazo español 40"), ("lapiz", "Papel y lápiz")])
            + '<div class="caja">Objetivo en una línea.</div>', "Portada", 1, TOTAL),
    E.carta(TEMA, E.titulo("El turno", "rótulo opcional")
            + '<ol class="pasos"><li>Primer paso.</li><li>Segundo paso.</li></ol>'
            + '<p class="nota">Aclaración chica.</p>', "Reglas", 2, TOTAL),
    E.carta(TEMA, E.titulo("Puntos")
            + '<table class="tabla"><tr><th>Jugada</th><th></th></tr><tr><td>Ejemplo</td><td class="v">10</td></tr></table>',
            "Puntos", 3, TOTAL),
]

# 3. CSS propio del juego (solo dentro del cuerpo; la cinta, el pie y el dorso son comunes)
CSS = """
.j-clave .t-t { }
"""

hojas = [E.pliego(frentes, f'{TEMA["nombre"]} · hoja 1'), E.pliego_dorsos(TEMA, len(frentes))]
# hojas.append(E.planilla(TEMA, '<table class="score">…</table>'))   # si hace falta planilla
E.guardar(E.documento(TEMA, hojas, CSS), os.path.join(AQUI, TEMA["clave"] + ".html"))
E.guardar(E.documento(TEMA, [E.sueltas(frentes + [E.dorso(TEMA)])], CSS), os.path.join(AQUI, TEMA["clave"] + "-sueltas.html"))
