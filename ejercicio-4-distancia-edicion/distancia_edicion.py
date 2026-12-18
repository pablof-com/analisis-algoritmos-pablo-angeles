"""Ejercicio 4: distancia de edición (Levenshtein) entre PAITA y PIURA (Análisis de Algoritmos, SI3337)."""


def matriz(a, b):
    """Calcula la matriz D de programación dinámica."""
    m, n = len(a), len(b)
    D = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        D[i][0] = i
    for j in range(n + 1):
        D[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                D[i][j] = D[i - 1][j - 1]
            else:
                D[i][j] = 1 + min(D[i - 1][j - 1], D[i - 1][j], D[i][j - 1])
    return D


def alineacion(a, b, D):
    """Reconstruye las operaciones retrocediendo desde la esquina inferior derecha."""
    i, j = len(a), len(b)
    ops = []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and a[i - 1] == b[j - 1] and D[i][j] == D[i - 1][j - 1]:
            i, j = i - 1, j - 1
            ops.append(f"{a[i]} = {b[j]}")
        elif i > 0 and j > 0 and D[i][j] == D[i - 1][j - 1] + 1:
            i, j = i - 1, j - 1
            ops.append(f"sustituir {a[i]} por {b[j]}")
        elif i > 0 and D[i][j] == D[i - 1][j] + 1:
            i -= 1
            ops.append(f"eliminar {a[i]}")
        else:
            j -= 1
            ops.append(f"insertar {b[j]}")
    return ops[::-1]


if __name__ == "__main__":
    a, b = "PAITA", "PIURA"
    D = matriz(a, b)
    cabecera = ["∅"] + list(b)
    print("      " + "".join(f"{c:>4}" for c in cabecera))
    filas = ["∅"] + list(a)
    for fila, valores in zip(filas, D):
        print(f"{fila:>5} " + "".join(f"{v:>4}" for v in valores))
    print("Distancia de edición:", D[len(a)][len(b)])
    print("Alineación:")
    for op in alineacion(a, b, D):
        print("  ", op)
