
import csv
from pathlib import Path
import matplotlib.pyplot as plt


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


# 7. Estimacion del error
def estimar_error(x, tabla, t):
    n = len(x)
    coeficiente = tabla[0][n - 1]
    producto = 1.0
    for i in range(n - 1):
        producto *= t - x[i]
    error = coeficiente * producto
    return error


# 8. Lectura del dato real
def leer_dato_real(t):
    ruta = Path(__file__).resolve().parent.parent / "data" / "lluvia_talca_adicional.csv"
    with open(ruta, "r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            if int(fila["t_h"]) == t:
                return float(fila["P_mm"])
    raise ValueError("No se encontro el dato real")


# 9. Calculo de errores
def calcular_errores(real, estimado):
    error_real = real - estimado
    error_absoluto = abs(error_real)
    error_relativo = error_absoluto / abs(real)
    error_porcentual = error_relativo * 100
    return error_real, error_absoluto, error_relativo, error_porcentual


# 10. Verificacion de la interpolacion
def verificar_interpolacion(x, y, tabla):
    print("\nVERIFICACION DE LOS NODOS")
    for i in range(len(x)):
        progresivo = newton_progresivo(x, tabla, x[i])
        regresivo = newton_regresivo(x, tabla, x[i])
        error_p = abs(y[i] - progresivo)
        error_r = abs(y[i] - regresivo)
        print(f"Nodo {x[i]}: Error P = {error_p:.4f}, Error R = {error_r:.4f}")
        if error_p > 1e-10 or error_r > 1e-10:
            raise ValueError("Error en la interpolacion")
    print("Verificacion correcta.")


# 11. Guardar tabla de diferencias divididas
def guardar_tabla(x, tabla, ruta):
    n = len(x)
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        encabezado = ["t_h"]
        for j in range(n):
            encabezado.append(f"Orden_{j}")
        escritor.writerow(encabezado)
        for i in range(n):
            fila = [x[i]]
            for j in range(n):
                if j < n - i:
                    fila.append(f"{tabla[i][j]:.4f}")
                else:
                    fila.append("")
            escritor.writerow(fila)


# 12. Guardar resultados
def guardar_resultados(ruta, resultados):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["Resultado", "Valor", "Unidad"])
        for nombre, valor, unidad in resultados:
            escritor.writerow([nombre, f"{valor:.4f}", unidad])
            
            
# 13. Grafico de interpolacion
def generar_grafico(x, y, tabla, t, estimacion, real, ruta):
    tiempos = [
        x[0] + (x[-1] - x[0]) * i / 200
        for i in range(201)
    ]
    precipitaciones = [
        newton_regresivo(x, tabla, tiempo)
        for tiempo in tiempos
    ]
    plt.figure(figsize=(9, 5))
    plt.plot(tiempos, precipitaciones,
             label="Polinomio de Newton grado 4")
    plt.scatter(x, y, color="blue",
                label="Nodos originales")
    plt.scatter(t, estimacion, color="orange",
                label="Dato estimado", zorder=3)
    plt.scatter(t, real, color="red",
                label="Dato real", zorder=3)
    plt.axvline(t, linestyle="--", color="gray")
    plt.title("Interpolacion de Newton - Lluvia en Talca")
    plt.xlabel("Tiempo (h)")
    plt.ylabel("Precipitacion acumulada (mm)")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(ruta, dpi=200)
    plt.close()
            
            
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
    
    # P1.3 - Estimacion del error
    print("\nP1.3 - ESTIMACION DEL ERROR")
    x_error = x + [57]
    y_error = [datos[t] for t in x_error]
    tabla_error = diferencias_divididas(x_error, y_error)
    mostrar_tabla(x_error, tabla_error)
    # Calcular error estimado
    error_estimado = estimar_error(x_error, tabla_error, t)
    print(f"Nodos utilizados: {x_error}")
    print(f"Error estimado: {error_estimado:+.4f} mm")
    # Verificacion mediante polinomio de grado 5
    estimacion_grado5 = newton_progresivo(x_error, tabla_error, t)
    diferencia = estimacion_grado5 - estimacion
    print(f"Polinomio grado 4: {estimacion:.4f} mm")
    print(f"Polinomio grado 5: {estimacion_grado5:.4f} mm")
    print(f"Diferencia: {diferencia:+.4f} mm")
    
    
    # P1.4 - Calculo del error real
    print("\nP1.4 - CALCULO DEL ERROR REAL")
    valor_real = leer_dato_real(t)
    error_real, error_absoluto, error_relativo, error_porcentual = calcular_errores(
        valor_real, estimacion
    )
    print(f"Valor real: {valor_real:.4f} mm")
    print(f"Valor estimado: {estimacion:.4f} mm")
    print(f"\nError real: {error_real:+.4f} mm")
    print(f"Error absoluto: {error_absoluto:.4f} mm")
    print(f"Error relativo: {error_relativo:.4f}")
    print(f"Error relativo porcentual: {error_porcentual:.4f} %")
    # Comparacion de errores
    print("\nCOMPARACION DE ERRORES")
    print(f"Error estimado: {error_estimado:+.4f} mm")
    print(f"Error real: {error_real:+.4f} mm")
    diferencia_magnitud = abs(abs(error_estimado) - abs(error_real))
    print(f"Diferencia de magnitud: {diferencia_magnitud:.4f} mm")
    if error_estimado * error_real < 0:
        print("Los errores tienen signos opuestos.")
    elif error_estimado * error_real > 0:
        print("Los errores tienen el mismo signo.")
    else:
        print("Al menos uno de los errores es cero.")
    if estimacion > valor_real:
        print("El polinomio sobreestima la precipitacion.")
    elif estimacion < valor_real:
        print("El polinomio subestima la precipitacion.")
    else:
        print("El polinomio coincide con el valor real.")
        
    verificar_interpolacion(x, y, tabla)
    # Crear carpeta de resultados
    carpeta = Path(__file__).resolve().parent.parent / "results" / "p1"
    carpeta.mkdir(parents=True, exist_ok=True)
    # Guardar tablas
    guardar_tabla(
        x, tabla,
        carpeta / "diferencias_orden4.csv"
    )
    guardar_tabla(
        x_error, tabla_error,
        carpeta / "diferencias_orden5.csv"
    )
    # Guardar resultados principales
    resultados = [
        ("Newton progresivo", progresivo, "mm"),
        ("Newton regresivo", regresivo, "mm"),
        ("Precipitacion estimada", estimacion, "mm"),
        ("Precipitacion real", valor_real, "mm"),
        ("Estimacion grado 5", estimacion_grado5, "mm"),
        ("Error estimado", error_estimado, "mm"),
        ("Error real", error_real, "mm"),
        ("Error absoluto", error_absoluto, "mm"),
        ("Error relativo", error_relativo, "adimensional"),
        ("Error porcentual", error_porcentual, "%"),
        ("Diferencia de magnitud", diferencia_magnitud, "mm")
    ]
    guardar_resultados(
        carpeta / "resultados.csv",
        resultados
    )
    # Generar grafico
    generar_grafico(
        x, y, tabla, t, estimacion, valor_real,
        carpeta / "interpolacion_newton.png"
    )
    print("\nArchivos de resultados generados correctamente.")

