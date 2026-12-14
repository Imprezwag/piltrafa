# Guía de estilo editorial · v0.1 (borrador)

> Un sello común, un tono por juego. Todo juego de la colección se reconoce por la **cinta**, el **dorso de mantel** y el **sello**; adentro de cada tarjeta, cada juego tiene su propia voz.
> Manual de marca (para mostrar y retocar): [`marca/manual-de-marca.pdf`](marca/manual-de-marca.pdf) · logos en curvas: `marca/svg/` · se regenera con `marca/generar-marca.py`.
> 12/12/2026 · Estado: **para que Santi elija nombre y apruebe**. Muestra: [`muestra/muestra.pdf`](muestra/muestra.pdf).

## 1. Nombre y marca

- **Nombre: Piltrafa** (elegido por Santi, 12/12) · bajada "juegos de mesa caseros" (provisoria). Se cambia en una sola línea: `SELLO = "..."` en `estilo.py`.
- **Slogan: "Excusas tienen los que no juegan."** (elegido por Santi, 14/12; `SLOGAN` en `estilo.py`). Va en la portada del sitio, al compartir, en la tapa de la caja y en portadas. No reemplaza a la bajada: el slogan va suelto, nunca pegado al logotipo.
- **Marca ("la mesita"):** un naipe y un dado apoyados, **usados pero no rotos**: carta con la punta comida y un pliegue; dado negro entero, con el punto del centro raspado y rayitas de uso. Funciona a un color y desde 3 mm. Va en la cinta de cada tarjeta.
- **Logotipo:** vertical (principal: mesita arriba, PILTRAFA abajo) y horizontal. SVG en `marca/svg/`.
- **Sello circular:** anillo con el nombre arriba y la bajada abajo, marca al centro. Va en dorsos y planillas.
- **Logotipo:** marca + nombre en Fraunces 800 + bajada en Archivo Narrow espaciado.
- Supuesto: la marca de la editorial es **monocroma** (tinta sobre papel) para no competir con el color de cada juego.

## 2. Paleta

| Rol | Color | Uso |
|---|---|---|
| papel | `#F3ECDF` | fondo por defecto |
| tinta | `#1F1A17` | texto, sello |
| grafito | `#6B625A` | notas, texto secundario |
| línea | `#D6CAB6` | filetes y grillas |

**Cada juego elige un acento** (y si quiere fondo, tinta y acento 2). El resto se deriva en `estilo.tema()`:
fondo = papel + 6 % de acento · suave = fondo + 14 % de acento · oscuro = acento + 35 % de tinta · texto sobre acento = papel o tinta, el que contraste más.

| Nº | Juego | Acento | Acento 2 | Fondo | Tono |
|---|---|---|---|---|---|
| 01 | Dados de Taberna | `#7A2E1F` vino | `#C9952B` oro | `#F1E4C6` pergamino | medieval, pergamino |
| 02 | Dash | `#1C2233` noche | `#E0503A` coral | `#F6F0E4` | gráfico, nocturno (tokens del hilo de Dash) |
| 03 | Póker | `#1E5A43` verde paño | `#B8322E` rojo | derivado | mesa de juego |
| 06–12 | Reglas de juegos con baraja española | `#2B4C7E` azul tinta | — | derivado | mazo de reglas compartido |
| 03 | Póker | `#1E5A43` verde paño | `#B8322E` rojo (palos rojos) | derivado | mesa de juego; Fraunces + Inter |

Regla: el acento tiene que contrastar ≥ 4,5 con el papel (lo usa la cinta con texto chico).

## 3. Tipografía

| Rol | Fuente | Fija o libre |
|---|---|---|
| Marca | Fraunces 800 | fija, solo el nombre del sello |
| Voz editorial: cinta, pie, ficha de material, rótulos de tabla, números | Archivo Narrow 600/700, mayúsculas espaciadas | **fija en todos los juegos** |
| Títulos del juego | libre (Taberna: Cinzel · Dash: Fraunces 900) | por juego |
| Texto corrido | libre (Taberna: EB Garamond · Dash: Inter) | por juego |

Mínimos impresos: texto 7 pt · notas 6,5 pt · rótulos 5,4 pt. Todas las fuentes son SIL OFL y van embebidas (`fuentes/*.css`), así el PDF sale igual en cualquier máquina.

## 4. Iconografía

Grilla 24 × 24, trazo 1,7, puntas redondeadas, un solo color (`currentColor`). En `estilo.ICONOS`:
- **Material y ficha:** jugadores, duracion, edad, naipes, dado, lapiz, imprimir, tijera.
- **Acciones de cartas:** mirar, espiar, cambiar, mezclar, robar, anzuelo, castigo, estrella.
La **ficha** de la portada siempre muestra: jugadores · duración · qué mazo o dados · papel y lápiz (lo mismo que la tabla del índice).

## 5. Retícula de la tarjeta (póker 63 × 88 mm; española 61 × 95)

```
┌──────────────────────────────┐
│ ▣ PILTRAFA   Nº 02     PODER │ ← cinta 5 mm, color acento (fija)
├──────────────────────────────┤
│  Título                      │
│  Rótulo                      │ ← cuerpo: márgenes 3,5 mm,
│  contenido…                  │    libre para cada juego
│  [caja suave]                │
│  nota                        │
│ ──────────────────────────── │
│ DASH                    5/9  │ ← pie 5 mm (fijo)
└──────────────────────────────┘
```

- **Frente:** `E.carta(tema, cuerpo, rotulo, n, total)`. Rótulos de cinta: Portada, Reglas, Puntos, Poder, Set…, Ayuda.
- **Dorso común:** `E.dorso(tema)`: mantel a cuadros del acento + sello + nombre + Nº, con borde blanco de 3 mm para disimular el desfasaje del doble faz. `ahorro=True`: versión en línea, sin tinta de fondo.
- **Tarjeta de reglas:** `E.titulo()` + `<ol class="pasos">` (números en círculos del acento) + `<div class="caja">` para la regla clave + `<p class="nota">`.
- **Tablas:** `<table class="tabla">`, valores a la derecha con `class="v"`, fila destacada `class="hl"`.
- **Planilla:** `E.planilla(tema, cuerpo)`: la única hoja A4 permitida. Cabecera con sello, Nº y nombre.

## 6. Pliegos e impresión

- `E.pliego(cartas, titulo)`: 9 tarjetas por A4 con marcas de corte, imprimir al **100 %**.
- `E.pliego_dorsos(tema, n)`: dorsos con columnas espejadas para doble faz (girar por el borde largo).
- `E.sueltas(cartas)`: una tarjeta por página, del tamaño del naipe. **Para importar a Canva** y retocar (Canva → Crear → Importar archivo → PDF; el texto queda editable).
- `E.guardar(html, "salida.html")` escribe HTML + PDF con Chrome headless.

## 6c. Imprenta (sangrado)

- Versión para imprenta en `juegos/<juego>/imprenta/`: `…-carta-a-carta.pdf` (frente, dorso, frente, dorso…, 69 × 94 mm con 3 mm de sangrado, TrimBox/BleedBox) y `…-pliegos-A3.pdf` (16 por A3, marcas de corte, dorsos espejados). Specs y qué preguntar: [`../_imprenta/README.md`](../_imprenta/README.md).
- Juegos con este módulo: `E.exportar_imprenta(temas, frentes, E.dorso(t, sangrado=True), css, carpeta, nombre)`. Juegos con CSS propio: `E.imprenta_desde_html(cabeza, frentes, dorso, carpeta, nombre)`. Ambas terminan en `E.imprenta(frentes_pdf, dorsos_pdf, salida)`, que trabaja sobre cualquier PDF de una tarjeta por página.
- El sangrado se fabrica estirando el último 0,25 mm de cada borde (sigue siendo vectorial). `E.dorso(t, sangrado=True)` dibuja el mantel hasta el borde del sangrado.
- Diseño: nada importante a menos de 3 mm del corte (`SEGURIDAD`). Fondos, cintas y bandas sí llegan al borde.
- Color en RGB: la imprenta convierte a CMYK con su perfil (acá no hay perfil ni Ghostscript para hacerlo con fidelidad).

## 6d. Manualito plegable (reglas de un juego)

Las reglas impresas de cada juego van en un **manualito**: una tira de paneles tamaño naipe en zigzag (acordeón) que cerrada mide como una carta. Módulo `manualito.py` (`armar_paginas`, `hojas_casa`, `imprenta_manualito`); generador y detalle en [`../_manualitos/README.md`](../_manualitos/README.md).
- Pág. 1 = **tapa** (mantel del juego, nombre grande, Nº). Última del frente = **contratapa** con el QR (queda abajo con el manualito cerrado). El QR va solo ahí.
- **Casa:** A4 apaisado de un solo lado; arriba los frentes, abajo los dorsos girados 180°; se dobla al medio para atrás y después en zigzag (el primer pliegue para atrás). Hasta 4 paneles por hoja; más, otra tira unida con pestaña.
- **Imprenta:** una tira a doble faz con sangrado, hendido en cada pliegue.

## 6b. QR al índice

- **Toda tarjeta de portada y la última tarjeta de reglas de cada juego llevan `E.indice()`**: QR de 12–13 mm + "Más juegos y reglas" + marca + link corto. Así desde cualquier juego se llega a las demás reglas.
- La URL vive en `estilo.py` (`INDICE_URL`, `INDICE_TEXTO`). **Provisoria** hasta definir el índice público; al cambiarla, regenerar los PDF.
- Requiere `pip install segno` (sin segno sale un recuadro "QR" de reserva). El QR va siempre negro sobre blanco y con margen, para que escanee bien.

## 7. Reglas de uso

1. Toda tarjeta de frente lleva cinta y pie. La portada lleva ficha de material.
2. El dorso es siempre el de la editorial, con el acento del juego. No se inventan dorsos propios.
3. Número de colección (Nº) en orden de alta en el índice; no se reutiliza.
4. Diseño propio: nada de arte, logos, nombres registrados ni dibujos de palos de otros mazos.
5. El acento de un juego no se repite con el de otro ya publicado (mirar la tabla de §2).
6. Lo que cambie la guía se anota abajo con fecha.

## 8. Canva (copia para retocar)

- Carpeta en el Canva de Santi: **Piltrafa** (https://www.canva.com/folder/FAHdf68npkc) con subcarpetas `00 Estilo editorial`, `01 Dados de Taberna`, `02 Dash`, y una por cada juego nuevo con su Nº.
- **La fuente de verdad es el código** (`generar.py` de cada juego). En cada versión nueva se regenera el PDF y se sube a Canva (cargas → abrir como diseño → mover a la carpeta del juego), con la versión en el nombre.
- Si Santi retoca algo en Canva, **avisar en el hilo del juego** para pasar el cambio al generador; si no, la próxima regeneración lo pisa.
- No usar la generación con IA de Canva para importar: rediseña las tarjetas (probado el 12/12). Se importa el PDF tal cual.

## Decisiones

- **12/12 (Claude, hilo imprenta):** sangrado 3 mm, margen de seguridad 3 mm, carta a carta + pliego A3, RGB para que convierta la imprenta. Supuestos hasta que Santi elija imprenta. En imprenta el dorso pierde el filete blanco de 3 mm (en casa sirve para disimular el desfasaje; en imprenta el registro es preciso).

- **12/12 (Santi):** todas las reglas llevan QR y link al índice del repo para acceder a las otras reglas.

- **12/12 (Santi):** se queda el dado negro con el punto del centro raspado. Se probó un dado claro "de hueso" salpicado (`marca/propuestas/`) y se descartó.

- **12/12 (Santi):** la mesita se ve usada: dado sin partes faltantes ("rodaría mal"), con el 3 despintado y rayitas; carta marcada o con la punta comida. Nombre debajo de la marca. Sin variantes de marca por juego por ahora: todos usan la estándar.

- **12/12 (Santi):** la editorial se llama **Piltrafa**. Se descartaron Sobremesa, La Mano y Mesa Chica.

- **12/12 (Claude):** marca monocroma; el color es de cada juego. Se descartó un rojo lacre propio porque chocaba con el coral de Dash.
- **12/12 (Claude):** Dash conserva la identidad que armó su hilo (noche + coral, Fraunces + Inter); la guía la adoptó como sus tokens.
- **12/12 (Claude):** el elemento común es la cinta superior + dorso de mantel; el interior de cada tarjeta queda libre.

### Pendiente
- Migrar el generador de Dados de Taberna al estilo (esperar aprobación).
