# Ejercicio 3: Planificación de tareas con plazos (Unidad II, algoritmos voraces)

## Problema
Un taller de carpintería en Catacaos tiene cinco encargos. Cada encargo ocupa un día, tiene un plazo y una ganancia. Solo se gana si el encargo termina en su plazo. Se debe elegir el conjunto de encargos que maximice la ganancia.

| Encargo | Plazo (día) | Ganancia (S/) |
|---|---|---|
| C | 3 | 70 |
| A | 2 | 60 |
| B | 1 | 45 |
| D | 1 | 40 |
| E | 2 | 30 |

## Procedimiento (voraz)
1. Ordenar los encargos por ganancia decreciente.
2. Para cada encargo, asignar la ranura libre más tardía que no supere su plazo.
3. Si no hay ranura, rechazar el encargo.

## Resultado
| Encargo | Ranura | Decisión |
|---|---|---|
| C | Día 3 | Aceptado |
| A | Día 2 | Aceptado |
| B | Día 1 | Aceptado |
| D |: | Rechazado (día 1 ocupado) |
| E |: | Rechazado (días 1 y 2 ocupados) |

Ganancia total: S/ 175.

## Verificación
Se enumeran los conjuntos de tareas factibles. Un conjunto es factible si, para cada t, hay como máximo t tareas con plazo menor o igual que t. El máximo es S/ 175 con {C, A, B}. Otros conjuntos: {C, A, D} = 170; {C, A, E} = 160.

## Complejidad
O(n log n), dominado por el ordenamiento.

## Ejecutar
```bash
python3 planificacion.py
```
