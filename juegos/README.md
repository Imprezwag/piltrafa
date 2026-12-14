# Juegos de mesa — índice

Cada juego vive en su carpeta con la misma estructura (copiá `_plantilla/` para arrancar uno nuevo):

```
juegos/
  <nombre-del-juego>/
    reglas.md          ← reglas completas, decisiones y pendientes (la "knowledge" del juego)
    imprimibles/       ← PDF listo para imprimir + fuente editable (HTML/generador)
    imprenta/          ← PDF con sangrado para mandar a una imprenta (si el juego tiene tarjetas)
    fuente/            ← material de origen (borradores, imágenes, reglas de referencia)
```

Estilo editorial común (sello, cinta, dorso, paleta, tipografías, iconos): [`_estilo/GUIA.md`](_estilo/GUIA.md). Los generadores importan `_estilo/estilo.py`. Muestra: [`_estilo/muestra/muestra.pdf`](_estilo/muestra/muestra.pdf).

Manualitos plegables (las reglas de un juego en un acordeón tamaño naipe, uno por juego): [`_manualitos/README.md`](_manualitos/README.md).

Imprenta: specs, qué preguntar y qué archivo mandar de cada juego en [`_imprenta/README.md`](_imprenta/README.md).

Canva: copia editable de todos los diseños en la carpeta **Piltrafa** del Canva de Santi (una subcarpeta por juego). El código genera, Canva es para retocar; si se retoca algo en Canva, avisar para pasarlo al generador antes de regenerar. Detalle en la guía, §8.

Convenciones:
- Cartas y tarjetas en tamaño **póker 63 × 88 mm**, 9 por A4 con marcas de corte (o española 61 × 95 mm si el juego lo pide).
- Diseño propio: nada de arte, logos ni nombres registrados de otros juegos.
- Cada juego tiene un **Nº de colección** (orden de alta, no se reutiliza) y un color de acento propio (ver la guía).
- Cada `reglas.md` lleva una sección de **decisiones** (qué se cambió y por qué) y **pendientes de prueba**.

## Juegos

| Nº | Juego | Tipo | Qué se necesita | Jugadores | Duración | Estado | Carpeta |
|---|---|---|---|---|---|---|---|
| 01 | Dados de Taberna | Dados (6d6, estilo Farkle) + sets de dados por color | 6 dados d6 (de un color por jugador, o 6 compartidos) · papel y lapicera · tarjetas impresas opcionales | 2+ | 15–40 min | v1.1, en prueba de mesa | [dados-de-taberna/](dados-de-taberna/reglas.md) |
| 02 | Dash (Amnesia con mazo común) | Cartas: memoria y descarte, gana la suma más baja | 1 mazo español de 50 (sirve el de 40 sin Pescador) o de póker · papel y lapicera · o el mazo propio impreso (50 cartas) | 2–6 | 20–45 min | v1.0, en prueba de mesa · mazo propio y ayudas impresos | [dash/](dash/reglas.md) |
| 03 | Póker (Texas Hold'em + Draw y Omaha) | Cartas: apuestas, mejor mano de 5 | 1 mazo de póker de 52 sin comodines · fichas o sustituto (porotos, fósforos, monedas) o papel y lapicera para anotar saldos · 1 objeto como botón | 2–10 (ideal 4–8) | 30 min a varias horas (torneo de 6: ~1 h 30) | v0.1, base Hold'em confirmada · tarjetas de reglas y ranking listas | [poker/](poker/reglas.md) |
| 04 | Generala | Dados: 3 tiros por turno, planilla de 11 casilleros | 5 dados d6 comunes · planilla impresa o papel y lapicera · cubilete opcional | 2–6 | 20–40 min | v0.2, reglas confirmadas · planilla diseñada como contenido, falta estilo | [generala/](generala/reglas.md) |
| 05 | Diez mil (10.000) | Dados: presionar la suerte (pariente de Dados de Taberna) | 5 dados d6 comunes (o 5 de un color por jugador en la variante trucada) · papel y lapicera | 2–8 | 30–60 min | v0.2, reglas confirmadas · sin imprimibles aún | [diez-mil/](diez-mil/reglas.md) |
| 06 | Truco | Cartas: manos y apuestas (envido, truco, flor opcional) | 1 mazo español de 40 (sin 8, 9 ni comodines) · papel y lapicera, porotos o granos de maíz (opcional) para anotar | 2, 4 o 6 (parejas/tríos) | 20–40 min a 30 · 10–15 a 15 | v1.1, sin flor (confirmado), con señas · manualito plegable y mazo de reglas | [truco/](truco/reglas.md) |
| 07 | Escoba del 15 | Cartas: levantar sumando 15 | 1 mazo español de 40 · papel y lapicera | 2–4 (6 en parejas) | 15–30 min | v1.0, reglas tradicionales · manualito plegable y mazo de reglas | [escoba-del-15/](escoba-del-15/reglas.md) |
| 08 | Chinchón | Cartas: combinar escaleras y piernas (rummy) | 1 mazo español de 40 + 2 comodines (o de 50) · papel y lapicera (obligatorio) | 2–6 (8 con dos mazos) | 30–60 min | v1.0, tradicionales + tabla de variantes · manualito plegable y mazo de reglas | [chinchon/](chinchon/reglas.md) |
| 09 | Desconfío | Cartas: bluff, quedarse sin cartas | 1 mazo español de 40 o 50 (dos mazos con 7+) · sin papel | 3–8 | 10–25 min | v1.0, variante de Santi (canto libre) | [desconfio/](desconfio/reglas.md) |
| 10 | Jodete | Cartas: descarte por palo o número con castigos (tipo Uno) | 1 mazo español de 50 (o 40 sin comodín; 2 mazos para espejito) · papel y lapicera si se juega a puntos | 2–6 | 5–10 min por mano · 30–45 a 100 | v1.0, especiales de Santi (7 roba 1, 4 tira de nuevo, espejito con 2 mazos) | [jodete/](jodete/reglas.md) |
| 11 | Chin | Cartas: velocidad, sin turnos (familia Speed) | 1 mazo español de 40 o 50 sin comodines · sin papel | 2 | 3–10 min | v1.0, reglas de Santi, en prueba de mesa | [chin/](chin/reglas.md) |
| 12 | Bazas | Cartas: apostar manos exactas con la jerarquía del truco | 1 mazo español de 40 · papel y lapicera | 2–10 | 20–40 min | v1.0, reglas de Santi (final de partida a probar) | [bazas/](bazas/reglas.md) |
| 13 | Karioka | Cartas: 7 rondas con contratos de piernas y escaleras (rummy, pariente de la Loba) | 2 mazos de póker con comodines para 3–5 (1 mazo para 2; 3 mazos para 6–8) · papel y lapicera | 2–8 (ideal 4) | 60–90 min (7 rondas) | v1.0, reglas de Maite, comodines y pozo confirmados por ella | [karioka/](karioka/reglas.md) |
| 14 | Canasta | Cartas: rummy en parejas, juntar canastas de 7 | 2 mazos de póker + 4 comodines (108) · papel y lapicera | 4 en parejas (2–3 y 6 en variantes) | 60–120 min (a 5000) | v1.0, reglas clásicas + variantes | [canasta/](canasta/reglas.md) |
| 15 | Loba | Cartas: rummy de bajar piernas y escaleras, eliminación a 101 | 2 mazos de póker + 4 comodines (108) · papel y lapicera | 2–5 (6 con 3 mazos) | 30–60 min | v1.0, Loba de menos tradicional + variantes | [loba/](loba/reglas.md) |
| 16 | Dibujo en la espalda | Lápiz y papel: adivinar por el tacto (parejas o cadena tipo teléfono descompuesto) | Hojas y lapicera · sin cartas ni dados | 2 o más (ideal 4–10) | 10–20 min | v0.2, borrador | [dibujo-en-la-espalda/](dibujo-en-la-espalda/reglas.md) |
| 17 | Impostor | Lápiz y papel: deducción social, uno no sabe la palabra (solo la categoría) | Papelitos y lapicera · un repartidor que no juega (rota) | 4–12 | 5–10 min por partida | v0.3, base confirmada por Santi | [impostor/](impostor/reglas.md) |
| 18 | ¿Quién soy? | Lápiz y papel: papelito en la frente, preguntas de sí o no (personaje, objeto, número o dibujo) | Papelitos, lapicera y cinta o post-it (o un mazo: carta en la frente) | 3–10 | 15–30 min | v0.2, borrador | [quien-soy/](quien-soy/reglas.md) |
| 19 | Garabatos (+ variante +18) | Lápiz y papel: dibujar y adivinar por equipos contra reloj | Hojas, lapiceras, papelitos · cronómetro (celu) · 1 dado opcional | 4–12 en equipos | 30–45 min | v0.2, borrador · variante picante solo adultos marcada aparte | [garabatos/](garabatos/reglas.md) |
| 20 | Ahorcado | Lápiz y papel: adivinar una palabra letra por letra | Papel y lapicera (o pizarrón) | 2 o más | 3–5 min por palabra | v0.2, reglas tradicionales | [ahorcado/](ahorcado/reglas.md) |
| 21 | Mafia | Lápiz y papel: roles secretos con narrador, noche y día, encontrar a los asesinos | Papelitos y birome, o un mazo español o de póker para repartir roles · 1 narrador que no juega | 6–20 + narrador | 20–45 min | v0.1, reglas clásicas, a probar | [mafia/](mafia/reglas.md) |
| 22 | Solitario | Cartas para uno: Klondike (el de la compu) + Reloj y Pirámide de yapa | 1 mazo de póker o 1 baraja española de 40 (o 48) · sin papel | 1 | 5–15 min por mano | v1.0, Klondike clásico + versión española | [solitario/](solitario/reglas.md) |

**Pasatiempos para uno** (sudokus y sopas de letras para imprimir): página [Pasatiempos](https://imprezwag.github.io/piltrafa/pasatiempos/) del sitio, se generan ahí mismo.

## Accesorios

| Accesorio | Qué es | Sirve para | Estado | Carpeta |
|---|---|---|---|---|
| Caja anotador | Caja impresa en 3D con tapa corrediza que es tanteador de truco (fichas, 15 malas + 15 buenas) y guarda las tarjetas de reglas; versión completa también con el mazo español. Más el dadito clic (dado fijo con switch de teclado). | Truco (06), Bazas y cualquier juego a 15 o 30 | v0.1, sin imprimir aún | [_accesorios/caja-anotador/](_accesorios/caja-anotador/README.md) |

## Mazos de reglas (para la caja)

| Mazo | Qué trae | Tarjetas | Carpeta |
|---|---|---|---|
| Juegos con baraja española | Portada, índice, jerarquía del truco + Truco, Escoba del 15, Chinchón, Desconfío, Jodete, Chin y Bazas | 34 póker + dorsos | [mazo-reglas-espanola/](mazo-reglas-espanola/README.md) |
