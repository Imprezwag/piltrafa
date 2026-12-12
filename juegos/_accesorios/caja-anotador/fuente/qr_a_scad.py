"""Genera qr_indice.scad con el QR al índice de Piltrafa para la cara del dadito.

La URL sale de juegos/_estilo/estilo.py (INDICE_URL), así cambia en un solo lugar.
Si la URL es de github.com se codifica en MAYÚSCULAS (modo alfanumérico del QR):
GitHub no distingue mayúsculas en usuario/repo y el QR queda con menos módulos,
más fáciles de imprimir. Para una URL que sí distinga (p. ej. una página propia), va tal cual.
Uso: python3 qr_a_scad.py <salida.scad>
"""
import os, sys
import segno

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '_estilo'))
from estilo import INDICE_URL  # noqa: E402

url = INDICE_URL.upper() if '://github.com/' in INDICE_URL else INDICE_URL
q = segno.make(url, error='m', micro=False)
filas = [list(r) for r in q.matrix]
n = len(filas)
celdas = [(x, n - 1 - y) for y, fila in enumerate(filas) for x, v in enumerate(fila) if v]
with open(sys.argv[1], 'w') as f:
    f.write(f'// Generado por qr_a_scad.py. URL: {url} · versión {q.version}{q.error} · {n}x{n} módulos\n')
    f.write(f'QR_URL = "{url}";\nQR_N = {n};\n')
    f.write('// módulos oscuros en una grilla de 1x1, origen abajo a la izquierda\n')
    f.write('module qr_indice() {\n  union() {\n')
    for x, y in celdas:
        f.write(f'    translate([{x},{y}]) square(1.001);\n')
    f.write('  }\n}\n')
print(url, q.version, q.error, n)
