# Informe

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### 1.1 Tabla de diferencias divididas hasta orden 4 con 5 nodos

Se utilizan los nodos $S={39,42,45,51,54}$, no equiespaciados. La fórmula es:

$f[x_i,\ldots,x_{i+j}]=\frac{f[x_{i+1},\ldots,x_{i+j}]-f[x_i,\ldots,x_{i+j-1}]}{x_{i+j}-x_i}$

Ejemplos por orden (sin redondear los coeficientes internamente):

$\begin{aligned} f[39,42]&=(77.1-74.4)/3=0.9000\\ f[39,42,45]&=(13/30-9/10)/6\approx-0.0778\\ f[39,42,45,51]&=(8/45+7/90)/12\approx0.0213\\ f[39,42,45,51,54]&=(-47/3240-23/1080)/15\approx-0.0024 \end{aligned}$


| t(h) | Orden 0 (mm) | Orden 1 | Orden 2 | Orden 3 | Orden 4 |
| ---- | ------------ | ------- | ------- | ------- | ------- |
| 39 |74,4000  | 0,9000 |	-0,0778 | 0,0213 | -0,0024
| 42 | 77,1000 | 0,4333	| 0,1778 | -0,0145
| 45 | 78,4000 | 2,0333	| 0,0037
| 51 | 90,6000 | 2,0667
| 54 | 96,8000

Las diferencias de orden $j$ se expresan en $\mathrm{mm/h^j}$. La tabla permite interpolar sin exigir un paso constante.


### 1.2 Estimación de P(48)

$|48-39|=9$ h y $|48-54|=6$ h. Se utiliza Newton regresivo porque el punto está más cerca del último nodo.

$\begin{aligned} N_4(t)={}&96.8+\frac{31}{15}(t-54)\\ &+\frac{1}{270}(t-54)(t-51)\\ &-\frac{47}{3240}(t-54)(t-51)(t-45)\\ &-\frac{29}{12150}(t-54)(t-51)(t-45)(t-42). \end{aligned}$

$\begin{aligned} N_4(48)&=96.8-12.4+\frac{18}{270}-\frac{47(54)}{3240}-\frac{29(324)}{12150}\\ &=82.9100\ \mathrm{mm}. \end{aligned}$

Resultado: 82,9100 mm. Newton progresivo entrega el mismo valor, ya que el polinomio interpolante de grado máximo 4 es único para los cinco nodos distintos.



### 1.3 Error estimado

Se agrega el nodo $t=57$ h con $P(57)=102.2$ mm.

|t (h) | Orden 0 (mm) | Orden 1 | Orden 2 | Orden 3 | Orden 4 | Orden 5 |
| ---- | ------------ | ------- | ------- | ------- | ------- | ------- |
|39 | 74,4000 | 0,9000 | -0,0778 | 0,0213 | -0,0024 | 0,0002
|42 | 77,1000 | 0,4333 | 0,1778 | -0,0145 | 0,0007
|45 | 78,4000 | 2,0333 | 0,0037 | -0,0040
|51 | 90,6000 | 2,0667 | -0,0444
|54 | 96,8000 | 1,8000
|57 | 102,2000

Las diferencias de orden $j$ se expresan en $\mathrm{mm/h^j}$. El coeficiente de quinto orden es $(17/24300+29/12150)/18=1/5832$ mm/h⁵.

$E_{est}(48)=f[x_0,\ldots,x_5]\prod_{i=0}^{4}(48-x_i) =\frac{9(6)(3)(-3)(-6)}{5832}=+0.5000\ \mathrm{mm}$

Error estimado: +0,5000 mm. Se verifica con $N_5(48)-N_4(48)=83.4100-82.9100=0.5000$ mm; esta corrección no garantiza una mejor aproximación.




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