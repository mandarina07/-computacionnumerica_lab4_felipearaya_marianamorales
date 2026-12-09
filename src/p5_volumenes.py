import csv
from pathlib import Path
import numpy as np


# 1. Lectura de datos
def leer_datos():
    ruta = Path(__file__).resolve().parent.parent / "data" / "lluvia_talca.csv"

    datos = {}

    with open(ruta, "r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        for fila in lector:
            if fila["P_mm"] != "":
                tiempo = int(fila["t_h"])
                lluvia = float(fila["P_mm"])
                datos[tiempo] = lluvia

    return datos


# 2. Calculo de volumen
def calcular_volumen(lluvia_mm, area_km2):
    volumen_m3 = lluvia_mm * area_km2 * 1000
    piscinas = volumen_m3 / 2500

    return volumen_m3, piscinas


# 3. Volumen total de lluvia (inciso 1)
def analizar_volumen_total(datos):
    area_talca = 232

    lluvia_total = datos[96] - datos[0]

    volumen, piscinas = calcular_volumen(
        lluvia_total, area_talca
    )

    print("\n--- Inciso 1: Volumen total ---")
    print(f"Lluvia acumulada: {lluvia_total:.4f} mm")
    print(f"Volumen total: {volumen:.4f} m3")
    print(f"Piscinas olimpicas: {piscinas:.4f}")

    return lluvia_total, volumen, piscinas


# 4. Comparacion de lluvia diaria (inciso 2)
def analizar_lluvia_diaria(datos, p48_estimado):
    p24 = datos[24]
    p72 = datos[72]
    p48_real = 82.4

    # Lluvia diaria usando P(48) estimado
    lluvia_23_estimada = p48_estimado - p24
    lluvia_24_estimada = p72 - p48_estimado

    # Lluvia diaria usando P(48) real
    lluvia_23_real = p48_real - p24
    lluvia_24_real = p72 - p48_real

    # Diferencias entre estimacion y valor real
    cambio_23 = lluvia_23_real - lluvia_23_estimada
    cambio_24 = lluvia_24_real - lluvia_24_estimada

    print("\n--- Inciso 2: Lluvia diaria ---")

    print("\nUsando P(48) estimado:")
    print(f"23 de junio: {lluvia_23_estimada:.4f} mm")
    print(f"24 de junio: {lluvia_24_estimada:.4f} mm")

    print("\nUsando P(48) real:")
    print(f"23 de junio: {lluvia_23_real:.4f} mm")
    print(f"24 de junio: {lluvia_24_real:.4f} mm")

    print("\nCambios respecto a la estimacion:")
    print(f"23 de junio: {cambio_23:+.4f} mm")
    print(f"24 de junio: {cambio_24:+.4f} mm")

    return {
        "lluvia_23_estimada": lluvia_23_estimada,
        "lluvia_24_estimada": lluvia_24_estimada,
        "lluvia_23_real": lluvia_23_real,
        "lluvia_24_real": lluvia_24_real,
        "cambio_23": cambio_23,
        "cambio_24": cambio_24
    }


# 5. Guardar resultados
def guardar_resultados(volumen_total, piscinas, lluvia_diaria):
    ruta = Path(__file__).resolve().parent.parent / "results" / "p5"
    ruta.mkdir(parents=True, exist_ok=True)

    archivo = ruta / "resultados.csv"

    with open(archivo, "w", newline="", encoding="utf-8") as salida:
        escritor = csv.writer(salida)

        escritor.writerow(["Concepto", "Resultado", "Unidad"])

        escritor.writerow([
            "Volumen total", volumen_total, "m3"
        ])

        escritor.writerow([
            "Piscinas olimpicas", piscinas, "piscinas"
        ])

        for concepto, valor in lluvia_diaria.items():
            escritor.writerow([concepto, valor, "mm"])

    print(f"\nResultados guardados en: {archivo}")


# 6. Programa principal
if __name__ == "__main__":
    datos = leer_datos()

    # Reemplazar por el P(48) obtenido en la Pregunta 1
    P48_ESTIMADO = 82.9100 #mm


    lluvia_total, volumen, piscinas = analizar_volumen_total(datos)

    lluvia_diaria = analizar_lluvia_diaria(
        datos, P48_ESTIMADO
    )

    guardar_resultados(
        volumen,
        piscinas,
        lluvia_diaria
    )
