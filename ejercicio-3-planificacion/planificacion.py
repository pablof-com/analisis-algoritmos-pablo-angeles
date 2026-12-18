# (encargo, plazo en días, ganancia en soles)
TAREAS = [("C", 3, 70), ("A", 2, 60), ("B", 1, 45), ("D", 1, 40), ("E", 2, 30)]


def planificar(tareas):
    """Asigna cada tarea, en orden de ganancia, a la ranura libre más tardía antes de su plazo."""
    ocupados = set()
    total = 0
    for nombre, plazo, ganancia in sorted(tareas, key=lambda t: -t[2]):
        dia = next((d for d in range(plazo, 0, -1) if d not in ocupados), None)
        if dia is None:
            print(f"{nombre}: rechazada")
        else:
            ocupados.add(dia)
            total += ganancia
            print(f"{nombre}: día {dia} (S/ {ganancia})")
    return total


if __name__ == "__main__":
    print(f"Ganancia total: S/ {planificar(TAREAS)}")
