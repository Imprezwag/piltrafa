#!/usr/bin/env python3
"""QR al sitio índice de Piltrafa: PNG/SVG sueltos + una hoja de prueba con 9 tarjetas póker.
    pip install segno && python generar-qr.py
La URL sale de INDICE_URL en ../estilo.py (si cambia, se regenera)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import segno
import estilo as E

q = segno.make(E.INDICE_URL, error="m")
q.save(os.path.join(AQUI, "piltrafa-qr.png"), scale=20, border=2, dark=E.TINTA, light="#FFFFFF")
q.save(os.path.join(AQUI, "piltrafa-qr.svg"), scale=10, border=2, dark=E.TINTA, light="#FFFFFF")

T = E.tema("piltrafa", "Piltrafa", 0, acento=E.TINTA)
cuerpo = (f'<div class="qr-t">{E.logotipo(20)}</div>'
          f'<div class="qr-c">{E.qr(size=40)}</div>'
          f'<p class="qr-l"><b>Escaneá y elegí qué tenés a mano</b><br>reglas y material para imprimir</p>'
          f'<p class="qr-u">{E.INDICE_TEXTO}</p>')
carta = E.carta(T, cuerpo, rotulo="Índice", pie_texto="Más juegos y reglas")
css = """
.j-piltrafa .cuerpo { align-items: center; text-align: center; justify-content: space-between; }
.qr-t svg { height: 13mm; width: auto; } .qr-c { padding: 1mm; background: #fff; }
.qr-l { font-size: 7.5pt; margin: 0; line-height: 1.3; } .qr-u { font: 700 7pt 'Archivo Narrow'; letter-spacing: .04em; margin: 0; }
"""
html = E.documento(T, [E.pliego([carta] * 9, "Tarjeta del índice (QR)"), E.pliego_dorsos(T, 9)], css_extra=css,
                   titulo_doc="Tarjeta QR del índice")
print(E.guardar(html, os.path.join(AQUI, "piltrafa-qr-tarjetas.html")))

# Imprenta: la tarjeta del índice con sangrado 3 mm (carta a carta + pliego A3 de 16)
print(E.exportar_imprenta(T, [carta], E.dorso(T, sangrado=True), css, os.path.join(AQUI, "imprenta"),
                          "piltrafa-qr-imprenta", titulo="Tarjeta QR del índice · Piltrafa"))
