"""Convierte el logo vertical de Piltrafa (SVG) en polígonos para OpenSCAD.

Pasa los trazos (stroke) a áreas con shapely, porque OpenSCAD solo importa rellenos.
Salida: piltrafa_logo.scad con módulos logo_marca() y logo_nombre() en mm
(1 unidad SVG = 1 mm; se escala desde la caja).
Uso: python3 logo_a_scad.py <svg vertical> <salida.scad>
"""
import re, sys
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
from shapely.geometry.polygon import orient
from svgpathtools import parse_path

src, out = sys.argv[1], sys.argv[2]
svg = open(src).read()

def rot(g, a, cx, cy):
    return affinity.rotate(g, a, origin=(cx, cy))

def rrect(x, y, w, h, r):
    return box(x + r, y + r, x + w - r, y + h - r).buffer(r, resolution=24)

# ---- Marca (coordenadas del SVG original, grupo escalado 1.7 en el vertical) ----
card = Polygon([(8,6),(18.2,6),(23,10.8),(23,29),(20,32),(8,32),(5,29),(5,9)])
card = card.buffer(0)  # contorno base
card_outline = card.exterior.buffer(1.3, join_style=1)
card_fill = card.buffer(1.3, join_style=1)  # área total ocupada por la carta (para el halo)
fold = Polygon([(18.2,6),(18.2,10.8),(23,10.8)]).buffer(0.8, join_style=1)
dash = LineString([(7.5,11),(11.5,11)]).buffer(1.1)
# línea punteada: segmentos de 1.6 cada 3.2
ln = LineString([(8,26),(17,21.8)]); segs=[]
d=0
while d < ln.length:
    a, b = ln.interpolate(d), ln.interpolate(min(d+1.6, ln.length))
    segs.append(LineString([a,b]).buffer(0.4)); d += 3.2
card_ink = unary_union([card_outline, fold, dash] + segs)
card_ink = rot(card_ink, -11, 15, 19)
card_fill = rot(card_fill, -11, 15, 19)

die = rrect(17,16,18,18,4.5)
pips = unary_union([Point(21.6,20.6).buffer(1.9,32), Point(26,25).buffer(1.9,32), Point(30.4,29.4).buffer(1.9,32)])
chip = Polygon([(28.3,23.8),(27.3,24.6),(27.6,25.3),(26.7,25.7),(26.8,26.3),(26,26.6),(25.8,27.5),(28.8,27.5)])
scratches = unary_union([LineString([(19.8,29),(22,28)]).buffer(0.3), LineString([(28.6,19.4),(31,18.5)]).buffer(0.3), LineString([(31.4,21.6),(32.6,21.15)]).buffer(0.3)])
die_ink = die.difference(pips.difference(chip)).difference(scratches)
die_ink = rot(die_ink, 9, 26, 25)
halo = rot(die.buffer(0.8), 9, 26, 25)
mark = unary_union([card_ink.difference(halo), die_ink])
mark = affinity.scale(mark, 1.7, 1.7, origin=(0,0))
mark = affinity.translate(mark, 39.8, 0)

# ---- Nombre PILTRAFA (rellenos, regla par-impar) ----
grp = re.findall(r'<g fill="#000000">(.*?)</g>', svg, flags=re.S)[0]
letters = []
for tx, ty, d in re.findall(r'<path transform="translate\(([\d.]+) ([\d.]+)\)" d="([^"]+)"', grp):
    p = parse_path(d); g = None
    for sub in p.continuous_subpaths():
        pts = []
        for seg in sub:
            n = max(4, int(seg.length() * 1.5))
            pts += [seg.point(t/n) for t in range(n)]
        poly = Polygon([(z.real, z.imag) for z in pts]).buffer(0)
        g = poly if g is None else g.symmetric_difference(poly)
    letters.append(affinity.translate(g, float(tx), float(ty)))
name = unary_union(letters)

def flip(g):  # SVG y hacia abajo -> OpenSCAD y hacia arriba
    return affinity.scale(g, 1, -1, origin=(0, 0))

def scad_polys(g):
    geoms = getattr(g, 'geoms', [g]); outp = []
    clean = []
    for pg in geoms:
        pg = pg.simplify(0.08, preserve_topology=True).buffer(0)
        clean += [q for q in getattr(pg, 'geoms', [pg]) if q.area > 0.05]
    for pg in clean:
        pg = orient(Polygon(pg.exterior, [h for h in pg.interiors if Polygon(h).area > 0.05]))
        rings = [list(pg.exterior.coords)[:-1]] + [list(r.coords)[:-1] for r in pg.interiors]
        pts, paths, i = [], [], 0
        for r in rings:
            pts += r; paths.append(list(range(i, i+len(r)))); i += len(r)
        P = ",".join(f"[{x:.3f},{y:.3f}]" for x, y in pts)
        outp.append(f"  polygon(points=[{P}], paths={paths});")
    return "\n".join(outp)

mark, name = flip(mark), flip(name)
allb = unary_union([mark, name]).bounds
with open(out, 'w') as f:
    f.write("// Generado por logo_a_scad.py desde piltrafa-vertical-una-tinta-negro.svg. No editar a mano.\n")
    f.write(f"// Caja del logo vertical (marca + nombre), unidades SVG: {allb}\n")
    f.write(f"LOGO_BOUNDS = [{allb[0]:.3f},{allb[1]:.3f},{allb[2]:.3f},{allb[3]:.3f}];\n")
    f.write("module logo_marca() {\n" + scad_polys(mark) + "\n}\n")
    f.write("module logo_nombre() {\n" + scad_polys(name) + "\n}\n")
    f.write("module logo_vertical() { offset(delta=0.05) offset(delta=-0.05) union() { logo_marca(); logo_nombre(); } }\n")
print("ok", allb)
