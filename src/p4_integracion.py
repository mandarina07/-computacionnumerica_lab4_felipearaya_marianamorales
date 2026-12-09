import csv
from pathlib import Path
import matplotlib.pyplot as plt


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


# 5. Newton-Cotes n = 4
def newton_cotes(x, y, h):
    volumenes = []
    for i in range(0, len(x) - 1, 4):
        volumen = (2 * h / 45) * (
            7 * y[i]
            + 32 * y[i + 1]
            + 12 * y[i + 2]
            + 32 * y[i + 3]
            + 7 * y[i + 4]
        )
        volumenes.append(volumen)
    total = sum(volumenes)
    return volumenes, total


# 6. Exceso de volumen
def calcular_exceso(total_s13, caudal_base, dias, h):
    volumen_base = caudal_base * dias * h
    volumen_exceso = total_s13 - volumen_base
    capacidad_colbun = 1544 * 1e6
    porcentaje = (volumen_exceso / capacidad_colbun) * 100
    return volumen_base, volumen_exceso, porcentaje


# 7. Guardar tablas
def guardar_tabla(volumenes, paso, ruta):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["Inicio_dia", "Fin_dia", "Volumen_Mm3"])
        for i in range(len(volumenes)):
            escritor.writerow([
                i * paso,
                (i + 1) * paso,
                f"{volumenes[i] / 1e6:.4f}"
            ])


# 8. Generar graficos
def generar_graficos(x, y, totales, carpeta):
    # Grafico del caudal
    plt.figure(figsize=(9, 5))
    plt.plot(x, y, marker="o")
    plt.fill_between(x, y, alpha=0.2)
    plt.title("Caudal del rio Maule")
    plt.xlabel("Tiempo (dias)")
    plt.ylabel("Caudal (m3/s)")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(carpeta / "caudal_maule.png", dpi=200)
    plt.close()
    # Comparacion de los metodos
    metodos = ["Trapecio", "Simpson 1/3",
               "Simpson 3/8", "Newton-Cotes"]
    valores = [v / 1e6 for v in totales]
    plt.figure(figsize=(9, 5))
    barras = plt.bar(metodos, valores)
    plt.bar_label(barras, fmt="%.4f")
    plt.title("Comparacion de metodos de integracion")
    plt.ylabel("Volumen (Mm3)")
    plt.ylim(0, max(valores) * 1.15)
    plt.tight_layout()
    plt.savefig(carpeta / "comparacion_metodos.png", dpi=200)
    plt.close()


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
    # P4.4 - Newton-Cotes n = 4
    print("\nP4.4 - NEWTON-COTES N = 4\n")
    volumenes_nc, total_nc = newton_cotes(x, y, h)
    for i in range(len(volumenes_nc)):
        inicio = x[4 * i]
        fin = x[4 * i + 4]
        print(
            f"[{inicio}, {fin}]: "
            f"{volumenes_nc[i] / 1e6:.4f} Mm3"
        )
    print(f"\nVolumen total: {total_nc / 1e6:.4f} Mm3")
    # P4.5 - Exceso de volumen
    print("\nP4.5 - EXCESO DE VOLUMEN\n")
    caudal_base = datos[-1]
    dias = 12
    volumen_base, volumen_exceso, porcentaje = calcular_exceso(
        total_s13, caudal_base, dias, h
    )
    print(f"Caudal base: {caudal_base:.4f} m3/s")
    print(f"Volumen Simpson 1/3: {total_s13 / 1e6:.4f} Mm3")
    print(f"Volumen base: {volumen_base / 1e6:.4f} Mm3")
    print(f"Volumen en exceso: {volumen_exceso / 1e6:.4f} Mm3")
    print(f"Capacidad de Colbun: 1544.0000 Mm3")
    print(f"Porcentaje equivalente: {porcentaje:.4f} %")
    # Generar archivos de resultados
    carpeta = Path(__file__).resolve().parent.parent / "results" / "p4"
    carpeta.mkdir(parents=True, exist_ok=True)
    # Guardar tablas
    guardar_tabla(volumenes, 1, carpeta / "trapecio.csv")
    guardar_tabla(volumenes_s13, 2, carpeta / "simpson_13.csv")
    guardar_tabla(volumenes_s38, 3, carpeta / "simpson_38.csv")
    guardar_tabla(volumenes_nc, 4, carpeta / "newton_cotes.csv")
    # Guardar resultados finales
    with open(carpeta / "resultados.csv", "w",
              newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["Resultado", "Valor", "Unidad"])
        escritor.writerow(["Trapecio", f"{total / 1e6:.4f}", "Mm3"])
        escritor.writerow(["Simpson 1/3", f"{total_s13 / 1e6:.4f}", "Mm3"])
        escritor.writerow(["Simpson 3/8", f"{total_s38 / 1e6:.4f}", "Mm3"])
        escritor.writerow(["Newton-Cotes", f"{total_nc / 1e6:.4f}", "Mm3"])
        escritor.writerow(["Volumen base", f"{volumen_base / 1e6:.4f}", "Mm3"])
        escritor.writerow(["Volumen exceso", f"{volumen_exceso / 1e6:.4f}", "Mm3"])
        escritor.writerow(["Porcentaje Colbun", f"{porcentaje:.4f}", "%"])
    # Generar graficos
    generar_graficos(
        x, y,
        [total, total_s13, total_s38, total_nc],
        carpeta
    )
    print("\nArchivos de resultados generados correctamente.")