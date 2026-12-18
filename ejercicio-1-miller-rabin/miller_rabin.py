def miller_rabin(n, a):
    """Devuelve True si n pasa la prueba con la base a (posible primo)."""
    r, d = 0, n - 1
    while d % 2 == 0:
        d //= 2
        r += 1
    x = pow(a, d, n)
    print(f"a^d mod n = {x}")
    if x == 1 or x == n - 1:
        return True
    for _ in range(r - 1):
        x = pow(x, 2, n)
        print(f"x^2 mod n = {x}")
        if x == n - 1:
            return True
    return False


if __name__ == "__main__":
    n, a = 561, 2
    if miller_rabin(n, a):
        print(f"{n} es probablemente primo")
    else:
        print(f"{n} es compuesto: la base {a} lo demuestra")
