# Mazo de reglas · juegos con baraja española

> 32 tarjetas póker (63 × 88 mm) para guardar en la caja junto a un mazo español: portada, índice "qué jugar", jerarquía del truco (Truco y Bazas) y las reglas resumidas de 7 juegos. Estilo Piltrafa.
> v1.0 · 12/12/2026

| Juego | Nº | Tarjetas | Reglas completas |
|---|---|---|---|
| Portada, índice y jerarquía del truco | — | 3 | — |
| Truco | 06 | 7 | [truco/reglas.md](../truco/reglas.md) |
| Escoba del 15 | 07 | 4 | [escoba-del-15/reglas.md](../escoba-del-15/reglas.md) |
| Chinchón | 08 | 5 | [chinchon/reglas.md](../chinchon/reglas.md) |
| Desconfío | 09 | 3 | [desconfio/reglas.md](../desconfio/reglas.md) |
| Jodete | 10 | 4 | [jodete/reglas.md](../jodete/reglas.md) |
| Chin | 11 | 3 | [chin/reglas.md](../chin/reglas.md) |
| Bazas | 12 | 3 | [bazas/reglas.md](../bazas/reglas.md) |

Dash (Nº 02) no está acá: tiene su propio mazo; el índice del mazo lo nombra.

## Archivos
- `imprimibles/mazo-reglas-espanola.pdf`: 4 hojas A4 de frentes (9 por hoja, marcas de corte) + sus dorsos espejados para doble faz (girar por el borde largo). Imprimir al 100 %.
- `imprimibles/mazo-reglas-espanola-sueltas.pdf`: una tarjeta por página, tamaño naipe, para importar a Canva.
- `imprimibles/generar.py`: genera los dos (`pip install segno` para el QR).

## Decisiones
- Un solo acento para todo el mazo (azul tinta `#2B4C7E`) y un solo dorso, así se mezcla en la caja como un mazo. Cada tarjeta muestra el Nº de su juego en la cinta y el nombre en el pie. *(Claude, 12/12/2026)*
- QR + link al índice en la portada y la última tarjeta de cada juego (regla de la guía). La URL sale de `INDICE_URL` en `_estilo/estilo.py`: cuando esté el repo, se cambia ahí y se regenera.
- Quedan 28 lugares libres en el bolsillo de 60 para sumar juegos.
