
import csv
from pathlib import Path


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


# 2. Diferencias divididas
def diferencias_divididas(x, y):
    n = len(x)

    tabla = [[0.0 for j in range(n)] for i in range(n)]

    for i in range(n):
        tabla[i][0] = y[i]

    for j in range(1, n):
        for i in range(n - j):
            numerador = tabla[i + 1][j - 1] - tabla[i][j - 1]
            denominador = x[i + j] - x[i]

            tabla[i][j] = numerador / denominador

    return tabla


# 3. Mostrar tabla
def mostrar_tabla(x, tabla):
    n = len(x)

    print("\nTABLA DE DIFERENCIAS DIVIDIDAS\n")

    print(f"{'x':>6}", end="")

    for j in range(n):
        print(f"{'Orden ' + str(j):>12}", end="")

    print()

    for i in range(n):
        print(f"{x[i]:6}", end="")

        for j in range(n - i):
            print(f"{tabla[i][j]:12.4f}", end="")

        print()
        
          
# 4. Newton progresivo
def newton_progresivo(x, tabla, t):
    n = len(x)

    resultado = tabla[0][0]
    producto = 1.0

    for j in range(1, n):
        producto *= t - x[j - 1]
        resultado += tabla[0][j] * producto

    return resultado


# 5. Newton regresivo
def newton_regresivo(x, tabla, t):
    n = len(x)

    resultado = tabla[n - 1][0]
    producto = 1.0

    for j in range(1, n):
        producto *= t - x[n - j]
        resultado += tabla[n - 1 - j][j] * producto

    return resultado


# 6. Seleccionar método
def seleccionar_metodo(x, t):
    distancia_inicial = abs(t - x[0])
    distancia_final = abs(t - x[-1])

    if distancia_inicial <= distancia_final:
        return "Progresivo"
    else:
        return "Regresivo"



# Programa principal
if __name__ == "__main__":

    datos = leer_datos()

    x = [39, 42, 45, 51, 54]
    y = [datos[t] for t in x]

    # P1.1 - Diferencias divididas
    print("Nodos:", x)
    print("Precipitaciones:", y)

    tabla = diferencias_divididas(x, y)

    mostrar_tabla(x, tabla)

    # P1.2 - Interpolacion de Newton
    t = 48

    progresivo = newton_progresivo(x, tabla, t)
    regresivo = newton_regresivo(x, tabla, t)

    metodo = seleccionar_metodo(x, t)

    print("\nP1.2 - INTERPOLACION DE NEWTON")

    print(f"Distancia al primer nodo: {abs(t - x[0]):.4f} h")
    print(f"Distancia al ultimo nodo: {abs(t - x[-1]):.4f} h")

    print(f"Metodo seleccionado: {metodo}")

    print(f"\nNewton progresivo: {progresivo:.4f} mm")
    print(f"Newton regresivo: {regresivo:.4f} mm")

    diferencia = abs(progresivo - regresivo)

    print(f"Diferencia entre metodos: {diferencia:.4f} mm")

    if metodo == "Progresivo":
        estimacion = progresivo
    else:
        estimacion = regresivo

    print(f"\nPrecipitacion estimada P(48): {estimacion:.4f} mm")
