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


# 3. Regla de Simpson 1/3
def simpson_13(x, y, h):
    volumenes = []
    for i in range(0, len(x) - 1, 2):
        volumen = (h / 3) * (
            y[i] + 4 * y[i + 1] + y[i + 2]
        )
        volumenes.append(volumen)
    total = sum(volumenes)
    return volumenes, total


# 4. Regla de Simpson 3/8
def simpson_38(x, y, h):
    volumenes = []
    for i in range(0, len(x) - 1, 3):
        volumen = (3 * h / 8) * (
            y[i] + 3 * y[i + 1]
            + 3 * y[i + 2] + y[i + 3]
        )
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
    # P4.2 - Regla de Simpson 1/3
    print("\nP4.2 - REGLA DE SIMPSON 1/3\n")
    volumenes_s13, total_s13 = simpson_13(x, y, h)
    for i in range(len(volumenes_s13)):
        inicio = x[2 * i]
        fin = x[2 * i + 2]
        print(
            f"[{inicio}, {fin}]: "
            f"{volumenes_s13[i] / 1e6:.4f} Mm3"
        )
    print(f"\nVolumen total: {total_s13 / 1e6:.4f} Mm3")
    # P4.3 - Regla de Simpson 3/8
    print("\nP4.3 - REGLA DE SIMPSON 3/8\n")
    volumenes_s38, total_s38 = simpson_38(x, y, h)
    for i in range(len(volumenes_s38)):
        inicio = x[3 * i]
        fin = x[3 * i + 3]
        print(
            f"[{inicio}, {fin}]: "
            f"{volumenes_s38[i] / 1e6:.4f} Mm3"
        )
    print(f"\nVolumen total: {total_s38 / 1e6:.4f} Mm3")