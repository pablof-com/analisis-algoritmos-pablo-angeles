"""Ejercicio 1: prueba de primalidad de Miller-Rabin para n = 561 (Análisis de Algoritmos, SI3337)."""


def descomponer(n):
    """Devuelve (r, d) tales que n - 1 = 2^r * d, con d impar."""
    r, d = 0, n - 1
    while d % 2 == 0:
        d //= 2
        r += 1
    return r, d


def ronda(n, a):
    """Ejecuta una ronda con la base a. Devuelve (superada, pasos)."""
    r, d = descomponer(n)
    x = pow(a, d, n)
    pasos = [x]
    if x in (1, n - 1):
        return True, pasos
    for _ in range(r - 1):
        x = pow(x, 2, n)
        pasos.append(x)
        if x == n - 1:
            return True, pasos
    return False, pasos


def miller_rabin(n, bases):
    """Devuelve 'compuesto' con la base que lo demuestra, o 'probablemente primo'."""
    for a in bases:
        superada, _ = ronda(n, a)
        if not superada:
            return "compuesto", a
    return "probablemente primo", None


if __name__ == "__main__":
    n = 561
    r, d = descomponer(n)
    print(f"n = {n}: n - 1 = 2^{r} * {d}")
    superada, pasos = ronda(n, 2)
    print("Base a = 2")
    print("x0 = 2^d mod n =", pasos[0])
    for i, x in enumerate(pasos[1:], start=1):
        print(f"x{i} = {pasos[i-1]}^2 mod {n} = {x}")
    print("Resultado de la ronda:", "superada" if superada else "fallida (testigo de compuesto)")
    print("Veredicto con bases 2, 3, 5:", miller_rabin(n, [2, 3, 5]))
    print("Control con n = 97 (primo):", miller_rabin(97, [2, 3, 5]))
