import csv
from pathlib import Path


# 1. Lectura de datos
def leer_datos():
    ruta = Path(__file__).resolve().parent.parent / "data" / "caudal_maule.csv"
    datos = {}
    with open(ruta, "r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            tiempo = int(fila["t_dias"])
            caudal = float(fila["Q_m3_s"])
            datos[tiempo] = caudal
    return datos


# 2. Regla del Trapecio
def trapecio(x, y, h):
    volumenes = []
    for i in range(len(x) - 1):
        volumen = (h / 2) * (y[i] + y[i + 1])
        volumenes.append(volumen)
    total = sum(volumenes)
    return volumenes, total


# Programa principal
if __name__ == "__main__":
    datos = leer_datos()
    x = list(range(13))
    y = [datos[t] for t in x]
    h = 86400
    # P4.1 - Regla del Trapecio
    print("\nP4.1 - REGLA DEL TRAPECIO\n")
    volumenes, total = trapecio(x, y, h)
    for i in range(len(volumenes)):
        print(
            f"[{x[i]}, {x[i + 1]}]: "
            f"{volumenes[i] / 1e6:.4f} Mm3"
        )
    print(f"\nVolumen total: {total / 1e6:.4f} Mm3")