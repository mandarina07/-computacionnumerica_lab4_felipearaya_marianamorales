import csv
from pathlib import Path
from datetime import datetime, timedelta
import numpy as np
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


# 2. Construccion de matriz de Vandermonde
def construir_vandermonde(x, grado):
    A = np.vander(x, grado + 1)
    return A


# 3. Resolucion del sistema AX = B
def resolver_vandermonde(x, y, grado):
    A = construir_vandermonde(x, grado)
    B = np.array(y, dtype=float)

    coeficientes = np.linalg.solve(A, B)

    return A, B, coeficientes


# 4. Mostrar sistema y polinomio
def mostrar_sistema(A, B, coeficientes):
    print("\nMATRIZ DE VANDERMONDE")
    print(A)

    print("\nVECTOR B")
    print(B)

    print("\nCOEFICIENTES DEL POLINOMIO")
    print(coeficientes)

    polinomio = np.poly1d(coeficientes)

    print("\nPOLINOMIO INTERPOLADOR")
    print(polinomio)


# 5. Construccion del polinomio de Lagrange
def lagrange(x, y):
    n = len(x)
    polinomio = np.poly1d([0.0])

    for i in range(n):
        base = np.poly1d([1.0])
        denominador = 1.0

        for j in range(n):
            if i != j:
                base *= np.poly1d([1.0, -x[j]])
                denominador *= x[i] - x[j]

        base /= denominador
        polinomio += y[i] * base

        print(f"L{i}(t) = {base}")

    return polinomio


# 6. Verificacion de Vandermonde y Lagrange
def verificar_lagrange(p_vandermonde, p_lagrange, t):
    valor_v = np.polyval(p_vandermonde, t)
    valor_l = np.polyval(p_lagrange, t)

    diferencia = abs(valor_v - valor_l)

    print("\nVERIFICACION EN t =", t)
    print(f"Vandermonde: {valor_v:.6f} m3/s")
    print(f"Lagrange:    {valor_l:.6f} m3/s")
    print(f"Diferencia:  {diferencia:.12f}")

    if np.isclose(valor_v, valor_l):
        print("Verificacion correcta.")
    else:
        raise ValueError("Los resultados de ambos metodos no coinciden.")


# 7. Derivacion del polinomio
def derivar_polinomio(coeficientes):
    primera_derivada = np.polyder(coeficientes)
    segunda_derivada = np.polyder(primera_derivada)

    return primera_derivada, segunda_derivada


# 8. Calculo del peak
def calcular_peak(coeficientes, intervalo):
    primera_derivada, segunda_derivada = derivar_polinomio(coeficientes)

    print("\nPRIMERA DERIVADA")
    print(np.poly1d(primera_derivada))

    raices = np.roots(primera_derivada)

    print("\nRAICES DE LA DERIVADA")
    print(raices)

    # Seleccionar raices reales que correspondan a maximos
    maximos = [
        r.real for r in raices
        if abs(r.imag) < 1e-10
        and intervalo[0] <= r.real <= intervalo[1]
        and np.polyval(segunda_derivada, r.real) < 0
    ]

    if not maximos:
        raise ValueError("No se encontro un maximo fisico en el intervalo.")

    t_peak = maximos[0]
    caudal_peak = np.polyval(coeficientes, t_peak)

    return t_peak, caudal_peak


# 9. Conversion de tiempo a fecha y hora
def convertir_fecha(t):
    inicio = datetime(2023, 6, 22, 0, 0)
    fecha = inicio + timedelta(days=float(t))

    return fecha


# 10. Mostrar resultados del peak
def mostrar_peak(nombre, coeficientes, intervalo):
    t_peak, caudal_peak = calcular_peak(coeficientes, intervalo)
    fecha = convertir_fecha(t_peak)

    print(f"\nPEAK POLINOMIO {nombre}")
    print(f"Instante: t = {t_peak:.6f} dias")
    print(f"Caudal maximo: {caudal_peak:.4f} m3/s")
    print("Fecha y hora:", fecha.strftime("%d-%m-%Y %H:%M"))

    return t_peak, caudal_peak


# 11. Comparacion de los peaks
def comparar_peaks(peak3, peak2):
    t3, q3 = peak3
    t2, q2 = peak2

    diferencia_caudal = abs(q3 - q2)
    diferencia_tiempo = abs(t3 - t2) * 24

    print("\nCOMPARACION DE PEAKS")
    print(f"Peak grado 3: {q3:.4f} m3/s")
    print(f"Peak grado 2: {q2:.4f} m3/s")

    print(f"Diferencia de caudal: {diferencia_caudal:.4f} m3/s")
    print(f"Diferencia de tiempo: {diferencia_tiempo:.2f} horas")

    print("\nTIPO DE CALCULO")
    print("Grado 3: Interpolacion (intervalo [0, 3]).")
    print("Grado 2: Interpolacion (intervalo [1, 3]).")


# 12. Guardar resultados
def guardar_resultados(ruta, resultados):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        escritor.writerow(["Resultado", "Valor", "Unidad"])

        for nombre, valor, unidad in resultados:

            if isinstance(valor, (int, float, np.number)):
                valor = f"{valor:.6f}"

            escritor.writerow([nombre, valor, unidad])


# 13. Grafico de interpolacion y peaks
def generar_grafico(x, y, coef3, coef2, peak3, peak2, ruta):
    tiempos = np.linspace(0, 3, 300)

    valores3 = np.polyval(coef3, tiempos)
    valores2 = np.polyval(coef2, tiempos)

    plt.figure(figsize=(10, 6))

    plt.plot(tiempos, valores3, label="Vandermonde grado 3")
    plt.plot(tiempos, valores2, label="Vandermonde grado 2")

    plt.scatter(x, y, color="blue", label="Datos originales", zorder=3)

    plt.scatter(peak3[0], peak3[1], color="cyan",
                label="Peak grado 3", zorder=4)

    plt.scatter(peak2[0], peak2[1], color="orange",
                label="Peak grado 2", zorder=4)

    plt.xlabel("Tiempo (dias)")
    plt.ylabel("Caudal (m3/s)")
    plt.title("Interpolacion del caudal del rio Maule")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig(ruta, dpi=200)
    plt.close()


# Programa principal
if __name__ == "__main__":
    datos = leer_datos()

    # Nodos del problema
    x = [0, 1, 2, 3]
    y = [datos[t] for t in x]

    print("NODOS UTILIZADOS:", x)
    print("CAUDALES:", y)

    # P2.1 - Sistema de Vandermonde 4x4
    print("\nP2.1 - SISTEMA DE VANDERMONDE")

    A, B, coef3 = resolver_vandermonde(x, y, 3)
    mostrar_sistema(A, B, coef3)


    # P2.2 - Interpolacion de Lagrange
    print("\nP2.2 - INTERPOLACION DE LAGRANGE")

    pol_lagrange = lagrange(x, y)

    print("\nPOLINOMIO DE LAGRANGE:")
    print(np.array2string(pol_lagrange.c, precision=10))

    verificar_lagrange(coef3, pol_lagrange, 2.5)

    # P2.3 - Derivada y peak de grado 3
    print("\nP2.3 - PEAK POLINOMIO GRADO 3")

    peak3 = mostrar_peak("GRADO 3", coef3, (0, 3))

    # P2.4 - Polinomio de grado 2 con nodos {1, 2, 3}
    print("\nP2.4 - PEAK POLINOMIO GRADO 2")

    x2 = [1, 2, 3]
    y2 = [datos[t] for t in x2]

    A2, B2, coef2 = resolver_vandermonde(x2, y2, 2)
    mostrar_sistema(A2, B2, coef2)

    peak2 = mostrar_peak("GRADO 2", coef2, (1, 3))

    # Comparacion de ambos peaks
    comparar_peaks(peak3, peak2)

    # Crear carpeta de resultados
    carpeta = Path(__file__).resolve().parent.parent / "results" / "p2"
    carpeta.mkdir(parents=True, exist_ok=True)

    # Guardar resultados principales
    fecha3 = convertir_fecha(peak3[0])
    fecha2 = convertir_fecha(peak2[0])

    resultados = [
        ("Caudal peak grado 3", peak3[1], "m3/s"),
        ("Instante peak grado 3", peak3[0], "dias"),
        ("Fecha peak grado 3", fecha3.strftime("%d-%m-%Y %H:%M"), "fecha/hora"),
        ("Caudal peak grado 2", peak2[1], "m3/s"),
        ("Instante peak grado 2", peak2[0], "dias"),
        ("Fecha peak grado 2", fecha2.strftime("%d-%m-%Y %H:%M"), "fecha/hora"),
        ("Diferencia de caudal", abs(peak3[1] - peak2[1]), "m3/s"),
        ("Diferencia temporal", abs(peak3[0] - peak2[0]) * 24, "horas")
    ]

    guardar_resultados(carpeta / "resultados.csv", resultados)

    # Generar grafico
    generar_grafico(x, y, coef3, coef2, peak3, peak2, carpeta / "comparacion_peaks.png")

    print("\nArchivos de resultados generados correctamente.")
