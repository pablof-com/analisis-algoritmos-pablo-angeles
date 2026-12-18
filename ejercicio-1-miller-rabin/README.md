# Ejercicio 1: Miller-Rabin (Unidad IV, algoritmos probabilísticos)

## Problema
Decidir si un entero impar `n` es primo con una probabilidad de error acotada. El test se usa para generar claves RSA y en certificados TLS.

## Idea
El test de Fermat declara primo a 561 con base 2, porque 2^560 ≡ 1 (mod 561). Sin embargo, 561 = 3 · 11 · 17. Miller-Rabin busca una raíz cuadrada de 1 distinta de ±1: si la encuentra, el número es compuesto.

## Procedimiento
1. Escribir n − 1 = 2^r · d con d impar.
2. Elegir una base a en [2, n − 2] y calcular x = a^d mod n.
3. Si x = 1 o x = n − 1, la ronda se supera.
4. Si no, elevar x al cuadrado hasta r − 1 veces. Si aparece n − 1, la ronda se supera.
5. Si nunca aparece n − 1, n es compuesto. Si todas las rondas se superan, n es probablemente primo.

## Ejemplo: n = 561
- n − 1 = 560 = 2^4 · 35, entonces r = 4 y d = 35. Base a = 2.
- x0 = 2^35 mod 561 = 263
- x1 = 263^2 mod 561 = 166
- x2 = 166^2 mod 561 = 67
- x3 = 67^2 mod 561 = 1

El valor 67 no es ±1 y su cuadrado es 1, así que es un testigo de compuesto. Conclusión: 561 es compuesto.

## Complejidad
O(k · log^3 n) para k rondas, con multiplicación clásica. El error es como máximo 4^(−k).

## Ejecutar
```bash
python3 miller_rabin.py
```
