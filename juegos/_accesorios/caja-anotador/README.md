# Caja anotador Piltrafa · v0.1 (12/12/2026)

Caja para imprimir en 3D que es **anotador de truco** (fichas en agujeros, 15 malas + 15 buenas por equipo) y guarda las **tarjetas de reglas Piltrafa** (póker 63 × 88). Más el **dadito clic**: un dado fijo con switch de teclado mecánico, la cara de arriba es el 3 de la marca.

Diseño propio de Claude para Piltrafa. Paramétrico en OpenSCAD: se cambian las medidas arriba de cada `.scad` y se regenera con `python3 fuente/armar.py`.

## Las piezas

| Pieza | Medida | Archivo | Qué es |
|---|---|---|---|
| **Caja completa** (elegida por Santi 12/12) | 136 × 105 × 28 mm | `stl/completa-caja.stl` + `stl/completa-tapa.stl` | Mazo español de 50 + tarjetas de reglas + bandejita para fichas. Tapa con tanteador a la izquierda y logo Piltrafa a la derecha. |
| **Caja de bolsillo** | 71 × 105 × 23 mm | `stl/bolsillo-caja.stl` + `stl/bolsillo-tapa.stl` | Sin mazo ("mazos hay en todos lados"): solo tarjetas de reglas + fichas. Tapa = tanteador entero; logo grabado en la base. |
| Fichas | Ø 6,5 mm | `stl/fichas-x6.stl` | 6 clavijas (2 en juego + repuestos). Viven en la bandejita o en el agujero 0. |
| **Dadito clic** | 25 mm | `stl/dadito-cuerpo.stl` + `stl/dadito-tecla.stl` | Dado fijo con un switch MX. Tecla = cara del 3 despintado y rayado; abajo, en el lugar del 4, un **QR al índice de Piltrafa**; a los costados 1-2-6-5. |

Tapas en dos versiones: `*-tapa.stl` (una pieza: cambio de filamento en la capa donde empieza el relieve) y `*-tapa-base.stl` + `*-tapa-relieve.stl` (mismo origen, para impresoras multicolor tipo AMS).

Vistas: `vistas/*.png`.

## Cómo funciona el anotador

- Cada equipo (NOS / ELLOS) tiene dos columnas: **M** (malas, con un agujero 0 de salida abajo) y **B** (buenas). Se avanza la ficha de abajo hacia arriba; a las 15 malas se pasa a la columna de buenas.
- Rayas grabadas cada 5 (como el cuadradito de fósforos) y números 5-10-15 al costado.
- Partida a 15: se usa solo la columna M.
- Para otros juegos (chinchón a 100, generala, 10.000) el tanteador no alcanza: sigue haciendo falta papel. Ver preguntas.

## Medidas y supuestos

- **Mazo español**: 61,5 × 95 mm (Fournier). Alto del mazo de 50: **supuesto 16 mm, medir el de Santi**. Bolsillo del mazo 63,5 × 99 × 17 mm.
- **Tarjetas de reglas**: 63 × 88, bolsillo 65 × 90,5 × 22 → entra un mazo de reglas de ~60 tarjetas en cartulina de 300 g (Santi 12/12: 1 mazo español + 1 mazo de reglas de juegos españoles, con QR al índice). La caja de bolsillo quedó con la misma altura; si se retoma, bajar `reglas.z`.
- Agujero de Ø 24 mm en el piso de cada bolsillo para empujar las cartas desde abajo.
- Tapa corrediza en cola de milano (45°), entra por el frente, con un lomito en el frente que la traba cerrada (hace "clic" suave).

## Impresión FDM (para quien imprima)

- PLA o PETG, boquilla 0,4, capa 0,2 mm, 3 perímetros, 15-20 % de relleno. **Sin soportes** en ninguna pieza.
- **Caja**: boca para arriba. **Tapa**: con el tanteador para arriba. Cambio de color en la capa de **z = 4,0 mm** (M600 / pausa) para el relieve.
- **Tecla del dadito**: con la cara (el 3) apoyada en la cama. **Cuerpo**: boca para arriba.
- **Fichas**: paradas sobre la cabeza.
- Holguras: corredera 0,30 mm (`hol`); si queda dura, 0,35-0,40. Agujeros de fichas 3,35 mm (`aguj_d`): para que agarren más firme, 3,30.
- **Imprimir primero una prueba**: cortar en el slicer los primeros 6 mm de un costado de la caja + un trozo de tapa para probar la corredera; y la tecla sola para probar la cruz del switch.

## Dadito clic: qué comprar

- 1 switch mecánico **tipo MX de 3 patitas o 5 patitas** (Cherry, Gateron, Outemu, Akko…). Para que sea "satisfactorio": **clicky (azul)** si querés ruido, **táctil (marrón)** si es para la oficina. En Argentina se consiguen sueltos o en sets de repuesto en Mercado Libre.
- Se arma sin pegamento: el switch traba en la placa del cuerpo (agujero 14 × 14 mm, placa 1,5 mm) y la tecla se encastra en la cruz.
- La cruz de la tecla (4,15 × 1,35 mm) es lo más delicado de imprimir: si queda floja o no entra, ajustar `cruz_l` / `cruz_a` en `dadito-clic.scad`.
- **QR de la base** (Santi 12/12): apunta al índice público de Piltrafa, `https://imprezwag.github.io/piltrafa/` (`INDICE_URL` de `juegos/_estilo/estilo.py`). Si cambia, se corre `armar.py` y se regenera solo. 29 × 29 módulos de 0,62 mm, 18 mm de lado. Verificado: la vista `vistas/dadito-qr.png` se decodifica con OpenCV.
- **Cómo imprimir el QR para que se lea**: el cuerpo se imprime boca arriba, así la base (con el QR grabado 0,6 mm) queda sobre la cama. Arrancar con filamento **claro** y cambiar a **oscuro** en **z = 0,6 mm** (M600 / pausa): el oscuro rellena los huecos desde arriba y desde abajo se ve un QR negro sobre blanco, sin pintar. Si se quiere el resto del dado claro, volver al color claro en z = 1,2 mm. Con una impresora multicolor no hace falta pausa.
- El 3 está grabado 0,9 mm: se puede rellenar con pintura o cera (como los pips de los dados) para que contraste, dejando sin pintar la parte "despintada" del pip del medio.

## Referencias consultadas (inspiración, nada copiado)

- [Truco argentino score counter with card storage box](https://www.cgtrader.com/3d-print-models/games-toys/board-games/truco-argentino-score-counter-with-card-storage-box) (CGTrader, pago): deslizadores por equipo, 15 malas/15 buenas, tapa con bisagra.
- [Card Box with Truco Scoreboard](https://makerworld.com/models/2528967) (MakerWorld, licencia exclusiva sin uso comercial): caja de cartas con tanteador a 15.
- [Caja almacenamiento para cartas, print in place](https://3dgo.app/models/makerworld/1943925) (MakerWorld, BY-NC): caja para baraja española de 95 × 61 × 12 con empujador.
- [Poker / card games score keeper](https://www.printables.com/model/965801-poker-games-playing-card-games-score-keeper) y [Board game score flip counter 00-99](https://makerworld.com/en/models/1122007): tanteadores genéricos.
- [Fournier, naipe español 61,5 × 95 mm](https://www.nhfournier.es/en/?p=2771).

Decisión (Claude): **fichas en agujeros** en vez de deslizadores o perillas: no dependen de tolerancias finas, no se corren si se golpea la caja y se imprimen en cualquier impresora. Los deslizadores quedan como alternativa para v0.2.

## Archivos fuente

- `fuente/caja-anotador.scad`: caja, tapa, fichas (parámetros arriba).
- `fuente/dadito-clic.scad`: dadito con switch.
- `fuente/piltrafa_logo.scad`: logo vertical en polígonos (generado por `logo_a_scad.py` desde `_estilo/marca/svg/`).
- `fuente/ArchivoNarrow-Bold.ttf`: tipografía de la voz editorial (extraída de `_estilo/fuentes/sello.css`, licencia OFL).
- `fuente/armar.py`: exporta todo. Necesita `openscad`, `trimesh`, `manifold3d`, `shapely`, `svgpathtools`; las vistas usan `xvfb-run`.

## Pendiente / preguntas a Santi

- Medir el alto real del mazo de 50 y la cantidad de tarjetas de reglas que se quieren llevar.
- ¿El dadito va suelto o integrado a la caja (una torrecita en una esquina, la caja crece unos 28 mm)?
- ¿Sumar un contador para otros juegos (decenas/unidades hasta 99) en la otra cara de la tapa?
- Probar la corredera y la cruz del switch con una primera impresión.
