"""Arma los STL finales de la caja anotador y del dadito clic, y las vistas previas.

Requiere: openscad (2021+), python con trimesh + manifold3d, xvfb-run para las vistas.
Uso: python3 armar.py      (desde esta carpeta)

Por qué Python: OpenSCAD 2021 (CGAL) falla al restar/unir el logo Piltrafa,
así que OpenSCAD exporta las piezas por separado y acá se combinan con manifold3d.
"""
import os, subprocess, tempfile
import trimesh

AQUI = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(AQUI, '..', 'stl')
VIS = os.path.join(AQUI, '..', 'vistas')
TMP = tempfile.mkdtemp()
os.makedirs(STL, exist_ok=True); os.makedirs(VIS, exist_ok=True)


def scad(archivo, salida, **defs):
    args = ['openscad', '-q', '-o', salida]
    for k, v in defs.items():
        args += ['-D', f'{k}="{v}"']
    subprocess.run(args + [os.path.join(AQUI, archivo)], check=True, cwd=AQUI)
    return salida


def cargar(p):
    m = trimesh.load(p, force='mesh'); m.merge_vertices(); return m


def extruir_svg(svg, z0, alto):
    """SVG 2D exportado por OpenSCAD -> sólido extruido (shapely + trimesh, regla par-impar)."""
    import re
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    txt = open(svg).read()
    polys = []
    for d in re.findall(r'<path d="([^"]+)"', txt):
        g = None
        for sub in re.findall(r'M([^Mz]+)z', d):
            pts = [tuple(map(float, p.split(','))) for p in re.findall(r'-?[\d.e-]+,-?[\d.e-]+', sub)]
            p = Polygon([(x, -y) for x, y in pts]).buffer(0)   # SVG y hacia abajo
            g = p if g is None else g.symmetric_difference(p)
        if g is not None: polys.append(g)
    geo = unary_union(polys)
    partes = [trimesh.creation.extrude_polygon(p, alto) for p in getattr(geo, 'geoms', [geo]) if p.area > 0.01]
    m = trimesh.boolean.union(partes, engine='manifold') if len(partes) > 1 else partes[0]; m.apply_translation([0, 0, z0]); return m


def guardar(m, nombre):
    assert m.is_watertight, nombre
    m.export(os.path.join(STL, nombre)); print('  ', nombre, [round(x, 1) for x in m.extents])


subprocess.run(['python3', os.path.join(AQUI, 'qr_a_scad.py'), os.path.join(AQUI, 'qr_indice.scad')], check=True)

for modelo in ['completa', 'bolsillo']:
    print(modelo)
    t = lambda p: scad('caja-anotador.scad', os.path.join(TMP, f'{modelo}-{p}.stl'), modelo=modelo, parte=p)
    caja = cargar(t('caja'))
    if modelo == 'bolsillo':
        caja = trimesh.boolean.difference([caja, extruir_svg(scad('caja-anotador.scad', os.path.join(TMP, 'g.svg'), modelo=modelo, parte='caja_grabado_2d'), -1, 1.6)], engine='manifold')
    guardar(caja, f'{modelo}-caja.stl')
    tapa = cargar(t('tapa'))
    rel = extruir_svg(scad('caja-anotador.scad', os.path.join(TMP, 'r.svg'), modelo=modelo, parte='tapa_relieve_2d'), 3.99, 0.61)
    guardar(tapa, f'{modelo}-tapa-base.stl')        # para impresoras multicolor (color 1)
    guardar(rel, f'{modelo}-tapa-relieve.stl')      # color 2, mismo origen
    guardar(trimesh.boolean.union([tapa, rel], engine='manifold'), f'{modelo}-tapa.stl')  # una pieza (cambio de color por capa)

guardar(cargar(scad('caja-anotador.scad', os.path.join(TMP, 'fichas.stl'), parte='fichas')), 'fichas-x6.stl')
guardar(cargar(scad('dadito-clic.scad', os.path.join(TMP, 'dc.stl'), parte='cuerpo')), 'dadito-cuerpo.stl')
guardar(cargar(scad('dadito-clic.scad', os.path.join(TMP, 'dt.stl'), parte='tecla')), 'dadito-tecla.stl')

# ---- Vistas previas (modo preview de OpenSCAD, no necesita CGAL) ----
def vista(archivo, png, cam, **defs):
    args = ['xvfb-run', '-a', 'openscad', '-q', '-o', os.path.join(VIS, png), '--imgsize=1600,1100',
            '--colorscheme=Tomorrow', '--projection=p', f'--camera={cam}']
    for k, v in defs.items():
        args += ['-D', f'{k}="{v}"']
    subprocess.run(args + [os.path.join(AQUI, archivo)], check=True, cwd=AQUI)
    print('  vista', png)

vista('caja-anotador.scad', 'completa-armada.png', '68,52,10,52,0,25,300', modelo='completa', parte='armada')
vista('caja-anotador.scad', 'completa-arriba.png', '68,52,0,0,0,0,330', modelo='completa', parte='armada')
vista('caja-anotador.scad', 'completa-caja-abierta.png', '68,52,0,55,0,210,290', modelo='completa', parte='caja')
vista('caja-anotador.scad', 'bolsillo-armada.png', '35,52,10,52,0,25,230', modelo='bolsillo', parte='armada')
vista('dadito-clic.scad', 'dadito-armado.png', '12.5,12.5,12.5,60,0,35,95', parte='armado')
vista('dadito-clic.scad', 'dadito-cuerpo.png', '12.5,12.5,12.5,40,0,30,95', parte='cuerpo')
vista('dadito-clic.scad', 'dadito-tecla.png', '10,10,3,180,0,0,60', parte='tecla')
vista('dadito-clic.scad', 'dadito-qr.png', '12.5,12.5,0,180,0,0,60', parte='cuerpo')
