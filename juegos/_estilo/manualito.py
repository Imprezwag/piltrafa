# -*- coding: utf-8 -*-
"""Manualito plegable de Piltrafa: las reglas de UN juego en una tira de paneles tamaño naipe (63 × 88)
plegada en zigzag (acordeón). Cerrado queda del tamaño de una carta y se apila al lado del mazo.

Casa (A4 apaisado, sin doble faz): cada hoja trae la tira con los frentes arriba y los dorsos abajo,
dados vuelta. Se corta el rectángulo, se dobla al medio para atrás (queda de doble espesor, firme como una
cartulina) y después en zigzag por las marcas. Si la tira es larga, va en dos hojas que se unen con una
pestaña que se mete entre las dos capas de la otra tira.

Imprenta: una sola tira a doble faz, con 3 mm de sangrado (ver imprenta_manualito).

Orden de lectura: frente de izquierda a derecha (páginas 1…n), se da vuelta como una página y sigue el
dorso de izquierda a derecha (n+1…2n). Cerrado, arriba queda la tapa (pág. 1) y abajo la pág. n, que es
la contratapa con el QR. Ver GUIA.md §6d.
"""
import os, math
import estilo as E

PW, PH = 297, 210          # A4 apaisado
PESTANA = 8                # mm de la pestaña de pegado entre hojas
MAX_PANELES_HOJA = 4       # 4 × 63 = 252 mm (+ pestaña) entra en 297


# ------------------------------------------------------------------ páginas especiales
def tapa(t, bajada="manualito de reglas"):
    """Tapa: mantel a cuadros del juego, como el dorso de una carta, con el nombre bien grande."""
    return (f'<div class="carta mn-tapa j-{t["clave"]}" style="{E._vars(t)}"><div class="mt-in">'
            f'<div class="mt-sello">{E.sello(19, t["tinta"], E.PAPEL, uid="mt" + t["clave"])}</div>'
            f'<div class="mt-j">{t["nombre"]}</div><div class="mt-b">{bajada}</div>'
            f'<div class="mt-n">Nº {t["numero"]:02d}</div></div></div>')


def contratapa(t, texto="Reglas completas, variantes y más juegos", extra=""):
    """Contratapa (queda abajo con el manualito cerrado): QR grande al índice + 'seguí del otro lado'."""
    return (f'<div class="carta frente mn-ct j-{t["clave"]}" style="{E._vars(t)}">{E.cinta(t, "Contratapa")}'
            f'<div class="cuerpo"><div class="ct-qr">{E.qr(size=30)}</div>'
            f'<div class="ct-t">{texto}</div><div class="ct-u">{E.INDICE_TEXTO}</div>{extra}'
            f'<div class="ct-vuelta">dale vuelta<br>como una página ↻</div>'
            f'<div class="ct-l">{E.logotipo(13)}</div></div></div>')


def armar_paginas(t, contenido, frente=None):
    """contenido: lista de (rótulo, cuerpo_html) en orden de lectura, SIN tapa ni contratapa.
    frente: cuántas de esas páginas van del lado del frente (por defecto, las que entren).
    Devuelve la lista de páginas (HTML de tarjeta) ya numeradas, con tapa en la 1 y contratapa en la n."""
    total_cont = len(contenido)
    n = math.ceil((total_cont + 2) / 2)          # paneles
    if frente is None:
        frente = n - 2
    assert frente == n - 2, f"del lado del frente entran {n - 2} páginas de contenido"
    cont = list(contenido) + [None] * (2 * n - 2 - total_cont)
    orden = [("tapa",)] + cont[:frente] + [("contra",)] + cont[frente:]
    paginas = []
    for i, p in enumerate(orden, 1):
        if p == ("tapa",):
            paginas.append(tapa(t))
        elif p == ("contra",):
            paginas.append(contratapa(t))
        elif p is None:
            paginas.append(E.carta(t, E.titulo("Anotá acá", "tus variantes de la casa") + '<div class="mn-rayas"></div>',
                                   "Notas", i, 2 * n))
        else:
            rot, cuerpo = p
            paginas.append(E.carta(t, cuerpo, rot, i, 2 * n, clase="c-" + t["clave"]))
    return paginas


# ------------------------------------------------------------------ hojas para casa
def _tramos(n):
    """Reparte n paneles en hojas de a lo sumo 4, lo más parejo posible."""
    h = math.ceil(n / MAX_PANELES_HOJA)
    base, resto = divmod(n, h)
    out, a = [], 0
    for k in range(h):
        b = a + base + (1 if k < resto else 0)
        out.append((a, b)); a = b
    return out


def hojas_casa(t, paginas, titulo=""):
    """Hojas A4 apaisadas: fila de arriba = frentes, fila de abajo = dorsos girados 180°."""
    cw, ch = E.FORMATOS["poker"]
    P = len(paginas); n = P // 2
    tramos = _tramos(n)
    hojas = []
    for k, (a, b) in enumerate(tramos):
        m = b - a
        con_pestana = k < len(tramos) - 1
        ancho = m * cw + (PESTANA if con_pestana else 0)
        x0 = (PW - ancho) / 2; y0 = (PH - 2 * ch) / 2 - 1
        piezas = ""
        for i, j in enumerate(range(a, b)):
            x = x0 + i * cw
            piezas += f'<div class="mn-p" style="left:{x}mm;top:{y0}mm">{paginas[j]}</div>'
            piezas += f'<div class="mn-p rot" style="left:{x}mm;top:{y0 + ch}mm">{paginas[P - 1 - j]}</div>'
        if con_pestana:
            xp = x0 + m * cw
            piezas += (f'<div class="mn-pest" style="left:{xp}mm;top:{y0}mm;height:{2 * ch}mm;width:{PESTANA}mm">'
                       f'<span>pegar adentro de la tira {k + 2}</span></div>')
        if k > 0:
            piezas += (f'<div class="mn-aca" style="left:{x0 - 1}mm;top:{y0 + 4}mm;height:{2 * ch - 8}mm"></div>')
        # marcas de corte (esquinas del rectángulo) y de pliegue
        mk = ""
        xs = [x0, x0 + m * cw]
        for x in xs:
            mk += f'<i class="cm v" style="left:{x}mm;top:{y0 - 6}mm;height:4mm"></i><i class="cm v" style="left:{x}mm;top:{y0 + 2 * ch + 2}mm"></i>'
        for y in (y0, y0 + 2 * ch):
            mk += f'<i class="cm h" style="top:{y}mm;left:{x0 - 7}mm"></i><i class="cm h" style="top:{y}mm;left:{x0 + ancho + 2}mm"></i>'
        if con_pestana:
            for y in (y0, y0 + 2 * ch):
                mk += f'<i class="cm h" style="top:{y}mm;left:{x0 + ancho + 2}mm"></i>'
        # pliegue al medio (horizontal), hacia atrás
        ym = y0 + ch
        mk += (f'<i class="pl h monte" style="top:{ym}mm;left:{x0 - 9}mm"></i><i class="pl h monte" style="top:{ym}mm;left:{x0 + ancho + 2}mm"></i>'
               f'<span class="pl-l izq" style="top:{ym - 5.5}mm;left:{x0 - 16}mm">doblá al medio<br>para atrás</span>')
        # zigzag: entre paneles. El pliegue entre el panel j y j+1 (numeración global) es monte si j es par.
        for i in range(1, m + (1 if con_pestana else 0)):
            j = a + i - 1
            tipo = "monte" if j % 2 == 0 else "valle"
            x = x0 + i * cw
            mk += (f'<i class="pl v {tipo}" style="left:{x}mm;top:{y0 - 6}mm;height:5mm"></i>'
                   f'<i class="pl v {tipo}" style="left:{x}mm;top:{y0 + 2 * ch + 2}mm"></i>'
                   f'<span class="pl-t" style="left:{x}mm;top:{y0 + 2 * ch + 9.6}mm">{"para atrás" if tipo == "monte" else "para adelante"}</span>')
        partes = f" · tira {k + 1} de {len(tramos)}" if len(tramos) > 1 else ""
        pasos = '<b>1</b>Cortá <b>2</b>Doblá al medio para atrás (plasticola en barra) <b>3</b>Zigzag, el primero para atrás'
        if len(tramos) > 1:
            pasos += ' <b>4</b>Pestaña adentro de la tira siguiente'
        hojas.append(f'<section class="hoja apaisada mn-hoja">'
                     f'<div class="h-t">{E.SELLO} · {t["nombre"]} · manualito plegable{partes} · imprimir al 100 % en A4 apaisado</div>'
                     f'<div class="mn-pasos">{pasos}</div>{mk}{piezas}</section>')
    return hojas


CSS = """
@page { size: 297mm 210mm; margin: 0; }
.hoja.apaisada { width: 297mm; height: 210mm; }
.mn-hoja .h-t { top: 3.6mm; }
.mn-p { position: absolute; width: 63mm; height: 88mm; }
.mn-p.rot { transform: rotate(180deg); }
.mn-p .carta { outline: .15mm dashed rgba(0,0,0,.14); outline-offset: -.08mm; }
.mn-pasos { position: absolute; left: 0; right: 0; top: 7.6mm; white-space: nowrap; text-align: center; font: 400 6.4pt/1.3 'Archivo Narrow'; color: #6B625A; }
.mn-pasos b { display: inline-block; width: 3.4mm; height: 3.4mm; border-radius: 50%; background: #3A322C; color: #fff; text-align: center; font: 700 5.6pt/3.4mm 'Archivo Narrow'; margin: 0 .6mm 0 1.6mm; }
.pl { position: absolute; }
.pl.v { width: 0; height: 7mm; border-left: .3mm dashed #3A322C; margin-left: -.15mm; }
.pl.h { height: 0; width: 7mm; border-top: .3mm dashed #3A322C; margin-top: -.15mm; }
.pl.monte.v { border-left-style: dotted; border-left-width: .45mm; }
.pl.monte.h { border-top-style: dotted; border-top-width: .45mm; }
.pl-t { position: absolute; transform: translateX(-50%); font: 600 5pt 'Archivo Narrow'; letter-spacing: .08em; text-transform: uppercase; color: #6B625A; white-space: nowrap; }
.pl-l { position: absolute; font: 600 5pt/1.2 'Archivo Narrow'; letter-spacing: .06em; text-transform: uppercase; color: #6B625A; text-align: right; width: 14mm; }
.mn-pest { position: absolute; background: repeating-linear-gradient(45deg, #EFE9DD 0 1.2mm, #fff 1.2mm 2.4mm);
  clip-path: polygon(0 0, 100% 4mm, 100% calc(100% - 4mm), 0 100%); display: flex; align-items: center; justify-content: center;
  border-left: .2mm dashed #999; }
.mn-pest span { writing-mode: vertical-rl; font: 600 5pt 'Archivo Narrow'; letter-spacing: .1em; text-transform: uppercase; color: #6B625A; }
.mn-aca { position: absolute; width: 0; border-left: .5mm solid transparent; }

/* tapa */
.mn-tapa { padding: 0; background: var(--acento); }
.mn-tapa .mt-in { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2.2mm;
  background-image: linear-gradient(90deg, rgba(255,255,255,.13) 50%, transparent 50%), linear-gradient(rgba(255,255,255,.13) 50%, transparent 50%);
  background-size: 6mm 6mm; color: var(--sobre); text-align: center; }
.mn-tapa .mt-j { font-family: var(--f-titulo); font-weight: 800; font-size: 22pt; line-height: 1; background: var(--acento); padding: 1.4mm 3mm; border-radius: 1mm; }
.mn-tapa .mt-b { font: 600 6.4pt 'Archivo Narrow'; letter-spacing: .2em; text-transform: uppercase; background: var(--acento); padding: .5mm 2mm; }
.mn-tapa .mt-n { font: 700 6pt 'Archivo Narrow'; letter-spacing: .2em; background: var(--acento); padding: .3mm 1.6mm; }
/* contratapa */
.mn-ct .cuerpo { align-items: center; text-align: center; justify-content: center; gap: 2mm; }
.mn-ct .ct-t { font-family: var(--f-titulo); font-weight: 700; font-size: 10pt; line-height: 1.1; color: var(--oscuro); }
.mn-ct .ct-u { font: 600 6.6pt 'Archivo Narrow'; color: var(--acento); }
.mn-ct .ct-vuelta { font: 400 7.6pt/1.1 'Permanent Marker', 'Archivo Narrow'; color: #EE4026; transform: rotate(-4deg); margin: 1mm 0; }
.mn-ct .ct-l { margin-top: auto; }
.mn-ct .ct-l .lt-b { display: none; }
.mn-rayas { flex: 1; background: repeating-linear-gradient(transparent 0 5.6mm, #D9D0BF 5.6mm 5.8mm); }
"""


# ------------------------------------------------------------------ vista armada (para mostrar)
def maqueta_3d(paginas, n_vistos=None):
    """HTML con la tira a medio plegar en zigzag (CSS 3D), solo para la vista previa."""
    P = len(paginas); n = P // 2
    n_vistos = n_vistos or n
    paneles = ""
    for j in range(n_vistos):
        ang = -38 if j % 2 == 0 else 38
        paneles += f'<div class="z-p" style="--a:{ang}deg">{paginas[j]}'
    paneles += "</div>" * n_vistos
    return (f'<section class="z-vista"><div class="z-tira">{paneles}</div></section>')

CSS_3D = """
.z-vista { width: 330mm; height: 150mm; display: flex; align-items: center; justify-content: flex-start; padding-left: 20mm; perspective: 900mm; background: #E8E1D3; }
.z-tira { transform: rotateX(18deg) rotateY(28deg); transform-style: preserve-3d; }
.z-p { position: relative; width: 63mm; height: 88mm; transform-style: preserve-3d; }
.z-p .z-p { position: absolute; left: 63mm; top: 0; transform-origin: left center; transform: rotateY(var(--a)); }
.z-p > .carta { box-shadow: 0 0 0 .2mm rgba(0,0,0,.15); }
"""


# ------------------------------------------------------------------ imprenta: una tira a doble faz
def imprenta_manualito(t, paginas, css, salida_pdf, slug=10):
    """PDF de 2 páginas (frente y dorso de la tira) con 3 mm de sangrado, TrimBox/BleedBox y marcas de corte y
    de pliegue en el margen. El dorso va como se ve al dar vuelta la tira como una página (eje vertical)."""
    import pikepdf
    P = len(paginas); n = P // 2
    cw, ch = (v * E._PT for v in E.FORMATOS["poker"]); b = E.SANGRADO * E._PT; s = slug * E._PT
    tmp = salida_pdf + ".tmp.pdf"
    E._pdf_de_html(E.documento([t], [E.sueltas_imprenta(paginas)], css), tmp)
    src = pikepdf.open(tmp)
    sang = pikepdf.new()
    for p in src.pages:
        E._con_sangrado(sang, p, "poker")
    out = pikepdf.new()
    fx = [out.copy_foreign(p.as_form_xobject()) for p in sang.pages]
    W, H = n * cw + 2 * b + 2 * s, ch + 2 * b + 2 * s
    tx0, ty0 = s + b, s + b                     # esquina del corte
    for lado, idx in (("frente", list(range(n))), ("dorso", list(range(n, P)))):
        ops, xo = [], pikepdf.Dictionary()
        for k, i in enumerate(idx):
            cx0 = tx0 + k * cw - (b if k == 0 else 0)
            cx1 = tx0 + (k + 1) * cw + (b if k == n - 1 else 0)
            nombre = f"/P{k}"; xo[nombre] = fx[i]
            ops.append(f"q {cx0:.3f} {s:.3f} {cx1 - cx0:.3f} {ch + 2 * b:.3f} re W n 1 0 0 1 {tx0 + k * cw - b:.3f} {s:.3f} cm {nombre} Do Q")
        ops += E._marcas([tx0, tx0 + n * cw], [ty0, ty0 + ch], s, s, W - s, H - s)
        # pliegues: rayitas punteadas en el margen, en cada unión de paneles
        L, g = 5 * E._PT, 2 * E._PT
        ops.append("q 0 0 0 1 K 0.25 w [1.5 1.5] 0 d")
        for k in range(1, n):
            x = tx0 + k * cw
            ops += [f"{x:.3f} {H - s + g:.3f} m {x:.3f} {H - s + g + L:.3f} l S", f"{x:.3f} {s - g:.3f} m {x:.3f} {s - g - L:.3f} l S"]
        ops.append("Q")
        pag = pikepdf.Dictionary(Type=pikepdf.Name.Page, MediaBox=[0, 0, W, H],
                                 BleedBox=[s, s, W - s, H - s], TrimBox=[tx0, ty0, tx0 + n * cw, ty0 + ch],
                                 Resources=pikepdf.Dictionary(XObject=xo), Contents=out.make_stream("\n".join(ops).encode()))
        out.pages.append(pikepdf.Page(pag))
    out.docinfo["/Title"] = f"{t['nombre']} · manualito plegable · imprenta ({n} cuerpos, frente y dorso)"
    out.docinfo["/Creator"] = f"{E.SELLO} · manualito.py"
    out.save(salida_pdf)
    os.remove(tmp)
    return dict(paneles=n, ancho_mm=round(n * 63), alto_mm=88)
