#!/usr/bin/env python3
"""Arma iconos/og.png (la vista previa al compartir el link, 1200×630) con el logotipo vertical vigente.

    python herramientas/sitio/generar_og.py [carpeta-juegos]

Correrlo cada vez que cambie el logo (juegos/_estilo/marca/svg/). Usa Chrome headless.
"""
import os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
JUEGOS = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(AQUI, "..", "..", "juegos")
EST = os.path.join(JUEGOS, "_estilo")
logo = open(os.path.join(EST, "marca", "svg", "piltrafa-vertical-positivo.svg"), encoding="utf-8").read()
css = "".join(open(os.path.join(EST, "fuentes", f), encoding="utf-8").read() for f in ("sello.css", "inter.css"))
mantel = ("repeating-linear-gradient(0deg,rgba(255,255,255,.13) 0 6px,transparent 6px 12px),"
          "repeating-linear-gradient(90deg,rgba(255,255,255,.13) 0 6px,transparent 6px 12px),#1F1A17")
html = f"""<!doctype html><meta charset="utf-8"><style>{css}
html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}
body{{background:{mantel};display:flex}}
.hoja{{margin:0 32px;flex:1;background:#F3ECDF;display:flex;align-items:center;gap:80px;padding:0 0 0 46px}}
.logo svg{{width:310px;height:auto;display:block}}
h1{{font:800 56px/1.08 'Fraunces';color:#1F1A17;margin:0}}
h2{{font:800 34px/1.2 'Fraunces';color:#1F1A17;margin:18px 0 26px}}
p{{font:400 24px/1.5 'Inter';color:#6B625A;margin:0;max-width:640px}}
</style><div class="hoja"><div class="logo">{logo}</div><div>
<h1>¿No sabés<br>a qué jugar?</h1><h2>No seas una piltrafa.</h2>
<p>Decí qué tenés en la mesa (cartas, dados, papel) y mirá qué podés jugar, con las reglas.</p></div></div>"""
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as t:
    t.write(html)
salida = os.path.join(AQUI, "iconos", "og.png")
subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                "--window-size=1200,630", f"--screenshot={salida}", "file://" + t.name], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.unlink(t.name)
print(salida)
