"""Ejercicio 3: planificación de tareas unitarias con plazos (Análisis de Algoritmos, SI3337)."""
from itertools import combinations

# (encargo, plazo en días, ganancia en soles)
TAREAS = [("C", 3, 70), ("A", 2, 60), ("B", 1, 45), ("D", 1, 40), ("E", 2, 30)]


def voraz(tareas):
    """Ordena por ganancia decreciente y asigna cada tarea a la ranura libre más tardía."""
    d_max = max(d for _, d, _ in tareas)
    libre = [None] * (d_max + 1)
    aceptadas, rechazadas = [], []
    for nombre, d, g in sorted(tareas, key=lambda t: -t[2]):
        for s in range(d, 0, -1):
            if libre[s] is None:
                libre[s] = nombre
                aceptadas.append((nombre, s, g))
                break
        else:
            rechazadas.append((nombre, d, g))
    return aceptadas, rechazadas, sum(g for _, _, g in aceptadas)


def factible(conjunto):
    """Un conjunto de tareas unitarias es factible si, para cada t, hay como máximo t tareas con plazo ≤ t."""
    d_max = max(d for _, d, _ in conjunto)
    return all(sum(1 for _, d, _ in conjunto if d <= t) <= t for t in range(1, d_max + 1))


if __name__ == "__main__":
    aceptadas, rechazadas, total = voraz(TAREAS)
    print("Asignación voraz:")
    for nombre, dia, g in sorted(aceptadas, key=lambda t: t[1]):
        print(f"  {nombre}: día {dia}, ganancia S/ {g}")
    for nombre, d, g in rechazadas:
        print(f"  {nombre}: rechazada (plazo {d}, sin ranura libre)")
    print(f"Ganancia total: S/ {total}")

    mejor, mejor_g = None, -1
    for k in range(1, len(TAREAS) + 1):
        for conj in combinations(TAREAS, k):
            if factible(conj):
                g = sum(t[2] for t in conj)
                if g > mejor_g:
                    mejor, mejor_g = [t[0] for t in conj], g
    print(f"Verificación por enumeración: máximo factible = S/ {mejor_g} con {mejor}")
