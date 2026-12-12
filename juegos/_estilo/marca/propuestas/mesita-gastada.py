# Propuestas: la mesita "usada, no rota" + variantes por juego. Uso: python3 mesita-gastada.py
import os, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
T, P = "#1F1A17", "#F3ECDF"

def carta(t=T, p=P, doblez=True, pliegue=True, muesca=False):
    if doblez:
        body = (f'<path d="M8,6 H18.2 L23,10.8 V29 a3,3 0 0 1 -3,3 H8 a3,3 0 0 1 -3,-3 V9 a3,3 0 0 1 3,-3 Z" fill="{p}" stroke="{t}" stroke-width="2.6" stroke-linejoin="round"/>'
                f'<path d="M18.2,6 V10.8 H23 Z" fill="{t}" stroke="{t}" stroke-width="1.6" stroke-linejoin="round"/>')
    else:
        body = f'<rect x="5" y="6" width="18" height="26" rx="3" fill="{p}" stroke="{t}" stroke-width="2.6"/>'
    if muesca:
        body += f'<path d="M3.6,19 l2.6,1.2 -2.6,1.4" fill="{p}" stroke="{p}" stroke-width="1.4"/>'
    raya = f'<path d="M7.5,11 h4" stroke="{t}" stroke-width="2.2" stroke-linecap="round"/>'
    pl = f'<path d="M8,26 L17,21.8" stroke="{t}" stroke-width=".8" stroke-dasharray="1.6 1.6" stroke-linecap="round"/>' if pliegue else ""
    return f'<g transform="rotate(-11 15 19)">{body}{raya}{pl}</g>'

def dado(t=T, p=P, gastado=True):
    if gastado:
        cuerpo = (f'<path d="M21.5,16 H30.5 a4.5,4.5 0 0 1 4.5,4.5 V26.6 L31.6,28.2 L30.6,34 H21.5 a4.5,4.5 0 0 1 -4.5,-4.5 V20.5 a4.5,4.5 0 0 1 4.5,-4.5 Z" '
                  f'fill="{t}" stroke="{p}" stroke-width="1.6" stroke-linejoin="round"/>')
        pips = (f'<circle cx="21.6" cy="20.6" r="1.9" fill="{p}"/><circle cx="26" cy="25" r="1.9" fill="{p}"/>'
                f'<circle cx="30.4" cy="29.4" r="1.45" fill="none" stroke="{p}" stroke-width=".95"/>'
                f'<path d="M19.8,28.6 l2,-1" stroke="{p}" stroke-width=".7" stroke-linecap="round"/>')
    else:
        cuerpo = f'<rect x="17" y="16" width="18" height="18" rx="4.5" fill="{t}" stroke="{p}" stroke-width="1.6"/>'
        pips = "".join(f'<circle cx="{x}" cy="{y}" r="1.9" fill="{p}"/>' for x, y in ((21.6, 20.6), (26, 25), (30.4, 29.4)))
    return f'<g transform="rotate(9 26 25)">{cuerpo}{pips}</g>'

def cinta_scotch(t=T, p=P):
    return (f'<g transform="rotate(-38 7 30)"><path d="M1,27.6 h12 l-.8,1.1 .8,1.1 -.8,1.1 .8,1.1 -.8,1.1 h-12 l.8,-1.1 -.8,-1.1 .8,-1.1 -.8,-1.1 .8,-1.1 Z" '
            f'fill="{p}" stroke="{t}" stroke-width="1" stroke-linejoin="round"/>'
            f'<path d="M3.5,29.2 h6.5 M3.5,31.3 h4.5" stroke="{t}" stroke-width=".5" stroke-dasharray="1 1"/></g>')

def zzz(t=T):
    z = lambda x, y, s, w: f'<path d="M{x},{y} h{s} l-{s},{s} h{s}" fill="none" stroke="{t}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return z(25.5, 6.5, 3.2, 1.6) + z(30.5, 1.2, 4.2, 1.9) + z(36.2, -4.8, 5.2, 2.1)

def mancha(t=T):
    return f'<circle cx="9.5" cy="27" r="8" fill="none" stroke="{t}" stroke-width="1.2" stroke-dasharray="10 1.6 5 2.4 7 1.2"/>'

def ficha(t=T, p=P):
    return (f'<g><circle cx="35" cy="9" r="6" fill="{p}" stroke="{t}" stroke-width="2"/>'
            f'<circle cx="35" cy="9" r="4.1" fill="none" stroke="{t}" stroke-width="1.6" stroke-dasharray="2.1 1.7"/>'
            f'<circle cx="35" cy="9" r="1.6" fill="{t}"/></g>')

def svg(*capas, vb="-3 -7 48 46"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{"".join(capas)}</svg>'

PROPS = [
    ("Actual", "nueva, sin uso", svg(carta(doblez=False, pliegue=False), dado(gastado=False))),
    ("A · Usada", "esquina doblada, pliegue, dado con una esquina saltada y un punto despintado", svg(carta(), dado())),
    ("B · Remendada", "A + una cinta scotch: se recompone y se comparte", svg(carta(), cinta_scotch(), dado())),
    ("C · Muy jugada", "B + muesca en el borde de la carta", svg(carta(muesca=True), cinta_scotch(), dado())),
]
JUEGOS = [
    ("Dash", "ZzZ: no te acordás qué carta tenías", svg(carta(), dado(), zzz()), "#1C2233"),
    ("Dados de Taberna", "aro de vaso sobre la carta", svg(carta(), mancha(), dado()), "#7A2E1F"),
    ("Póker", "una ficha apoyada", svg(carta(), dado(), ficha()), "#1E5A43"),
]

def celda(nombre, nota, s, fondo=P, tinta=T):
    s2 = s.replace(T, "@T@").replace(P, "@P@").replace("@T@", tinta).replace("@P@", fondo)
    return (f'<div class="c"><div class="v" style="background:{fondo}">{s2.replace("<svg ", "<svg class=g ")}</div>'
            f'<div class="tam" style="background:{fondo}">{s2.replace("<svg ", "<svg class=m ")}{s2.replace("<svg ", "<svg class=s ")}{s2.replace("<svg ", "<svg class=xs ")}</div>'
            f'<b>{nombre}</b><span>{nota}</span></div>')

html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
 + open(os.path.join(AQUI, "..", "..", "fuentes", "sello.css")).read() +
 '@page{size:A4 landscape;margin:0} *{margin:0;box-sizing:border-box} body{width:297mm;height:210mm;padding:12mm 14mm;background:#fff;font:9pt/1.35 "Archivo Narrow";color:#1F1A17;-webkit-print-color-adjust:exact}'
 'h1{font:800 22pt Fraunces;margin-bottom:1mm} h2{font:700 8pt "Archivo Narrow";letter-spacing:.18em;text-transform:uppercase;border-bottom:.3mm solid #1F1A17;padding-bottom:1mm;margin:4mm 0 3mm}'
 '.f{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm} .f3{grid-template-columns:repeat(4,1fr)}'
 '.c{display:flex;flex-direction:column;gap:1mm} .v{height:42mm;border-radius:2mm;display:flex;align-items:center;justify-content:center}'
 '.g{width:38mm;height:36mm} .tam{display:flex;align-items:flex-end;gap:4mm;padding:2mm 3mm;border-radius:1.5mm} .m{width:12mm} .s{width:6mm} .xs{width:3.4mm}'
 '.c span{color:#6B625A;font-size:8pt}'
 '</style></head><body><h1>La mesita, usada pero no rota</h1>'
 '<div style="color:#6B625A">Propuestas para Santi · abajo de cada una, la misma marca a 12, 6 y 3,4 mm (el tamaño de la cinta de las tarjetas).</div>'
 '<h2>Grado de uso</h2><div class="f">' + "".join(celda(*p) for p in PROPS) + '</div>'
 '<h2>Intervenida por juego (sobre la A)</h2><div class="f f3">'
 + "".join(celda(n, nota, s, fondo=ac, tinta=P) for n, nota, s, ac in JUEGOS)
 + celda("Dash en papel", "la variante también funciona en positivo", JUEGOS[0][2]) + '</div></body></html>')
out = os.path.join(AQUI, "mesita-gastada.html")
open(out, "w").write(html)
subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={out[:-5]}.pdf", "file://" + out],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run(["pdftoppm", "-r", "110", "-png", "-singlefile", out[:-5] + ".pdf", out[:-5]])
print("ok")
