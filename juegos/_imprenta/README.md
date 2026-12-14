# Piltrafa · archivos para imprenta (v1, 12/12/2026)

Versión de los imprimibles para mandar a una imprenta, con frente y dorso. La versión casera (A4 con marcas de corte, sin sangrado) sigue en la carpeta `imprimibles/` de cada juego.

## Qué mandar

| Juego | Carpeta | Tarjetas | Pliegos A3 |
|---|---|---|---|
| 01 Dados de Taberna | `dados-de-taberna/imprenta/` | 18 (9 reglas + 9 sets de dados) | 2 |
| 02 Dash · reglas y ayudas | `dash/imprenta/dash-ayudas-…` | 18 (9 reglas + 5 especiales + 1 póker + 3 ayudas) | 2 |
| 02 Dash · mazo propio | `dash/imprenta/dash-mazo-…` | 54 (50 cartas + 4 ayudas) | 4 |
| 03 Póker | `poker/imprenta/` | 10 (9 reglas + 1 ayuda: pedir 1 copia más de la ayuda por jugador) | 1 |
| Mazo de reglas · baraja española | `mazo-reglas-espanola/imprenta/` | 32 | 2 |
| Manualitos plegables (Truco, Escoba, Chinchón, Desconfío, Jodete, Chin, Bazas) | `<juego>/imprenta/<juego>-manualito-imprenta.pdf` | tira de 3 a 6 paneles, doble faz, hendido y plegado en zigzag (ver `_manualitos/README.md`) | 1 tira por juego |
| Tarjeta QR del índice | `_estilo/qr/imprenta/` | 1 (pedir las copias que quieras) | 1 |

Por juego hay dos PDF; mandá el que pida la imprenta:
- **`…-carta-a-carta.pdf`**: una página por cara, en orden frente 1, dorso 1, frente 2, dorso 2… Cada página mide 69 × 94 mm (tarjeta + sangrado) y trae definidos el corte (TrimBox) y el sangrado (BleedBox). Es lo que piden casi todas.
- **`…-pliegos-A3.pdf`**: 16 tarjetas por A3 (4 × 4) con marcas de corte; una hoja de frentes y la siguiente de dorsos, con los dorsos espejados para imprimir doble faz girando por el borde largo. Sirve si la imprenta te pide el pliego armado. También entra en SA3 (32 × 45 cm).

## Especificaciones (para pasarle a la imprenta)

- **Tamaño final:** 63 × 88 mm (naipe de póker), todas las tarjetas.
- **Sangrado:** 3 mm por lado (archivo de 69 × 94 mm).
- **Margen de seguridad:** 3 mm hacia adentro del corte. Las cintas, bandas y fondos llegan hasta el sangrado.
- **Doble faz:** todas las tarjetas de un juego comparten el mismo dorso.
- **Color:** **RGB (sRGB)**. No pude convertir a CMYK con fidelidad acá (no hay un perfil de imprenta como FOGRA39 ni Ghostscript), así que la imprenta lo tiene que convertir con su perfil. Pedí una **prueba de color** antes de la tirada; los colores que más pueden cambiar son el coral de Dash (#E0503A), el violeta y el turquesa de las especiales, y el amarillo de los dados.
- **Resolución:** todo es vectorial (no hay fotos ni imágenes), así que imprime nítido a cualquier resolución.
- **Fuentes:** incrustadas en el PDF (Fraunces, Archivo Narrow, Inter, Cinzel, EB Garamond, todas de licencia libre SIL OFL). Chrome las guarda como Type 3; si el control de la imprenta (preflight) se queja, pediles que conviertan el texto a curvas.

## Qué preguntarle a la imprenta

1. **Papel y gramaje:** para naipes se usa ilustración o cartulina de 300 a 350 g. Preguntá si tienen cartulina para naipes con alma negra o azul (black core), que no se transparenta al trasluz: importa en Dash, donde no se tiene que ver qué carta es.
2. **Laminado:** mate o brillo (polipropileno) en las dos caras. Hace que duren y se deslicen mejor al mezclar.
3. **Esquinas redondeadas:** si tienen troquel o redondeadora y de qué radio (3 mm es lo común en naipes).
4. **Cantidad mínima y precio por unidad:** cuánto sale 1 juego y cuánto 5 o 10. Si cobran por pliego A3, cada pliego lleva 16 tarjetas.
5. **Archivo:** si aceptan RGB o quieren CMYK con un perfil determinado, y si prefieren carta a carta o pliego armado.
6. **Prueba:** si hacen una prueba impresa (1 pliego) antes de la tirada.
7. **Tolerancia de corte:** cuánto se puede correr el corte (lo normal es ±0,5 mm).

## Supuestos de esta primera versión

- 3 mm de sangrado y de margen de seguridad: lo más común en Argentina. Si la imprenta pide otra medida, se cambia en una línea (`SANGRADO` en `_estilo/estilo.py`) y se regenera.
- Pliego A3 por defecto; hay SA3 y A4 en el código.
- El sangrado de las tarjetas se arma estirando el último cuarto de milímetro de cada borde. En los dorsos de Póker, del mazo de reglas y del QR, el mantel se dibuja hasta el borde del sangrado (sin el filete blanco de la versión casera).
- **Ojo con el corte:** algunas tarjetas tienen marcos cerca del borde: Dados de Taberna (marco a 2,6 mm del corte) y las cartas del mazo de Dash (borde a unos 2 mm). Con un corte que se corra más de 0,5 mm el marco va a quedar desparejo. Si la imprenta no garantiza esa tolerancia, conviene alejar esos marcos antes de imprimir.
- Dados de Taberna en versión imprenta va sin la sombra difusa del dado grande, para que todo sea vectorial.
- Las planillas de puntaje (A4) no van en estos archivos: se imprimen en casa o en fotocopiadora desde `imprimibles/`.

## Cómo se regenera

Todo sale del código (`juegos/_estilo/estilo.py`, funciones `imprenta`, `exportar_imprenta` e `imprenta_desde_html`):

```
cd juegos/poker/imprimibles && python3 generar.py
cd juegos/mazo-reglas-espanola/imprimibles && python3 generar.py
cd juegos/_estilo/qr && python3 generar-qr.py
cd juegos/dados-de-taberna/imprimibles && python3 generar.py dados-de-taberna-tarjetas.html fonts-inline.css imprenta
cd juegos/dash/imprimibles && python3 generar.py /tmp/x.html fonts-dash.css imprenta
```

Requiere `pip install pikepdf segno` y Google Chrome.
