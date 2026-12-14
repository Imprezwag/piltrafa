# Mazo de reglas · juegos con baraja española

> 35 tarjetas póker (63 × 88 mm) para guardar en la caja junto a un mazo español: portada, índice "qué jugar", jerarquía del truco (Truco y Bazas) y las reglas resumidas de 7 juegos. Estilo Piltrafa.
> v1.1 · 13/12/2026 (señas del truco)

| Juego | Nº | Tarjetas | Reglas completas |
|---|---|---|---|
| Portada, índice y jerarquía del truco | — | 3 | — |
| Truco | 06 | 10 (con 2 de señas) | [truco/reglas.md](../truco/reglas.md) |
| Escoba del 15 | 07 | 4 | [escoba-del-15/reglas.md](../escoba-del-15/reglas.md) |
| Chinchón | 08 | 5 | [chinchon/reglas.md](../chinchon/reglas.md) |
| Desconfío | 09 | 3 | [desconfio/reglas.md](../desconfio/reglas.md) |
| Jodete | 10 | 4 | [jodete/reglas.md](../jodete/reglas.md) |
| Chin | 11 | 3 | [chin/reglas.md](../chin/reglas.md) |
| Bazas | 12 | 3 | [bazas/reglas.md](../bazas/reglas.md) |

Dash (Nº 02) no está acá: tiene su propio mazo; el índice del mazo lo nombra.

Cada juego también tiene su **manualito plegable** propio (un acordeón tamaño naipe por juego): ver [`../_manualitos/README.md`](../_manualitos/README.md). El sitio muestra en cada juego solo su manualito.

## Archivos
- `imprimibles/mazo-reglas-espanola.pdf`: 4 hojas A4 de frentes (9 por hoja, marcas de corte) + sus dorsos espejados para doble faz (girar por el borde largo). Imprimir al 100 %.
- `imprimibles/mazo-reglas-espanola-sueltas.pdf`: una tarjeta por página, tamaño naipe, para importar a Canva.
- `imprimibles/generar.py`: genera los dos (`pip install segno` para el QR). Es también la fuente del texto de los manualitos: si se cambia, regenerar `../_manualitos/generar.py`.

## Decisiones
- Un solo dorso para todo el mazo (azul tinta `#2B4C7E`), así se mezcla en la caja como un mazo. *(Claude, 12/12/2026)*
- Cada juego tiene **su color en el frente** y su nombre en la cinta, porque en la hoja impresa Chin, Bazas y Jodete parecían mezclados. Colores: Truco `#2B4C7E`, Escoba `#5C6B1A`, Chinchón `#5E3A78`, Desconfío `#3E4A55`, Jodete `#A0481A`, Chin `#1F6A78`, Bazas `#7A3E5C`. *(Santi lo marcó, Claude lo resolvió, 12/12/2026)*
- QR + link al índice en la portada y la última tarjeta de cada juego (regla de la guía). Apunta a https://imprezwag.github.io/piltrafa/ (`INDICE_URL` en `_estilo/estilo.py`); regenerado el 12/12/2026.
- Truco suma 2 tarjetas de **señas** en estilo **boceto**: caritas a lápiz tembleque, gesto y textos en marcador rojo (Permanent Marker), título en Archivo Black, bocas pintadas en las señas de boca (pedido de Santi). Fuentes en `_estilo/fuentes/boceto.css`; solo las usa el tema del truco. Granos de maíz como opción para anotar. *(Santi, 13/12/2026)*
- Quedan 26 lugares libres en el bolsillo de 60 para sumar juegos.
