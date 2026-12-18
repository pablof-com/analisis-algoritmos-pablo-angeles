import heapq
from collections import Counter


def huffman(texto):
    """Devuelve un diccionario {símbolo: código} con el algoritmo de Huffman."""
    heap = [(f, i, s) for i, (s, f) in enumerate(Counter(texto).items())]
    heapq.heapify(heap)
    cont = len(heap)
    while len(heap) > 1:
        f1, _, a = heapq.heappop(heap)
        f2, _, b = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, cont, (a, b)))
        cont += 1
    codigos = {}

    def recorrer(nodo, codigo):
        if isinstance(nodo, tuple):
            recorrer(nodo[0], codigo + "0")
            recorrer(nodo[1], codigo + "1")
        else:
            codigos[nodo] = codigo or "0"

    recorrer(heap[0][2], "")
    return codigos


if __name__ == "__main__":
    palabra = "CHIRIMOYA"
    codigos = huffman(palabra)
    bits = sum(len(codigos[c]) for c in palabra)
    print("Códigos:", codigos)
    print(f"Bits con Huffman: {bits}; con código fijo de 3 bits: {len(palabra) * 3}")
