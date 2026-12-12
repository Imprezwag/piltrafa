# -*- coding: utf-8 -*-
# Pliego de muestra del estilo editorial, aplicado a Dados de Taberna y a Dash.
# Uso: python3 generar-muestra.py   (deja muestra.html/.pdf y muestra-sueltas.html/.pdf al lado)
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
import estilo as E

# ======================================================================= temas
TAB = E.tema("taberna", "Dados de Taberna", 1, acento="#7A2E1F", acento2="#C9952B",
             fondo="#F1E4C6", tinta="#3B2614",
             fuente_titulo="'Cinzel', serif", fuente_texto="'EB Garamond', serif",
             fuentes=["taberna"], tono="medieval, pergamino, vino y oro")
# Tokens tomados de los imprimibles de Dash (juegos/dash/imprimibles/generar.py)
DASH = E.tema("dash", "Dash", 2, acento="#1C2233", acento2="#E0503A", fondo="#F6F0E4", tinta="#1C2233",
              fuente_titulo="'Fraunces', serif", fuente_texto="'Inter', sans-serif",
              fuentes=["inter"], tono="noche y coral, gráfico, memoria")

# ======================================================================= Dados de Taberna
def t_dados(caras, s=5):
    return '<span class="dados">' + "".join(E.dado(c, s, punto=TAB["tinta"]) for c in caras) + "</span>"

TT = 18
tab = []
tab.append(E.carta(TAB,
    '<div class="tb-port"><div class="t-sub">Juego de dados</div><div class="tb-tt">Dados<br>de Taberna</div>'
    + t_dados([1, 5, 1, 5, 1, 5], 5.2) + '</div>'
    + E.ficha([("jugadores", "2 o más"), ("duracion", "15–40 min"), ("dado", "6 d6 por jugador"), ("lapiz", "Papel y lápiz")])
    + '<div class="caja">Gana quien primero llega a la meta: <b>1.500</b>, <b>2.000</b> o <b>4.000</b>.</div>' + E.indice(TAB, 12),
    "Portada", 1, TT, "tb"))
tab.append(E.carta(TAB, E.titulo("El turno") +
    '<ol class="pasos"><li><b>Tirá los 6 dados.</b></li>'
    '<li><b>Apartá</b> al menos una jugada que puntúe: va al <i>pozo del turno</i>.</li>'
    '<li><b>Plantate</b> y anotá el pozo, <b>o arriesgá</b> y tirá lo que queda.</li>'
    '<li><b>Dados calientes:</b> si apartaste los 6, seguís con los 6.</li>'
    '<li><b>Fallo:</b> tirada sin puntos = perdés el pozo del turno.</li></ol>', "Reglas", 2, TT, "tb"))
tab.append(E.carta(TAB, E.titulo("Dados sueltos") +
    '<table class="tabla">'
    f'<tr><td>{E.dado(1, 6.4, punto=TAB["tinta"])}</td><td>Cada 1</td><td class="v">100</td></tr>'
    f'<tr><td>{E.dado(5, 6.4, punto=TAB["tinta"])}</td><td>Cada 5</td><td class="v">50</td></tr>'
    f'<tr><td>{t_dados([2, 3, 4, 6], 4.2)}</td><td>Sueltos</td><td class="v">0</td></tr></table>'
    '<div class="caja"><b>Regla de oro.</b> Toda jugada sale servida en una misma tirada.</div>', "Puntos", 3, TT, "tb"))
filas = ""
for f, b in zip(range(1, 7), [1000, 200, 300, 400, 500, 600]):
    fm = lambda n: f"{n:,}".replace(",", ".")
    filas += f'<tr{" class=hl" if f == 1 else ""}><td>{E.dado(f, 4.4, punto=TAB["tinta"])}</td>' + "".join(f"<td>{fm(b * k)}</td>" for k in (1, 2, 4, 8)) + "</tr>"
tab.append(E.carta(TAB, E.titulo("Tríos y más", "iguales en la misma tirada") +
    f'<table class="tabla tb-grid"><tr><th></th><th>×3</th><th>×4</th><th>×5</th><th>×6</th></tr>{filas}</table>'
    '<p class="nota">Cada dado igual extra duplica.</p>', "Puntos", 4, TT, "tb"))
tab.append(E.carta(TAB, E.titulo("Escaleras", "en una sola tirada") +
    '<table class="tabla">'
    f'<tr><th>Menor</th><td>{t_dados([1,2,3,4,5],4.2)}</td><td class="v">500</td></tr>'
    f'<tr><th>Mayor</th><td>{t_dados([2,3,4,5,6],4.2)}</td><td class="v">750</td></tr>'
    f'<tr><th>Completa</th><td>{t_dados([1,2,3,4,5,6],3.6)}</td><td class="v">1.500</td></tr></table>'
    '<p class="nota">Siempre ascendentes: 5-6-1-2-3 no vale.</p>', "Puntos", 5, TT, "tb"))

SETS = [
    ("Cabeza de Diablo", "Set rojo", "#A3221B", "#FFF4E0", 1, "Comodín", "1 dado por tirada",
     "En cada tirada, <b>un 1</b> puede ser <b>comodín</b> para completar un trío, repetición o escalera."),
    ("Dado de la Suerte", "Set amarillo", "#E0B01F", "#3B2614", 1, "Bendición", "1 dado por tirada",
     "En cada tirada podés convertir <b>un dado</b>: un <b>2 en 1</b> o un <b>3 en 5</b>."),
    ("Santísima Trinidad", "Set magenta", "#C0257F", "#FFF4E0", 3, "Trío sagrado", "2 dados por tirada",
     "En cada tirada, <b>hasta dos dados</b> pueden pasar a <b>3</b> para armar un trío."),
    ("Dado Maldito", "Set negro", "#222222", "#F3ECDF", 6, "Hándicap", "obligatorio",
     "Afecta a <b>todos tus dados</b>: cada 6 cuenta como <b>2</b>. Para darle ventaja a quien empieza."),
]
for i, (nm, col, fill, pip, cara, tag, uso, fx) in enumerate(SETS):
    tab.append(E.carta(TAB,
        f'<div class="tb-set"><div>{E.dado(cara, 14, relleno=fill, punto=pip, borde="#2A1A0C")}</div>'
        f'<div><div class="t-t">{nm}</div><div class="t-sub">{col} · {tag}</div></div></div>'
        f'<p>{fx}</p><div class="caja">{E.icono("dado", 3.4)} Uso: <b>{uso}</b></div>'
        '<p class="nota">Girá el dado a su cara nueva antes de apartar.</p>',
        "Set trucado", 10 + i, TT, "tb tb-s", pie_texto="Dados de Taberna · sets"))
tab = tab[:9]

# ======================================================================= Dash
TD = 9
def naipe(txt, s=9, color=None, boca_abajo=False, girado=0):
    color = color or DASH["acento"]
    if boca_abajo:
        dentro = (f'<rect x="3" y="3" width="34" height="50" rx="4" fill="{color}"/>'
                  f'<path d="M3 15h34M3 28h34M3 41h34M14 3v50M26 3v50" stroke="#fff" stroke-opacity=".18" stroke-width="5"/>')
    else:
        dentro = (f'<rect x="3" y="3" width="34" height="50" rx="4" fill="#fff" stroke="{color}" stroke-width="2.4"/>'
                  f'<text x="20" y="31" text-anchor="middle" dominant-baseline="central" font-family="Fraunces" font-weight="900" font-size="22" fill="{color}">{txt}</text>')
    return (f'<svg class="naipe" style="width:{s}mm;height:{s*1.4}mm;transform:rotate({girado}deg)" viewBox="0 0 40 56">{dentro}</svg>')

dash = []
dash.append(E.carta(DASH,
    '<div class="ds-port"><div class="ds-tt">Dash!</div><div class="t-sub">memoria y descarte</div>'
    f'<div class="ds-mesa">{naipe("",8.4,boca_abajo=True,girado=-4)}{naipe("",8.4,boca_abajo=True,girado=3)}'
    f'{naipe("?",8.4,DASH["acento2"],girado=-2)}{naipe("?",8.4,DASH["acento2"],girado=4)}</div></div>'
    + E.ficha([("jugadores", "2 a 6"), ("duracion", "20–45 min"), ("naipes", "Española 50"), ("lapiz", "Papel y lápiz")])
    + '<div class="caja">Cuatro cartas, conocés dos. Gana la <b>suma más baja</b>.</div>' + E.indice(DASH, 12), "Portada", 1, TD, "ds"))
dash.append(E.carta(DASH, E.titulo("Tu turno", "hacé una sola cosa") +
    '<ol class="pasos"><li><b>Robá del mazo</b>, mirala y cambiala por una tuya, o tirala al pozo (si es especial, usás su poder).</li>'
    '<li><b>Tomá la del pozo</b> y cambiala sí o sí por una tuya.</li>'
    '<li><b>Cantá “¡Dash!”</b> si creés que sumás 6 o menos.</li></ol>'
    '<p class="nota">No se tocan ni se reacomodan las cartas.</p>', "Reglas", 2, TD, "ds"))
dash.append(E.carta(DASH, E.titulo("Cortar", "fuera de turno") +
    '<p>Si arriba del pozo hay una carta con el <b>mismo número</b> que una tuya, tirala encima aunque no sea tu turno.</p>'
    f'<div class="caja">{E.icono("castigo", 3.6)} Si te equivocás: la devolvés y robás <b>2 cartas</b> de castigo.</div>'
    '<table class="tabla"><tr><th>Falta</th><th></th><th style="text-align:right">Castigo</th></tr>'
    '<tr><td colspan=2>Mirar de más</td><td class="v">+1</td></tr><tr><td colspan=2>Cortar mal</td><td class="v">+2</td></tr>'
    '<tr><td colspan=2>Tocar o reacomodar</td><td class="v">+1</td></tr></table>', "Reglas", 3, TD, "ds"))
dash.append(E.carta(DASH, E.titulo("¡Dash!", "y los puntos") +
    '<table class="tabla"><tr><th>Suma del que canta</th><th style="text-align:right">Resultado</th></tr>'
    '<tr class="hl"><td>0 a 5</td><td class="v">−10</td></tr><tr><td>Exactamente 6</td><td class="v">0</td></tr>'
    '<tr><td>7 a 10</td><td class="v">+10</td></tr><tr><td>Más de 10</td><td class="v">+20</td></tr></table>'
    '<p>Los demás juegan un turno más y suman sus cartas. Comodín = 0; el resto, su número.</p>'
    '<p class="nota">Partida a 80 (o 40 rápida). Gana quien tenga menos.</p>', "Puntos", 4, TD, "ds"))
PODERES = [("7", "DJ", "mezclar", "Mezclá las cartas de otro jugador y dejáselas en su lugar."),
           ("9", "Pescador", "anzuelo", "Robá una carta y sumala a las tuyas <b>sin mirarla</b>."),
           ("Sota", "Científico", "mirar", "Mirá <b>una de tus</b> cartas."),
           ("Caballo", "Detective", "espiar", "Mirá <b>una carta de otro</b> jugador."),
           ("Rey", "Ladrón", "cambiar", "Cambiá una tuya por una de otro, <b>sin mirarlas</b>.")]
for i, (n, nm, ic, fx) in enumerate(PODERES):
    dash.append(E.carta(DASH,
        f'<div class="ds-pod"><div class="ds-num">{n}</div><div class="ds-ic">{E.icono(ic, 15, trazo=1.5)}</div></div>'
        f'<div class="t-t">{nm}</div><p>{fx}</p>'
        '<p class="nota">Solo si viene del mazo y la tirás en tu turno. Ni en el primer ni en el último turno.</p>',
        "Poder", 5 + i, TD, "ds ds-p"))

# ======================================================================= hoja guía
def muestra_color(c, nombre, clara=False):
    return f'<div class="sw"><div class="sw-c" style="background:{c};{"border:.2mm solid #ccc" if clara else ""}"></div><b>{nombre}</b><span>{c}</span></div>'

def deriv(t):
    return (f'<div class="dv"><div class="dv-n">Nº {t["numero"]:02d} · {t["nombre"]}</div><div class="dv-r">'
            + muestra_color(t["acento"], "acento") + muestra_color(t["acento2"], "acento 2")
            + muestra_color(t["fondo"], "fondo", True) + muestra_color(t["suave"], "suave") + muestra_color(t["oscuro"], "oscuro")
            + muestra_color(t["tinta"], "tinta") + '</div></div>')

NOMBRES = [("Piltrafa", "juegos de mesa caseros"), ("Piltrafa", "juegos de mesa"), ("Piltrafa", "editorial de juegos")]
guia = ('<section class="hoja guia"><div class="g-in">'
    '<div class="g-k">Identidad editorial · v0.1 · borrador para elegir</div>'
    '<div class="g-h">Un sello común, un tono por juego</div>'
    '<div class="g-2"><div><div class="g-s">1 · Nombre y marca (bajadas posibles)</div><div class="g-logos">'
    + "".join(f'<div class="g-logo">{E.logotipo(19, nombre=n, bajada=b)}</div>' for n, b in NOMBRES) +
    '</div></div><div><div class="g-s">Sello (dorsos, planillas)</div><div class="g-sellos">'
    + E.sello(30, uid="g1") + E.sello(30, E.PAPEL, E.TINTA, uid="g2") + E.sello(19, uid="g3") + E.marca(9) + E.marca(5) +
    '</div></div></div>'
    '<div class="g-s">2 · Paleta base (fija) y cómo deriva cada juego</div><div class="g-pal">'
    + muestra_color(E.PAPEL, "papel", True) + muestra_color(E.TINTA, "tinta") + muestra_color(E.GRAFITO, "grafito")
    + muestra_color(E.LINEA, "línea") +
    '</div><p class="g-p">Cada juego elige <b>un acento</b> (y opcionalmente fondo, tinta y acento 2). Fondo, suave y oscuro se derivan solos: '
    'fondo = papel + 6 % de acento · suave = fondo + 14 % · oscuro = acento + 35 % de tinta. El texto sobre el acento se elige por contraste.</p>'
    + deriv(TAB) + deriv(DASH) +
    '<div class="g-2"><div><div class="g-s">3 · Tipografía</div>'
    '<div class="g-ty"><span style="font:800 17pt Fraunces">Fraunces</span><small>Marca. Solo el nombre del sello.</small></div>'
    '<div class="g-ty"><span style="font:600 13pt \'Archivo Narrow\';letter-spacing:.12em;text-transform:uppercase">Archivo Narrow</span><small>Voz de la editorial: cinta, pie, ficha, tablas, números. Fija en todos los juegos.</small></div>'
    '<div class="g-ty"><span style="font:700 14pt Cinzel">Cinzel</span> <span style="font:400 12pt \'EB Garamond\'">+ EB Garamond</span><small>Títulos y texto de Dados de Taberna.</small></div>'
    '<div class="g-ty"><span style="font:900 15pt Fraunces">Fraunces</span> <span style="font:400 11pt Inter">+ Inter</span><small>Títulos y texto de Dash.</small></div>'
    '</div><div><div class="g-s">4 · Iconografía (24 × 24, trazo 1,7)</div><div class="g-icos">'
    + "".join(f'<div>{E.icono(n, 6.5)}<span>{n}</span></div>' for n in E.ICONOS) +
    '</div></div></div>'
    '<div class="g-s">5 · Retícula de la tarjeta (póker 63 × 88 mm)</div><div class="g-ret">'
    '<div class="g-esq"><div class="e-c">cinta · 5 mm<br><small>marca · sello · Nº · tipo</small></div><div class="e-b">cuerpo<br><small>márgenes 3,5 mm<br>título · contenido · nota</small></div><div class="e-p">pie · 5 mm<br><small>juego · n/total</small></div></div>'
    '<ul class="g-ul"><li><b>Frente:</b> la cinta del color del juego con la marca, el sello y el número de colección es lo que hace reconocible a la editorial. Dentro del cuerpo, cada juego tiene libertad.</li>'
    '<li><b>Dorso común:</b> mantel a cuadros del acento + sello + nombre y Nº. Borde blanco de 3 mm para que no se note el desfasaje del doble faz. Versión <i>ahorro</i> en línea.</li>'
    '<li><b>Tarjeta de reglas:</b> título + pasos numerados en círculos del acento + caja suave para la regla clave.</li>'
    '<li><b>Planilla:</b> única hoja A4 permitida. Cabecera con sello, Nº y nombre del juego.</li>'
    '<li><b>Mínimos:</b> texto 7 pt, notas 6,5 pt, rótulos 5,4 pt. Contraste del acento con papel ≥ 4,5.</li></ul></div>'
    '</div></section>')

# ======================================================================= planilla Dash
cols = 6
cuerpo_pl = ('<div class="pl-meta"><span>Partida a ☐ 80 ☐ 40</span><span>Prenda: ____________________</span><span>Fecha: __________</span></div>'
    '<table class="score"><tr><th class="r">Mano</th>' + "".join('<th>Jugador</th>' for _ in range(cols)) + '</tr>'
    + "".join(f'<tr><td class="r">{r}</td>' + '<td></td>' * cols + '</tr>' for r in range(1, 20))
    + '<tr class="tot"><td class="r">Total</td>' + '<td></td>' * cols + '</tr></table>'
    '<p class="pl-n">Anotá el acumulado de cada uno al final de la mano. Marcá con un círculo quién cantó “¡Dash!”: 0–5 = −10 · 6 = 0 · 7–10 = +10 · más de 10 = +20.</p>')

CSS_J = """
/* --- guía --- */
.guia .g-in { position:absolute; inset:12mm 14mm; display:flex; flex-direction:column; gap:3.2mm; font:9pt/1.35 'Archivo Narrow'; color:#1F1A17; }
.g-k { font:600 7pt 'Archivo Narrow'; letter-spacing:.2em; text-transform:uppercase; color:#6B625A; }
.g-h { font:800 22pt/1.05 Fraunces; }
.g-s { font:700 7.4pt 'Archivo Narrow'; letter-spacing:.16em; text-transform:uppercase; border-bottom:.3mm solid #1F1A17; padding-bottom:1mm; margin:1.5mm 0 2mm; }
.g-2 { display:grid; grid-template-columns:1.1fr 1fr; gap:7mm; }
.g-logos { display:flex; flex-direction:column; gap:3mm; }
.g-sellos { display:flex; align-items:center; gap:3mm; flex-wrap:wrap; }
.g-pal, .dv-r { display:flex; gap:2.5mm; flex-wrap:wrap; }
.sw { display:flex; flex-direction:column; font-size:7pt; width:21mm; }
.sw-c { height:8mm; border-radius:1.4mm; margin-bottom:.8mm; }
.sw span { color:#6B625A; font-size:6.4pt; }
.g-p { font-size:8.2pt; }
.dv { display:flex; align-items:center; gap:3mm; }
.dv-n { width:30mm; font-weight:700; font-size:8pt; }
.dv .sw { width:17mm; } .dv .sw-c { height:5.5mm; }
.g-ty { margin-bottom:1.6mm; } .g-ty small { display:block; color:#6B625A; font-size:7.4pt; }
.g-icos { display:grid; grid-template-columns:repeat(6,1fr); gap:2mm 1mm; }
.g-icos div { display:flex; flex-direction:column; align-items:center; font-size:6.2pt; color:#6B625A; }
.g-icos .ico { color:#1F1A17; }
.g-ret { display:flex; gap:6mm; align-items:flex-start; }
.g-esq { flex:none; width:31.5mm; height:44mm; border:.3mm solid #1F1A17; display:flex; flex-direction:column; font-size:7pt; text-align:center; }
.g-esq small { font-size:5.8pt; color:#6B625A; }
.e-c { flex:0 0 7mm; background:#1C2233; color:#fff; display:flex; flex-direction:column; justify-content:center; }
.e-c small { color:#dfe3ff; }
.e-b { flex:1; display:flex; flex-direction:column; justify-content:center; border:.2mm dashed #999; margin:1.75mm; }
.e-p { flex:0 0 6mm; border-top:.2mm solid #1F1A17; margin:0 1.75mm; display:flex; flex-direction:column; justify-content:center; }
.g-ul { font-size:8pt; padding-left:4mm; display:flex; flex-direction:column; gap:1.2mm; }

/* --- Dados de Taberna: tono pergamino --- */
.j-taberna.frente { background: radial-gradient(ellipse at 50% 40%, #F6ECD4 0%, #EBDBB6 100%); }
.j-taberna .cinta { background: var(--acento); }
.j-taberna .t-t { font-variant: small-caps; letter-spacing:.02em; }
.j-taberna .cuerpo { font-size:9pt; }
.tb-port { text-align:center; display:flex; flex-direction:column; align-items:center; gap:1.4mm; padding-top:2mm; }
.tb-tt { font:700 17pt/1.02 Cinzel; color:var(--oscuro); }
.j-taberna .ficha { font-size:6.4pt; }
.tb-grid td, .tb-grid th { text-align:center !important; font-size:7.4pt; padding:.55mm .3mm; }
.tb-set { display:flex; align-items:center; gap:2.4mm; }
.tb-set .t-t { font-size:11pt; }
.caja .ico { float:left; margin:0 1.4mm 0 0; color:var(--acento); }
.j-taberna .tabla th { font-size:5.4pt; }

/* --- Dash: tono nocturno, gráfico --- */
.j-dash .t-t { font-weight:900; font-size:14pt; letter-spacing:-.01em; }
.j-dash .cuerpo { font-size:8pt; } .j-dash .t-sub { color:var(--acento2); }
.j-dash .pasos li::before { background:var(--acento2); }
.ds-port { display:flex; flex-direction:column; align-items:center; gap:1mm; padding-top:1mm; }
.ds-tt { font:900 32pt/1 Fraunces; color:var(--acento); letter-spacing:-.03em; }
.ds-tt::after { content:''; display:block; height:1.2mm; background:var(--acento2); margin-top:.4mm; border-radius:1mm; }
.ds-mesa { display:grid; grid-template-columns:auto auto; gap:1.2mm 1.6mm; margin-top:1.6mm; }
.ds-pod { display:flex; justify-content:space-between; align-items:flex-start; background:var(--acento); color:var(--sobre); margin:-3mm -3.5mm 0; padding:2.6mm 3.5mm 3mm; }
.ds-num { font:900 22pt/1 Fraunces; color:var(--acento2); }
.ds-ic .ico { color:#fff; }
.ds-p .cuerpo { gap:2mm; }

/* --- planilla --- */
.pl-meta { display:flex; justify-content:space-between; font:600 9pt 'Archivo Narrow'; }
.pl-n { font-size:8.5pt; color:#6B625A; }
"""

hojas = [guia,
         E.pliego(tab, "Muestra · Nº 01 Dados de Taberna · frentes"),
         E.pliego(dash, "Muestra · Nº 02 Dash · frentes"),
         E.pliego([E.dorso(TAB)] * 3 + [E.dorso(DASH)] * 3 + [E.dorso(TAB, True), E.dorso(DASH, True), E.dorso(E.tema("x", "Próximo juego", 3, "#2F6B4F"))],
                  "Muestra · dorsos comunes (color y ahorro)"),
         E.planilla(DASH, cuerpo_pl)]
E.guardar(E.documento([TAB, DASH], hojas, CSS_J, "Muestra de estilo"), os.path.join(AQUI, "muestra.html"))
E.guardar(E.documento([TAB, DASH], [E.sueltas(tab + dash + [E.dorso(TAB), E.dorso(DASH)])], CSS_J, "Tarjetas sueltas para Canva"),
          os.path.join(AQUI, "muestra-sueltas.html"))
print("ok")
