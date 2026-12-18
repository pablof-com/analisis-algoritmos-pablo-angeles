"""Ejercicio 2: codificación de Huffman para la palabra CHIRIMOYA (Análisis de Algoritmos, SI3337)."""
import heapq
import math
from collections import Counter


def huffman(texto):
    """Devuelve (codigos, frecuencias) con el código prefijo de Huffman."""
    frec = Counter(texto)
    heap = [(f, i, letra) for i, (letra, f) in enumerate(sorted(frec.items()))]
    heapq.heapify(heap)
    contador = len(heap)
    while len(heap) > 1:
        f1, _, n1 = heapq.heappop(heap)
        f2, _, n2 = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, contador, (n1, n2)))
        contador += 1
    codigos = {}

    def recorrer(nodo, prefijo):
        if isinstance(nodo, tuple):
            recorrer(nodo[0], prefijo + "0")
            recorrer(nodo[1], prefijo + "1")
        else:
            codigos[nodo] = prefijo or "0"

    recorrer(heap[0][2], "")
    return codigos, frec


if __name__ == "__main__":
    texto = "CHIRIMOYA"
    codigos, frec = huffman(texto)
    print(f"Palabra: {texto} ({len(texto)} letras)")
    print(f"{'Símbolo':<8}{'Frecuencia':<12}{'Código':<10}{'Bits'}")
    total = 0
    for letra in sorted(frec, key=lambda s: (len(codigos[s]), s)):
        bits = frec[letra] * len(codigos[letra])
        total += bits
        print(f"{letra:<8}{frec[letra]:<12}{codigos[letra]:<10}{bits}")
    print("Total con Huffman:", total, "bits")
    bits_fijos = len(texto) * math.ceil(math.log2(len(frec)))
    print("Total con código fijo:", bits_fijos, "bits")
    n = len(texto)
    entropia = -sum((f / n) * math.log2(f / n) for f in frec.values())
    print(f"Entropía de Shannon: {entropia:.3f} bits por símbolo")
    print(f"Longitud media Huffman: {total / n:.2f} bits por símbolo")
