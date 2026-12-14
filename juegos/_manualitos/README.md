# Manualitos plegables · un juego, un acordeón

> Las reglas de cada juego en una tira de paneles tamaño naipe (63 × 88 mm) plegada en zigzag. Cerrado queda del tamaño de una carta y se apila al lado del mazo. Imprimís solo el juego que quieras.
> v0.1 · 14/12/2026 · formato confirmado por Santi con la maqueta del Truco

| Juego | Nº | Páginas | Paneles | Hojas A4 | Casa | Imprenta |
|---|---|---|---|---|---|---|
| Truco | 06 | 12 | 6 | 2 (se pegan con pestaña) | [truco-manualito.pdf](../truco/imprimibles/truco-manualito.pdf) | [tira 378 × 88](../truco/imprenta/truco-manualito-imprenta.pdf) |
| Escoba del 15 | 07 | 6 | 3 | 1 | [PDF](../escoba-del-15/imprimibles/escoba-del-15-manualito.pdf) | [tira 189 × 88](../escoba-del-15/imprenta/escoba-del-15-manualito-imprenta.pdf) |
| Chinchón | 08 | 8 | 4 | 1 | [PDF](../chinchon/imprimibles/chinchon-manualito.pdf) | [tira 252 × 88](../chinchon/imprenta/chinchon-manualito-imprenta.pdf) |
| Desconfío | 09 | 6 | 3 | 1 | [PDF](../desconfio/imprimibles/desconfio-manualito.pdf) | [tira 189 × 88](../desconfio/imprenta/desconfio-manualito-imprenta.pdf) |
| Jodete | 10 | 6 | 3 | 1 | [PDF](../jodete/imprimibles/jodete-manualito.pdf) | [tira 189 × 88](../jodete/imprenta/jodete-manualito-imprenta.pdf) |
| Chin | 11 | 6 | 3 | 1 | [PDF](../chin/imprimibles/chin-manualito.pdf) | [tira 189 × 88](../chin/imprenta/chin-manualito-imprenta.pdf) |
| Bazas | 12 | 6 | 3 | 1 | [PDF](../bazas/imprimibles/bazas-manualito.pdf) | [tira 189 × 88](../bazas/imprenta/bazas-manualito-imprenta.pdf) |

## Cómo se arma (casa)
1. Imprimir al **100 %**, A4 apaisado, **de un solo lado**. Papel común de 75–90 g.
2. Cortar el rectángulo por las marcas de las esquinas.
3. Doblar al medio **para atrás** (los frentes quedan de un lado, los dorsos del otro). Con plasticola en barra queda de doble espesor, firme como una cartulina.
4. Zigzag por las marcas: el primer pliegue **para atrás** y después alternando.
5. Si son dos tiras: la pestaña rayada se mete entre las dos capas del primer panel de la tira siguiente y se pega.

Se lee: frente de izquierda a derecha, se da vuelta como una página y sigue el dorso. Cerrado, arriba queda la **tapa** (mantel a cuadros del juego) y abajo la **contratapa** con el QR al índice. Si sobra lugar, la última página es "Anotá acá" para las variantes de la casa.

## Imprenta
Una sola tira a **doble faz** por juego (2 páginas: frente y dorso, el dorso visto al dar vuelta la tira como una página). 3 mm de sangrado, TrimBox/BleedBox, marcas de corte y de pliegue (punteadas) en el margen. Pedir: ilustración o couché de 150–200 g, **hendido** en cada pliegue y plegado en acordeón (zigzag). La tira más larga (Truco, 378 mm + sangrado) entra en un A3. Ver [`../_imprenta/README.md`](../_imprenta/README.md).

## Cómo se regenera
```
cd juegos/_manualitos && python3 generar.py            # los 7
python3 generar.py truco --vista                       # uno, con vista previa PNG (hoja + plegado)
```
El texto sale del mazo de reglas (`../mazo-reglas-espanola/imprimibles/generar.py`); el armado, de `../_estilo/manualito.py`. El orden de páginas por juego está en `ORDEN` (si no está, va en el orden del mazo).

## Decisiones
- **Un manualito por juego** en vez de un mazo de tarjetas sueltas con todos: se imprime solo el que querés y se dobla fácil. *(Santi, 14/12/2026)*
- **Doblado al medio en vez de doble faz** para la versión casera: no hace falta impresora doble faz ni alinear frente y dorso, y el doble espesor aguanta mejor. Tiras de hasta 4 paneles por A4; más largo, dos tiras con pestaña. *(propuesto por Claude, Santi lo eligió el 14/12/2026)*
- **El QR va una sola vez**, en la contratapa (que queda a la vista con el manualito cerrado), en vez de en cada portada y última tarjeta. *(Claude, 14/12/2026)*
- **Tapa = el mantel del dorso** con el nombre grande: cerrado parece una carta del juego. *(Claude, 14/12/2026)*
- **Truco v0.2** (14/12/2026): tomadas las correcciones de Aldana en Canva que no cambian reglas ("inicia el juego", "a 30 puntos", señas "las que importan", Equipos en tarjeta propia con "el pie dirige y canta", "punta y hacha"). En el manualito, Irse al mazo comparte página con Reparto para que la tira siga en 6 paneles (entra en A3). **Truco v0.3** (14/12/2026, Santi lo confirmó): una **mano** es el reparto completo y tiene 3 **rondas** (cada carta jugada por todos); el primero de cada equipo es su mano y desempata el envido; pica-pica de 5 malas a 5 buenas (20 puntos).
- El mazo de reglas de tarjetas sueltas sigue existiendo, pero el sitio muestra en cada juego solo su manualito. *(pedido de Santi, 14/12/2026)*

## Fuentes consultadas
- Formatos de reglas para juegos de cartas tamaño póker (bi-fold, Z-fold, acordeón de 8 caras): [BoardGamesMaker](https://www.boardgamesmaker.com/print/custom-accordion-booklet-poker-size.html), [MakePlayingCards](https://www.makeplayingcards.com/custom-booklet.aspx).
- Acordeón para cajas de cartas, máximo de pliegues a máquina, unir dos tiras pegadas: [PrintNinja](https://printninja.com/accordion-style-rules/).
- Técnica de zigzag, pestaña para unir tiras, fibra paralela al pliegue, marcar antes de doblar: [Universidad de Brighton, The Zig Zag Fold](https://blogs.brighton.ac.uk/viscommtech/bookarts/worksheets-for-bookbinders/the-zig-zag-fold).
