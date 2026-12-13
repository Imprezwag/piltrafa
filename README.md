# Piltrafa · juegos de mesa con lo que haya a mano

Juegos para jugar con componentes simples: **baraja española**, **mazo de póker**, **dados** y **papel y lapicera**. Cada juego tiene sus reglas completas (para leer en pantalla o en la mesa) y, cuando corresponde, material imprimible en tamaño naipe con marcas de corte.

Todo sale bajo el sello editorial **Piltrafa**: sello común, cada juego con su tono. Guía: [`juegos/_estilo/GUIA.md`](juegos/_estilo/GUIA.md).

## ¿Qué tengo a mano? → ¿qué puedo jugar?

| Si tenés… | Podés jugar |
|---|---|
| 🂠 **Baraja española de 40** | [Truco](juegos/truco/reglas.md) · [Solitario](juegos/solitario/reglas.md) (para uno) · [Escoba del 15](juegos/escoba-del-15/reglas.md) · [Desconfío](juegos/desconfio/reglas.md) · [Chin](juegos/chin/reglas.md) · [Bazas](juegos/bazas/reglas.md) · [Jodete](juegos/jodete/reglas.md) (sin comodín) |
| 🂠 **Baraja española de 50** (con comodines) | [Dash](juegos/dash/reglas.md) · [Chinchón](juegos/chinchon/reglas.md) · [Jodete](juegos/jodete/reglas.md) · más todos los de 40 sacando 8, 9 y comodines |
| 🂡 **Mazo de póker** | [Solitario](juegos/solitario/reglas.md) (para uno) · [Póker](juegos/poker/reglas.md) · [Dash](juegos/dash/reglas.md) (adaptado) |
| 🂡🂡 **Dos mazos de póker** (con comodines) | [Loba](juegos/loba/reglas.md) · [Canasta](juegos/canasta/reglas.md) · [Karioka](juegos/karioka/reglas.md) (con 2 jugadores alcanza uno) |
| 🎲 **5 dados d6** | [Generala](juegos/generala/reglas.md) · [Diez mil](juegos/diez-mil/reglas.md) |
| 🎲 **6 dados d6** (mejor de colores) | [Dados de Taberna](juegos/dados-de-taberna/reglas.md) |
| ✏️ **Papel y lapicera** | Necesario para anotar en: Dados de Taberna, Dash, Generala, Diez mil, Truco, Escoba, Chinchón, Bazas, Karioka, Canasta, Loba. **No hace falta** en Desconfío ni Chin. |
| 🖨️ **Impresora** | [Mazo de reglas de la baraja española](juegos/mazo-reglas-espanola/README.md) (Truco, Escoba, Chinchón y más en tarjetas), mazo propio de Dash, tarjetas de Dados de Taberna, tarjetas de Póker (ver `imprimibles/` de cada juego) |

## Todos los juegos

| Nº | Juego | Material | Jugadores | Duración | Imprimibles |
|---|---|---|---|---|---|
| 01 | [Dados de Taberna](juegos/dados-de-taberna/reglas.md) | 6 dados d6 · papel y lapicera | 2+ | 15–40 min | ✅ tarjetas + planilla |
| 02 | [Dash](juegos/dash/reglas.md) | Española 50 (o 40, o póker) · papel y lapicera | 2–6 | 20–45 min | ✅ mazo propio + ayudas |
| 03 | [Póker](juegos/poker/reglas.md) | Póker 52 · fichas o sustituto | 2–10 | 30 min a horas | ✅ reglas y ranking |
| 04 | [Generala](juegos/generala/reglas.md) | 5 dados d6 · planilla o papel | 2–6 | 20–40 min | — |
| 05 | [Diez mil](juegos/diez-mil/reglas.md) | 5 dados d6 · papel y lapicera | 2–8 | 30–60 min | — |
| 06 | [Truco](juegos/truco/reglas.md) | Española 40 · papel o porotos | 2, 4, 6 | 20–40 min | — |
| 07 | [Escoba del 15](juegos/escoba-del-15/reglas.md) | Española 40 · papel y lapicera | 2–4 (6) | 15–30 min | — |
| 08 | [Chinchón](juegos/chinchon/reglas.md) | Española 40 + 2 comodines · papel y lapicera | 2–6 | 30–60 min | — |
| 09 | [Desconfío](juegos/desconfio/reglas.md) | Española 40 o 50 | 3–8 | 10–25 min | — |
| 10 | [Jodete](juegos/jodete/reglas.md) | Española 50 (o 40) | 2–6 | 30–45 min | — |
| 11 | [Chin](juegos/chin/reglas.md) | Española 40 o 50 | 2 | 3–10 min | — |
| 12 | [Bazas](juegos/bazas/reglas.md) | Española 40 · papel y lapicera | 2–10 | 20–40 min | — |
| 13 | [Karioka](juegos/karioka/reglas.md) | Póker (1 mazo cada 2–3 jugadores) con comodines · papel y lapicera | 2–8 | 60–90 min | — |
| 14 | [Canasta](juegos/canasta/reglas.md) | 2 mazos de póker + 4 comodines · papel y lapicera | 4 en parejas (2–6) | 60–120 min | — |
| 15 | [Loba](juegos/loba/reglas.md) | 2 mazos de póker + 4 comodines · papel y lapicera | 2–5 (6) | 30–60 min | — |
| 22 | [Solitario](juegos/solitario/reglas.md) | Póker 52 o española 40/48 | 1 | 5–15 min | — |

Índice detallado (estado de cada juego, accesorios impresos en 3D): [`juegos/README.md`](juegos/README.md).

## Sitio índice (lo que abre el QR)

`herramientas/sitio/generar_sitio.py` arma una página para celular: presentación de Piltrafa → "¿qué tenés para jugar?" (cartas, dados, papel, impresora, cuántos son) → juegos que se pueden jugar, con reglas digitales y PDF para imprimir. Lee cada `juegos/<juego>/reglas.md`: la línea `<!-- piltrafa: ... -->` debajo del título dice qué hace falta (ver la plantilla). Sumar un juego con esa línea alcanza para que aparezca. `.github/workflows/sitio.yml` lo publica en GitHub Pages en cada push a `main`.

Probarlo local: `pip install markdown && python herramientas/sitio/generar_sitio.py` y abrir `sitio/index.html`.

## Estructura

```
juegos/
  <juego>/reglas.md        reglas completas + decisiones + pendientes de prueba
  <juego>/imprimibles/     PDF listo para imprimir al 100 % + generador (generar.py → HTML → PDF)
  <juego>/fuente/          material de origen
  _estilo/                 guía editorial, estilo.py común, marca, fuentes (SIL OFL, ver LICENCIAS.md)
  _plantilla/              base para un juego nuevo
  _accesorios/             caja anotador y dadito (OpenSCAD + STL)
dados-de-taberna/compra-dados.md   qué dados de colores comprar
herramientas/sincronizar.sh        trae lo último de los archivos del proyecto
herramientas/sitio/                generador del sitio índice
```

## Cómo se actualiza

El trabajo diario ocurre en los archivos del proyecto de Claude (`/mnt/project-files/`). Para pasar lo nuevo acá: `herramientas/sincronizar.sh`, revisar el diff, commit y push. Las versiones editables de los diseños también están en Canva (carpeta Piltrafa).

## Licencia

© 2026 Imprezwag. Piltrafa™ y su logo son marca de Imprezwag. Reglas e imprimibles: CC BY-NC-SA 4.0 · código: MIT · tipografías: SIL OFL 1.1. Detalle en [LICENSE](LICENSE) y en el [aviso legal](https://imprezwag.github.io/piltrafa/aviso-legal/).
