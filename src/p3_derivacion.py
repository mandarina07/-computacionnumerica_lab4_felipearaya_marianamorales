import csv
from pathlib import Path
from datetime import datetime, timedelta
import numpy as np
import matplotlib.pyplot as plt


# 1. Lectura de datos
def leer_datos(archivo):
    nombres = {
        "caudal": "caudal_maule.csv",
        "lluvia": "lluvia_talca.csv",
        "lluvia_adicional": "lluvia_talca_adicional.csv"
    }

    ruta = Path(__file__).resolve().parent.parent / "data" / nombres[archivo]
    datos = {}

    with open(ruta, "r", encoding="utf-8") as archivo_csv:
        lector = csv.DictReader(archivo_csv)
        for fila in lector:
            if archivo == "caudal":
                tiempo = int(fila["t_dias"])
                valor = float(fila["Q_m3_s"])
            else:
                if fila["P_mm"] == "":
                    continue
                tiempo = int(fila["t_h"])
                valor = float(fila["P_mm"])
            datos[tiempo] = valor
    return datos


# 2. Calculo de derivada central
def derivada_central(datos, tiempos, h):
    resultados = []
    for t in tiempos:
        if t - h not in datos or t + h not in datos:
            raise ValueError(
                f"Faltan datos para calcular la derivada en t = {t}, h = {h}"
            )
        derivada = (datos[t + h] - datos[t - h]) / (2 * h)
        resultados.append((t, derivada))
    return resultados


# 3. Mostrar tabla de derivadas
def mostrar_tabla_derivadas(nombre, resultados, unidad):
    print(f"\nTABLA DE DERIVADAS - {nombre}")
    print(f"{'Tiempo':>12} {'Derivada':>15}")
    for t, derivada in resultados:
        print(f"{t:12} {derivada:15.6f} {unidad}")


# 4. Analisis de intensidad de lluvia
def analizar_lluvia(datos):
    tiempos = [6, 18, 30, 54, 78]

    # P3.1 - Derivada central con h = 3 horas
    resultados_h3 = derivada_central(datos, tiempos, 3)

    mostrar_tabla_derivadas(
        "LLUVIA (h = 3)",
        resultados_h3,
        "mm/h"
    )

    # Buscar la mayor intensidad
    t_max, intensidad_max = max(
        resultados_h3,
        key=lambda resultado: resultado[1]
    )

    fecha_max = datetime(2023, 6, 22) + timedelta(hours=t_max)

    print("\nP3.1 - MAYOR INTENSIDAD")
    print(f"Instante: t = {t_max} horas")
    print(f"Fecha: {fecha_max.strftime('%d-%m-%Y %H:%M')}")
    print(f"Intensidad maxima: {intensidad_max:.6f} mm/h")

    return resultados_h3, (t_max, intensidad_max)


# 5. Comparacion de derivadas con distintos pasos
def comparar_derivadas(datos, resultados_h3):
    # P3.2 - Derivada en t = 78 con h = 1 hora
    resultado_h1 = derivada_central(datos, [78], 1)
    intensidad_h1 = resultado_h1[0][1]

    intensidad_h3 = next(
        derivada for t, derivada in resultados_h3 if t == 78
    )

    diferencia = abs(intensidad_h1 - intensidad_h3)

    print("\nP3.2 - COMPARACION EN t = 78")
    print(f"Derivada con h = 3: {intensidad_h3:.6f} mm/h")
    print(f"Derivada con h = 1: {intensidad_h1:.6f} mm/h")
    print(f"Diferencia: {diferencia:.6f} mm/h")

    print("\nINTERPRETACION")
    print(
        "El paso h = 1 utiliza datos mas cercanos al instante "
        "evaluado y representa mejor la variacion local."
    )

    return intensidad_h1, intensidad_h3


# 6. Conversion de intensidad a volumen de agua
def convertir_volumen(intensidad, area_km2):
    # 1 mm sobre 1 km2 equivale a 1000 m3
    volumen = intensidad * area_km2 * 1000

    return volumen


# 7. Analisis de variacion del caudal
def analizar_caudal(datos):
    tiempos = [1, 2, 3, 4, 5, 6, 7]

    # P3.4 - Derivada central con h = 1 dia
    resultados = derivada_central(datos, tiempos, 1)

    mostrar_tabla_derivadas(
        "RIO MAULE (h = 1 dia)",
        resultados,
        "(m3/s)/dia"
    )

    # Mayor subida y mayor bajada
    subida = max(resultados, key=lambda resultado: resultado[1])
    bajada = min(resultados, key=lambda resultado: resultado[1])

    fecha_subida = datetime(2023, 6, 22) + timedelta(days=subida[0])
    fecha_bajada = datetime(2023, 6, 22) + timedelta(days=bajada[0])

    print("\nP3.4 - COMPORTAMIENTO DEL RIO")
    print(
        f"Mayor subida: {fecha_subida.strftime('%d-%m-%Y')} "
        f"({subida[1]:.6f} (m3/s)/dia)"
    )
    print(
        f"Mayor bajada: {fecha_bajada.strftime('%d-%m-%Y')} "
        f"({bajada[1]:.6f} (m3/s)/dia)"
    )

    # Buscar cambios de signo
    print("\nCAMBIOS DE SIGNO DE Q'(t)")

    for i in range(len(resultados) - 1):
        t1, q1 = resultados[i]
        t2, q2 = resultados[i + 1]

        if q1 * q2 < 0:
            fecha1 = datetime(2023, 6, 22) + timedelta(days=t1)
            fecha2 = datetime(2023, 6, 22) + timedelta(days=t2)

            print(
                f"Q'(t) cambia de signo entre "
                f"{fecha1.strftime('%d-%m-%Y')} y "
                f"{fecha2.strftime('%d-%m-%Y')}."
            )

    print("\nRELACION CON EL PEAK DE P2")
    print(
        "El cambio de signo de Q'(t) indica que el caudal "
        "pasa de aumentar a disminuir, lo que coincide "
        "con el peak estimado mediante interpolacion en P2."
    )

    return resultados


# 8. Guardar resultados
def guardar_resultados(ruta, resultados):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        escritor.writerow(["Resultado", "Valor", "Unidad"])

        for nombre, valor, unidad in resultados:
            if isinstance(valor, (int, float, np.number)):
                valor = f"{valor:.6f}"

            escritor.writerow([nombre, valor, unidad])


# 9. Graficar derivadas
def generar_graficos(lluvia, caudal, carpeta):
    # Grafico de intensidad de lluvia
    tiempos_p = [t for t, valor in lluvia]
    valores_p = [valor for t, valor in lluvia]

    plt.figure(figsize=(9, 5))
    plt.plot(tiempos_p, valores_p, marker="o", label="P'(t)")
    plt.xlabel("Tiempo (horas)")
    plt.ylabel("Intensidad (mm/h)")
    plt.title("Intensidad de lluvia en Talca")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(carpeta / "intensidad_lluvia.png", dpi=200)
    plt.close()

    # Grafico de variacion del caudal
    tiempos_q = [t for t, valor in caudal]
    valores_q = [valor for t, valor in caudal]

    plt.figure(figsize=(9, 5))
    plt.plot(tiempos_q, valores_q, marker="o", label="Q'(t)")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.xlabel("Tiempo (dias)")
    plt.ylabel("Variacion del caudal ((m3/s)/dia)")
    plt.title("Tasa de variacion del caudal del rio Maule")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(carpeta / "variacion_caudal.png", dpi=200)
    plt.close()


# Programa principal
if __name__ == "__main__":
    # Cargar datos
    lluvia = leer_datos("lluvia")
    lluvia_adicional = leer_datos("lluvia_adicional")
    caudal = leer_datos("caudal")

    # Incorporar datos adicionales de lluvia
    lluvia.update(lluvia_adicional)

    # P3.1 - Intensidad de lluvia con h = 3
    print("\nP3.1 - INTENSIDAD DE LLUVIA")

    resultados_lluvia, mayor_intensidad = analizar_lluvia(lluvia)

    # P3.2 - Comparacion h = 1 y h = 3
    intensidad_h1, intensidad_h3 = comparar_derivadas(
        lluvia,
        resultados_lluvia
    )

    # P3.3 - Conversion a volumen de agua
    print("\nP3.3 - VOLUMEN DE AGUA SOBRE TALCA")

    AREA_TALCA_KM2 = 232 #km2

    volumen = convertir_volumen(
        mayor_intensidad[1],
        AREA_TALCA_KM2
    )

    print(f"Intensidad maxima: {mayor_intensidad[1]:.6f} mm/h")
    print(f"Area de Talca: {AREA_TALCA_KM2:.2f} km2")
    print(f"Volumen de agua: {volumen:.2f} m3/h")

    # P3.4 - Variacion del caudal
    print("\nP3.4 - VARIACION DEL CAUDAL")

    resultados_caudal = analizar_caudal(caudal)

    # Crear carpeta de resultados
    carpeta = Path(__file__).resolve().parent.parent / "results" / "p3"
    carpeta.mkdir(parents=True, exist_ok=True)

    # Guardar resultados principales
    resultados = [
        ("Mayor intensidad", mayor_intensidad[1], "mm/h"),
        ("Instante mayor intensidad", mayor_intensidad[0], "horas"),
        ("Derivada P'(78), h=1", intensidad_h1, "mm/h"),
        ("Derivada P'(78), h=3", intensidad_h3, "mm/h"),
        ("Volumen de agua", volumen, "m3/h"),
    ]

    for t, valor in resultados_caudal:
        resultados.append(
            (f"Q'({t})", valor, "(m3/s)/dia")
        )

    guardar_resultados(carpeta / "resultados.csv", resultados)

    # Guardar tablas de derivadas
    guardar_resultados(
        carpeta / "derivadas_lluvia.csv",
        [
            (f"P'({t})", valor, "mm/h")
            for t, valor in resultados_lluvia
        ]
    )

    guardar_resultados(
        carpeta / "derivadas_caudal.csv",
        [
            (f"Q'({t})", valor, "(m3/s)/dia")
            for t, valor in resultados_caudal
        ]
    )

    # Generar graficos
    generar_graficos(
        resultados_lluvia,
        resultados_caudal,
        carpeta
    )

    print("\nArchivos de resultados generados correctamente.")
