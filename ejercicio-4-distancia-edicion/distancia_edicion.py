def distancia_edicion(a, b):
    """Devuelve la distancia de Levenshtein entre las cadenas a y b."""
    D = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        D[i][0] = i
    for j in range(len(b) + 1):
        D[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                D[i][j] = D[i - 1][j - 1]
            else:
                D[i][j] = 1 + min(D[i - 1][j - 1], D[i - 1][j], D[i][j - 1])
    return D[len(a)][len(b)]


if __name__ == "__main__":
    print("Distancia entre PAITA y PIURA:", distancia_edicion("PAITA", "PIURA"))
