# Póker — Reglas completas
<!-- piltrafa: n=03 · mazo=poker · dados=0 · papel=opcional · jugadores=2-10 · acento=#1E5A43 -->

> Juego de cartas y apuestas con mazo francés: armás la mejor mano de 5 cartas y apostás para que los demás se retiren o para ganar en la muestra. Base: **Texas Hold'em No Limit** (la versión más jugada hoy), con **Five Card Draw** (póker cerrado, el "de toda la vida") y **Omaha** como variantes.
> Versión 0.1 · 12/12/2026 · Estado: **borrador**, base Hold'em confirmada por Santi

| Ficha | |
|---|---|
| Jugadores | 2 a 10 (Hold'em; ideal 4 a 8) · Draw y Omaha: 2 a 6 / 2 a 8 |
| Duración | 30 min a varias horas. Torneo casero de 6: ~1 h 30 con ciegas que suben cada 15 min |
| Edad | 12+ |
| Material | 1 **mazo de póker de 52** (sin comodines) · **fichas** o sustituto (porotos, fósforos, monedas, o papel y lapicera, ver §1.3) · 1 botón de repartidor (cualquier objeto: una moneda, una tapita) |
| Imprimibles | [`imprimibles/poker-imprimibles.pdf`](imprimibles/poker-imprimibles.pdf): 9 tarjetas de reglas + 9 de ranking (una por jugador) + dorsos · `poker-sueltas.pdf` para Canva |

---

## 1. Objetivo y preparación

### 1.1 Objetivo
- **De la mano:** ganar el **pozo** (todas las fichas apostadas en esa mano). Se gana de dos formas: que todos los demás se **retiren**, o llegar a la **muestra** (*showdown*) con la mejor mano de 5 cartas.
- **De la partida:**
  - **Torneo** (recomendado para casa): todos arrancan con las mismas fichas, las ciegas suben cada tanto y se juega hasta que uno se queda con todo. Tiene final claro.
  - **Mesa de cash**: cada uno entra y se va cuando quiere; las ciegas no suben. Se cuenta cuánto ganó o perdió cada uno al final.

### 1.2 El mazo
52 cartas: 4 palos (♠ picas, ♥ corazones, ♦ diamantes, ♣ tréboles) × 13 valores. Orden de mayor a menor: **A, K, Q, J, 10, 9, 8, 7, 6, 5, 4, 3, 2**. El **As** es la más alta, pero también puede ir abajo en la escalera A-2-3-4-5.
Los palos **no tienen orden**: nunca desempatan.

### 1.3 Fichas y sustitutos
Para torneo casero sugerimos que cada uno arranque con **100 unidades**:

| Valor | Fichas | Con porotos / fósforos |
|---|---|---|
| 1 | 10 | 10 porotos blancos (o fósforos) |
| 5 | 8 | 8 porotos negros (o pallares, garbanzos) |
| 25 | 2 | 2 monedas |

- **Sin nada:** papel y lapicera. Cada uno tiene una columna con su saldo; las apuestas se dicen en voz alta y un "banquero" anota al cerrar cada mano quién ganó cuánto. Más lento pero funciona.
- Si se juega con plata real, lo de adentro es a riesgo de cada uno; el juego no lo necesita.

### 1.4 Preparación
1. Se sortea el **botón** (repartidor): cada uno saca una carta, el más alto lo tiene.
2. El botón se mueve **un lugar a la izquierda** (sentido horario) al terminar cada mano.
3. Las **ciegas**, obligatorias antes de repartir:
   - **Ciega chica:** el jugador a la izquierda del botón pone la mitad de la apuesta mínima.
   - **Ciega grande:** el siguiente pone la apuesta mínima completa.
   - Con 100 fichas por jugador, arrancar con ciegas **1 / 2**.
4. **Mano a mano (2 jugadores):** el botón pone la ciega chica y habla primero antes del flop; después del flop habla último.

## 2. Desarrollo de una mano de Texas Hold'em

### 2.1 Las cuatro calles
| Calle | Qué se reparte | Quién empieza a hablar |
|---|---|---|
| **Pre-flop** | 2 cartas boca abajo a cada uno (sus cartas propias) | El de la izquierda de la ciega grande |
| **Flop** | 3 cartas comunitarias boca arriba en el centro | El primero activo a la izquierda del botón |
| **Turn** | 1 carta comunitaria más (van 4) | Ídem |
| **River** | 1 carta comunitaria más (van 5) | Ídem |

Antes del flop, del turn y del river se **quema** una carta (se descarta boca abajo sin mostrar), para evitar que alguien vea la próxima.

Después de cada reparto hay una **ronda de apuestas**. Si en cualquier momento queda un solo jugador, gana el pozo sin mostrar.

### 2.2 Ronda de apuestas
Se habla de a uno, en sentido horario. Opciones:
- **Pasar** (*check*): no apostás. Solo si nadie apostó en esta ronda.
- **Apostar** (*bet*): poner fichas. Mínimo: la ciega grande.
- **Igualar** (*call*): poner lo mismo que la apuesta más alta.
- **Subir** (*raise*): igualar y poner más encima. La subida mínima es igual a la última apuesta o subida de esa ronda (si apostaron 4, para subir tenés que llevarlo al menos a 8).
- **Retirarse** (*fold*): tirás tus cartas boca abajo y perdés lo que ya pusiste.
- **All-in:** apostar todas tus fichas. Siempre se puede, aunque sea menos que lo que hay que igualar.

La ronda termina cuando todos los que siguen pusieron lo mismo (o pasaron todos). En el pre-flop, la ciega grande puede **subir** si nadie subió antes ("opción de la ciega grande").

**No Limit:** se puede apostar cualquier cantidad hasta todas tus fichas. (Ver §5.4 para *Pot Limit* y *Limit*.)

### 2.3 All-in y pozos secundarios
Si alguien va all-in con menos fichas que otros, **solo puede ganar de cada rival lo mismo que puso**. Lo que los demás apuesten por encima va a un **pozo secundario** que se disputan solo ellos.
Ejemplo: A tiene 20 y va all-in; B y C igualan 20 y después apuestan 50 más cada uno. Pozo principal: 60 (A, B y C). Pozo secundario: 100 (solo B y C).

### 2.4 La muestra (*showdown*)
Si después del river quedan dos o más, se muestran las cartas. Muestra primero el último que apostó o subió en el river; si todos pasaron, el primero a la izquierda del botón. Cada uno arma **la mejor mano de 5 cartas** con cualquier combinación de sus 2 cartas y las 5 comunitarias (puede usar 2, 1 o ninguna de las suyas: si la mejor mano es la mesa, "juega la mesa").
Quien tiene la mejor mano se lleva el pozo. Empate exacto: se reparte (si sobra una ficha impar, va al primero a la izquierda del botón).

## 3. Ranking de manos (de mayor a menor)

| # | Mano | Qué es | Ejemplo |
|---|---|---|---|
| 1 | **Escalera real** | A-K-Q-J-10 del mismo palo | A♠ K♠ Q♠ J♠ 10♠ |
| 2 | **Escalera de color** | 5 seguidas del mismo palo | 9♥ 8♥ 7♥ 6♥ 5♥ |
| 3 | **Póker** | 4 del mismo valor | Q Q Q Q 7 |
| 4 | **Full** | Trío + par | 8 8 8 K K |
| 5 | **Color** | 5 del mismo palo, no seguidas | A♦ J♦ 9♦ 6♦ 3♦ |
| 6 | **Escalera** | 5 seguidas de cualquier palo | 10 9 8 7 6 |
| 7 | **Trío** (pierna) | 3 del mismo valor | 7 7 7 K 2 |
| 8 | **Doble par** | Dos pares | J J 4 4 A |
| 9 | **Par** | 2 del mismo valor | 10 10 A 8 3 |
| 10 | **Carta alta** | Nada de lo anterior | A Q 9 6 2 |

### Desempates
- Misma categoría: gana el valor más alto de lo que forma la mano (trío de K le gana a trío de 9; en el full manda el trío, después el par).
- Si eso empata, deciden las cartas sueltas (**kickers**) de mayor a menor, siempre contando solo 5 cartas en total.
- Doble par: primero el par más alto, después el segundo, después el kicker.
- Escalera: manda la carta más alta. A-2-3-4-5 es la escalera más baja (vale 5). No hay escaleras "de vuelta" (Q-K-A-2-3 no vale).
- Color: se comparan las 5 cartas de mayor a menor.
- Los palos nunca desempatan: si todo es igual, se reparte.

## 4. Fin de la partida

### Torneo casero (estructura sugerida, 100 fichas por jugador)
| Nivel | Ciegas | Nivel | Ciegas |
|---|---|---|---|
| 1 | 1 / 2 | 5 | 5 / 10 |
| 2 | 2 / 4 | 6 | 8 / 16 |
| 3 | 3 / 6 | 7 | 10 / 20 |
| 4 | 4 / 8 | 8 | 15 / 30 |

- Las ciegas suben cada **15 minutos** (o cada 10 manos si no hay reloj).
- Quien se queda sin fichas queda eliminado. El último en pie gana.
- Si se pone plata, un reparto típico es 70 % al primero y 30 % al segundo (con 6 o más).
- Para cerrar antes: al llegar a la hora pactada se cuentan fichas y gana el que más tiene.

### Mesa de cash
Ciegas fijas (1/2). Se juega hasta una hora acordada; cada uno compara sus fichas con lo que compró.

## 5. Variantes

### 5.1 Five Card Draw (póker cerrado o "de cambio")
El clásico de las películas y de las mesas de familia.
- **2 a 6 jugadores.** Cada uno pone una **apuesta inicial** (*ante*, ej. 1 ficha) o se usan ciegas como en Hold'em.
- Se reparten **5 cartas boca abajo** a cada uno. No hay cartas comunitarias.
- **1.ª ronda de apuestas**, empezando a la izquierda del repartidor (o de la ciega grande).
- **Cambio:** cada uno, en orden, descarta de **0 a 3 cartas** y recibe la misma cantidad del mazo (se acepta hasta 4 si te quedás con un As y lo mostrás). Si el mazo no alcanza, se mezclan los descartes.
- **2.ª ronda de apuestas**, empieza el primero activo a la izquierda del repartidor.
- Muestra y gana la mejor mano de 5.
- Regla casera común: **"jotas o mejor para abrir"**: para hacer la primera apuesta hay que tener par de J o mejor. Si nadie abre, se vuelve a repartir y el pozo se acumula.
- Se suele jugar con **límite** (apuestas fijas) o *Pot Limit*.

### 5.2 Omaha
Como Hold'em (mismas calles, ciegas y ronda de apuestas), con dos cambios:
- Cada uno recibe **4 cartas propias** en vez de 2.
- En la muestra hay que usar **exactamente 2 de tus 4 cartas y exactamente 3 de la mesa**. Ni más ni menos. (Si tenés 4 corazones en la mano y hay 1 corazón en la mesa, **no** tenés color.)
- 2 a 8 jugadores (con 10 no alcanzan las cartas cómodas). Se juega casi siempre **Pot Limit** (PLO): la apuesta máxima es el tamaño del pozo.
- Las manos ganadoras son mucho más altas que en Hold'em: un trío o doble par suele perder.

### 5.3 Otras variantes conocidas (no detalladas)
- **Seven Card Stud:** sin cartas comunitarias; cada uno recibe 7 cartas (algunas boca arriba) a lo largo de 5 rondas y arma la mejor de 5.
- **Hi-Lo / Omaha 8:** el pozo se reparte entre la mano más alta y la más baja.
- **Póker con comodines:** en casa a veces se agregan los 2 comodines como cartas libres; aparece el **"quintilla"** (5 iguales) arriba de la escalera real.

### 5.4 Tipos de límite
| Tipo | Cuánto se puede apostar |
|---|---|
| **No Limit** | Cualquier cantidad hasta todas tus fichas |
| **Pot Limit** | Hasta el tamaño del pozo (contando lo que tenés que igualar) |
| **Limit** | Montos fijos: la apuesta chica en pre-flop y flop, la grande (doble) en turn y river; máx. 3 subidas por ronda |

## 6. Decisiones (qué se eligió y por qué)

- **Base Texas Hold'em No Limit** (Santi confirmó Hold'em el 12/12/2026): es la que juegan en su mesa y la más conocida; Draw y Omaha quedan como variantes.
- **Formato torneo casero con 100 fichas y ciegas 1/2** (Claude): números chicos para que se pueda jugar con porotos y anotar en papel; ~50 ciegas grandes por jugador al empezar es cómodo para jugar sin que termine enseguida.
- **Estructura de ciegas cada 15 min** (Claude): pensada para que un torneo de 6 dure ~1 h 30. Pendiente de probar.
- **Desempates y reglas de muestra** según el reglamento estándar de póker (TDA / reglas de casino); no se tocaron.
- **No se adapta al mazo español:** el póker necesita 4 palos de 13 con orden fijo; con la española (40/48) cambian las probabilidades y el ranking. Se deja como idea a futuro si Santi la quiere.

### Pendiente de prueba / preguntas para Santi
- ¿Torneo o cash? ¿Fichas propias o porotos?
- Duración real del torneo con la estructura de ciegas sugerida.

## 7. Material e impresión
- **PDF:** `imprimibles/poker-imprimibles.pdf`, 4 hojas A4, imprimir al **100 %** y cortar por las marcas (tarjetas póker 63 × 88 mm):
  1. Reglas (9): portada, ranking, desempates, una mano, apuestas, all-in y muestra, fichas, torneo, variantes.
  2. Dorsos de la hoja 1 (doble faz, girar por el borde largo).
  3. Ranking de manos ×9: una ayuda de mesa por jugador.
  4. Dorsos de la hoja 3.
- `poker-sueltas.pdf`: una tarjeta por página, para importar a Canva y retocar.
- Estilo Piltrafa **Nº 03**: acento verde paño `#1E5A43`, rojo `#B8322E` para corazones y diamantes, títulos Fraunces y texto Inter. Regenerar: `python3 imprimibles/generar.py` (necesita Chrome).
- Opcional a futuro: **planilla de saldos** A4 para jugar sin fichas.
