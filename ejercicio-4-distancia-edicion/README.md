# Ejercicio 4: Distancia de edición (Unidad III, programación dinámica)

## Problema
Calcular el mínimo número de inserciones, eliminaciones y sustituciones para transformar una cadena en otra (distancia de Levenshtein). Se usa en corrección ortográfica, búsqueda difusa y limpieza de datos.

## Recurrencia
- Casos base: D[i][0] = i y D[0][j] = j.
- Si a_i = b_j: D[i][j] = D[i−1][j−1].
- Si a_i ≠ b_j: D[i][j] = 1 + min(D[i−1][j−1], D[i−1][j], D[i][j−1]).

## Ejemplo: PAITA → PIURA

|   | ∅ | P | I | U | R | A |
|---|---|---|---|---|---|---|
| ∅ | 0 | 1 | 2 | 3 | 4 | 5 |
| P | 1 | 0 | 1 | 2 | 3 | 4 |
| A | 2 | 1 | 1 | 2 | 3 | 3 |
| I | 3 | 2 | 1 | 2 | 3 | 4 |
| T | 4 | 3 | 2 | 2 | 3 | 4 |
| A | 5 | 4 | 3 | 3 | 3 | 3 |

Ejemplo de celda: D[2][2] compara A con I. No coinciden, así que 1 + min(0, 1, 1) = 1.

## Alineación
P = P; A → I; I → U; T → R; A = A.

Distancia: 3.

## Complejidad
O(m · n) en tiempo y en espacio. Con dos filas basta O(min(m, n)) de espacio, pero entonces no se reconstruye la alineación.

## Ejecutar
```bash
python3 distancia_edicion.py
```
