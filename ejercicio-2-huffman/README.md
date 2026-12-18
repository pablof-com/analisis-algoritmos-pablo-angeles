# Ejercicio 2: Codificación de Huffman (Unidad II, algoritmos voraces)

## Problema
Asignar códigos binarios prefijos de longitud variable a los símbolos de un texto, de modo que el mensaje codificado tenga la longitud media mínima.

## Procedimiento
En cada paso se unen los dos nodos de menor peso bajo un nodo padre cuyo peso es la suma de ambos. Al final, se asigna 0 a la rama izquierda y 1 a la derecha.

## Ejemplo: CHIRIMOYA
La palabra tiene 9 letras; la I aparece dos veces.

| Paso | Unión | Peso |
|---|---|---|
| 1 | C + H | 2 |
| 2 | R + M | 2 |
| 3 | O + Y | 2 |
| 4 | A + (CH) | 3 |
| 5 | I + (RM) | 4 |
| 6 | (OY) + (ACH) | 5 |
| 7 | (IRM) + (OYACH) | 9 (raíz) |

Códigos obtenidos a mano: I = 00, R = 010, M = 011, O = 100, Y = 101, A = 110, C = 1110, H = 1111.

## Resultado
- Con Huffman: 2·2 + 5·3 + 2·4 = 27 bits.
- Con código fijo de 3 bits (8 símbolos distintos): 9 · 3 = 27 bits.
- Entropía ≈ 2,95 bits por símbolo; longitud media de Huffman = 3,00.

En este caso Huffman no reduce el tamaño, porque las frecuencias son casi uniformes. El programa puede asignar otros códigos si hay empates, pero la longitud total es la misma.

## Ejecutar
```bash
python3 huffman.py
```

## Nota sobre los códigos del programa
El programa desempata con un contador de creación de nodos, por lo que puede asignar códigos distintos a los calculados a mano. En la ejecución, la I recibe 3 bits (111) en lugar de 2 (00). Ambas asignaciones son árboles de Huffman válidos y dan 27 bits en total.
