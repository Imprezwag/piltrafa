# -*- coding: utf-8 -*-
# Manualitos plegables · Piltrafa
# Un manualito por juego: tira de paneles tamaño naipe plegada en zigzag (ver ../_estilo/manualito.py y GUIA.md §6d).
# El texto sale del mazo de reglas (../mazo-reglas-espanola/imprimibles/generar.py): si cambian las reglas,
# se cambian ahí y se regeneran los dos.
# Uso: python3 generar.py [juego ...]   → juegos/<juego>/imprimibles/<juego>-manualito.pdf (+ .html)
#      python3 generar.py truco --vista → además una vista previa PNG en juegos/<juego>/imprimibles/vista-previa/
import sys, os, importlib.util, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
JUEGOS = os.path.normpath(os.path.join(AQUI, ".."))
sys.path.insert(0, os.path.join(JUEGOS, "_estilo"))
import estilo as E
import manualito as M

# En el manualito el QR va una sola vez, en la contratapa: se apaga el bloque QR de las tarjetas.
E.indice = lambda *a, **k: ""
spec = importlib.util.spec_from_file_location("mazo", os.path.join(JUEGOS, "mazo-reglas-espanola", "imprimibles", "generar.py"))
MZ = importlib.util.module_from_spec(spec); spec.loader.exec_module(MZ)

# clave del mazo → carpeta del juego
CARPETA = {"truco": "truco", "escoba": "escoba-del-15", "chinchon": "chinchon", "desconfio": "desconfio",
           "jodete": "jodete", "chin": "chin", "bazas": "bazas"}

# Orden de páginas de contenido por juego (índices de sus tarjetas en el mazo; "J" = jerarquía del truco)
# y cuántas van del lado del frente. La tapa es la pág. 1 y la contratapa (QR) la última del frente.
ORDEN = {
    # 0 Portada · 1 Reparto y manos · 2 Irse al mazo · 3 Equipos · 4-5 Señas · 6 Envido tantos · 7 Envido puntos · 8 Truco puntos · 9 Anotar
    # [1, 2] = dos tarjetas en la misma página (así la tira del Truco queda en 6 paneles y entra en un A3 para imprenta)
    "truco": ([0, [1, 2], "J", 8], [6, 7, 3, 4, 5, 9]),
    # 0 Portada · 1 Apuesta y manos · 2 Puntos y final
    "bazas": ([0], [1, "J", 2]),
}


def contenido(clave):
    t = MZ.T[clave]
    propias = [(rot, cuerpo) for tt, rot, cuerpo in MZ.CARTAS if tt is t]
    frente, dorso = ORDEN.get(clave, (None, None))
    if frente is None:   # por defecto: en el orden del mazo, lo que entre adelante
        return t, propias, None
    def pag(i):
        if i == "J": return ("Ayuda", MZ.c_jerarquia())
        if isinstance(i, list): return (propias[i[0]][0], "".join(propias[k][1] for k in i))
        return propias[i]
    return t, [pag(i) for i in frente + dorso], len(frente)


def generar(clave, vista=False):
    t, cont, n_frente = contenido(clave)
    paginas = M.armar_paginas(t, cont, n_frente)
    carpeta = os.path.join(JUEGOS, CARPETA[clave], "imprimibles")
    os.makedirs(carpeta, exist_ok=True)
    nombre = f"{CARPETA[clave]}-manualito"
    hojas = M.hojas_casa(t, paginas)
    css = MZ.CSS + M.CSS
    pdf = E.guardar(E.documento([t], hojas, css, f"{t['nombre']} · manualito plegable"), os.path.join(carpeta, nombre + ".html"))
    print(f"{t['nombre']}: {len(paginas)} páginas, {len(paginas) // 2} paneles, {len(hojas)} hoja(s) → {pdf}")
    imp = os.path.join(JUEGOS, CARPETA[clave], "imprenta"); os.makedirs(imp, exist_ok=True)
    print("  imprenta:", M.imprenta_manualito(t, paginas, css, os.path.join(imp, nombre + "-imprenta.pdf")))
    if vista:
        vp = os.path.join(carpeta, "vista-previa"); os.makedirs(vp, exist_ok=True)
        cab = "<style>body{background:#E8E1D3}</style>"
        E.guardar(E.documento([t], [cab, M.maqueta_3d(paginas)], css + M.CSS_3D + "@page{size:330mm 150mm}", "vista"),
                  os.path.join(vp, nombre + "-plegado.html"), pdf=False)
        for f in (nombre + ".html", "vista-previa/" + nombre + "-plegado.html"):
            src = os.path.join(carpeta, f)
            out = os.path.join(vp, os.path.basename(f).replace(".html", ".png"))
            subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=2",
                            "--window-size=1123,794" if "plegado" not in f else "--window-size=1250,570",
                            f"--screenshot={out}", "file://" + src], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("  vista:", out)
    return pdf


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for k in (args or list(CARPETA)):
        generar(k, vista="--vista" in sys.argv)
