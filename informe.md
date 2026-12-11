# Informe

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### 1.1 Tabla de diferencias divididas hasta orden 4 con 5 nodos

Se utilizan los nodos $S={39,42,45,51,54}$, no equiespaciados. La fórmula es:

\[f[x_i,\ldots,x_{i+j}]=\frac{f[x_{i+1},\ldots,x_{i+j}]-f[x_i,\ldots,x_{i+j-1}]}{x_{i+j}-x_i}. \]

Ejemplos por orden (sin redondear los coeficientes internamente):

\[ \begin{aligned} f[39,42]&=(77.1-74.4)/3=0.9000\\ f[39,42,45]&=(13/30-9/10)/6\approx-0.0778\\ f[39,42,45,51]&=(8/45+7/90)/12\approx0.0213\\ f[39,42,45,51,54]&=(-47/3240-23/1080)/15\approx-0.0024 \end{aligned} \]


| t(h) | Orden 0 (mm) | Orden 1 | Orden 2 | Orden 3 | Orden 4 |
| ---- | ------------ | ------- | ------- | ------- | ------- |
| 39 |74,4000  | 0,9000 |	-0,0778 | 0,0213 | -0,0024
| 42 | 77,1000 | 0,4333	| 0,1778 | -0,0145
| 45 | 78,4000 | 2,0333	| 0,0037
| 51 | 90,6000 | 2,0667
| 54 | 96,8000

Las diferencias de orden $j$ se expresan en $\mathrm{mm/h^j}$. La tabla permite interpolar sin exigir un paso constante.



### 1.2 Estimación P(48)



### 1.3 Agregar nodo t = 57



### 1.4 Error absoluto y relativo de estimación en inciso 2



## Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)
### 2.1 Sistema AX = B de 4 × 4 con la matriz de Vandermonde



### 2.2 Polinomio en la forma de Lagrange en t = 2,5



### 2.3 Derivar P₃(t)



### 2.4 Comparacion de peaks con polinimio grado 2



## Pregunta 3 — Tasas de variación (Diferenciación numérica)
### 3.1 Tabla P′(t) con fórmula de 3 puntos central y h = 3h



### 3.2 P′(78) con h = h y dato adicional



### 3.3 Mayor intensidad de inciso 1 en m³ de agua / hora



### 3.4 Tabla Q′(t) con fórmula central (h = 1 día)





## Pregunta 4 — ¿Cuántos metros cúbicos evacuó el Maule? (Integración de NewtonCotes por tramos)
### 4.1 Aproximación de V con regla del Trapecio


### 4.2 Aproximacion de V con regla de Simpson



### 4.3 Aproximacion de V con regla de Simpson 3/8



### 4.4 Aproximacion de V con la fórmula cerrada de Newton-Cotes n = 4



### 4.5 Diferencia inciso 2 con volumen normal, capacidad embalse Colbún





## Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico
### 5.1 Volumen de agua sobre Talca en 4 días



### 5.2 Comparación de mm de lluvia el 23 y 24 
### 5.3
### 5.4