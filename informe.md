# Informe

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### 1.1 Tabla de diferencias divididas hasta orden 4 con 5 nodos

Se utilizan los nodos $S={39,42,45,51,54}$, no equiespaciados. La fórmula es:

$$f[x_i,\ldots,x_{i+j}]=\frac{f[x_{i+1},\ldots,x_{i+j}]-f[x_i,\ldots,x_{i+j-1}]}{x_{i+j}-x_i}$$

Ejemplos por orden (sin redondear los coeficientes internamente):

$f[39,42]=(77.1-74.4)/3=0.9000$\
$f[39,42,45]=(13/30-9/10)/6\approx-0.0778$\
$f[39,42,45,51]=(8/45+7/90)/12\approx0.0213$\
$f[39,42,45,51,54]=(-47/3240-23/1080)/15\approx-0.0024$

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

$N_4(t)={}96.8+\frac{31}{15}(t-54)+\frac{1}{270}(t-54)(t-51)-\frac{47}{3240}(t-54)(t-51)(t-45)-\frac{29}{12150}(t-54)(t-51)(t-45)(t-42).$

$N_4(48)=96.8-12.4+\frac{18}{270}-\frac{47(54)}{3240}-\frac{29(324)}{12150}=82.9100 \mathrm{mm}$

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




### 1.4 Error real y análisis crítico

El dato de respaldo es 82,4000 mm. Se define el error con signo como valor real menos estimado.

$E_{real}=82.4-82.91=-0.5100\ \mathrm{mm}$\
$E_a=|82.4-82.91|=0.5100\ \mathrm{mm}$\
$E_r=0.51/82.4\approx0.0062\quad\text{(adimensional)}$\
$E_r(\%)=(0.51/82.4)\cdot100\approx0.6189\%.$

El error estimado (+0,5000 mm) y el real (-0,5100 mm) tienen signos opuestos y sus magnitudes difieren en 0,0100 mm. Newton sobreestima la lluvia. La fórmula del resto requiere suficiente suavidad (quinta derivada continua como condición suficiente), que no puede garantizarse con datos discretos de precipitación y cambios bruscos de intensidad.

Verificación: el script src/p1_newton.py permite contrastar ambas formas de Newton, comprobar los nodos originales y reproducir las tablas y el gráfico de results/p1/interpolacion_newton.png.

![interpolacion_newton.png](results\p1\interpolacion_newton.png)


## Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)
### 2.1 Sistema AX = B de 4 × 4 con la matriz de Vandermonde
Se busca construir un polinomio cúbico de la forma:

$P_3(t)=a_3t^3+a_2t^2+a_1t+a_0$

Se utilizan los nodos $S=\{0,1,2,3\}$, cuyos valores asociados de caudal son $ \{1072,99; 3442,50; 5481,77; 5210,95\}$. Resultando en sistma:

```math
\begin{aligned}
a_0 &= 1072,99\\
a_3+a_2+a_1+a_0 &= 3442,50\\
8a_3+4a_2+2a_1+a_0 &= 5481,77\\
27a_3+9a_2+3a_1+a_0 &= 5210,95
\end{aligned}
```
Expresado matricialmente en la forma $AX =B$:
```math
\begin{bmatrix}
0 & 0 & 0 & 1\\
1 & 1 & 1 & 1\\
8 & 4 & 2 & 1\\
27 & 9 & 3 & 1\\
\end{bmatrix}
\begin{bmatrix}
a_3\\
a_2\\
a_1\\
a_0
\end{bmatrix}
=
\begin{bmatrix}
1072,99\\
3442,50\\
5481,77\\
5210,95
\end{bmatrix}
```
Al resolverse, se obtienen los siguientes coeficientes del polinomio:

```math
X=
\begin{bmatrix}
-329,975\\
824,805\\
1874,68\\
1072,99
\end{bmatrix}
```

Resultando en:

$P_3(t)=-329,975t^3+824,805 t^2+1874,68t+1072.99$

### 2.2 Polinomio en la forma de Lagrange y verificación en t = 2,5

Se utilizan los mismos nodos y caudal. El polinomio interpolante se construye mediante:
```math
P_3(t)=\sum_{i=0}^{3}Q(t_i)L_i(t)
```
Con
```math
L_i(t)=\prod_{\substack{j=0\\j\neq i}}^{3}
\frac{t-t_j}{t_i-t_j}
```

Así, se obtuvieron los polinomios:
$$
\begin{aligned}
L_0(t)&=-0,1667t^3+t^2-1,8333t+1\\
L_1(t)&=0,5t^3-2,5t^2+3t\\
L_2(t)&=-0,5t^3+2t^2-1,5t\\
L_3(t)&=0,1667t^3-0,5t^2+0,3333t\\
\end{aligned}
$$

Y se obtiene el polinomio Lagrange:
$$
\begin{aligned}
P_3(t)&= 1072,99(-0,1667t^3+t^2-1,8333t+1) \\
&+3442,50(0,5t^3-2,5t^2+3t) \\
&+5481,77(-0,5t^3+2t^2-1,5t) \\
&+5210,95(0,1667t^3-0,5t^2+0,3333t) \\
P_3(t)&=-329,975t^3+824,805 t^2+1874,68t+1072,99
\end{aligned}
$$

Tanto Vandermonde como Lagrange resultan en el mismo polinomio. Evaluando en $t = 2,5$ se obtiene

$$
P_3(2,5)=-329,975(2,5)^3+824,805(2,5)^2+1874,68(2,5)+1072.99\\
P_3(2,5)=5758,861875\ m^3/s
$$

Con ambos métodos dando el mismo polinomio (con posible error de redondeo), se obtiene un caudal de $5758,861875\ m^3/s$ en el instante $t = 2,5$.

### 2.3 Derivar P₃(t)
Con la función integrada de ```numpy```, ```np.polyder()```, se derivó el polinomio del inciso 2, obteniendo así:

$P_3'(t)=-989,9x^2+ 1650 x + 1875$

Con $P'(t)=0$ Se obtienen las raíces $t_0=2,44191979$ y $t_1=-0,77552082$. Tomamos $t_0$ como raíz, ya que es un valor que se encuentra dentro del intervalo de los nodos analizados, además, la otra raíz es un mínimo local en lugar de máximo, y se está buscando el peal del caudal. Resulta en:

$$\begin{aligned}
P_3(2,44192)&=-329,975(2,44192)^3+824,805(2,44192)^2+1874,68(2,44192)+1072,99\\&=5764,2986\ m^3/s
\end{aligned}$$

En el instante $t = 2,441920$ días, aproximadamente el **24-06-2023 a las 10:36**, fue el caudal máximo, con $5764,2986\ m^3/s$ de agua.

### 2.4 Comparacion de peaks con polinimio grado 2

Similarmentee, ahora se busca construir un polinomio cúbico de la forma:

$P_3(t)=a_2t^2+a_1t+a_0$

Se utilizan los nodos $S={1,2,3}$, con caudales $3442,50; 5481,77; 5210,95$. Expresado matricialmente en la forma $AX =B$:
```math
\begin{bmatrix}
1 & 1 & 1\\
4 & 2 & 1\\
9 & 3 & 1\\
\end{bmatrix}
\begin{bmatrix}
a_2\\
a_1\\
a_0
\end{bmatrix}
=
\begin{bmatrix}
3442,50\\
5481,77\\
5210,95
\end{bmatrix}
```
Al resolverse:

```math
X=
\begin{bmatrix}
-1155,045\\
5504,405\\
-906,86
\end{bmatrix}
```

Resultando en:

$P_2(t)=-1155t^2+5504t+906,9$

Su derivada:

$P_2'(t)=-2310t+5504$

La raíz de $P_2'(t)$ es $t=2,38276647$, reemplazando en el polinomio:

$$\begin{aligned}
P_2(2,382766)&=-1155(2,382766)^2+5504(2,382766)+906,9\\
&=5650,9958\ m^3/s
\end{aligned}$$

En el instante $t = 2,382766$ días, aproximadamente el **24-06-2023 a las 09:11**, fue el caudal máximo, con $5650,9958\ m^3/s$ de agua.

**COMPARACIÓN DE PEAKS**\
Peak grado 3: $5764,2986\ m^3/s$\
Peak grado 2: $5650,9958\ m^3/s$\
Diferencia de caudal: $113,3027\ m^3/s$\
Diferencia de tiempo: $1,42\ horas$



**TIPO DE CÁLCULO**\
Grado 3: Interpolación (intervalo [0, 3]).\
Grado 2: Interpolación (intervalo [1, 3]).\
En ambos casos el peak observado se encuentra dentro del intervalo de datos analizados, haciendo el cálculo una interpolación.

Estos resultados pueden observarse claramente en el gráfico [comparacion_peaks.png](results/p2/comparacion_peaks.png):
![comparacion_peaks.png](results/p2/comparacion_peaks.png)


## Pregunta 3 — Tasas de variación (Diferenciación numérica)
### 3.1 Tabla P′(t) con fórmula de 3 puntos central y h = 3h


Para aproximar la intensidad de lluvia $i(t)=P'(t)$, se utiliza la fórmula de diferencias centrales de tres puntos:
$$P'(t)\approx\frac{P(t+h)-P(t-h)}{2h}$$

Se utiliza $h=3$ horas y se evalúa en los tiempos $t=\{6,18,30,54,78\}$.

Ejemplo con $t=6$:
$$P'(6)\approx\frac{P(6+3)-P(6-3)}{2(3)}=\frac{P(9)-P(3)}{6}$$

Reemplazando con los valores en asociados de lluvia:
$$P'(6)\approx\frac{23,6-1,4}{6}=3,7$$

Repitiendo el procedimiento con el resto de tiempos obtenemos:

| Tiempo t [h] | 6 | 18 | 30 | 54 | 78 |
| --- | --- | --- | --- | --- | --- |
| Derivada P'(t) [mm/h] | 3,700000 | 2,716667 | 2,483333 | 1,933333 |  4,500000 |

**MAYOR INTENSIDAD**\
Instante: t = 78 horas\
Fecha: 25-06-2023 06:00\
Intensidad maxima: 4.500000 mm/h

### 3.2 P′(78) con h = 1 y dato adicional
De la misma forma, se deriva $P′(78)$, con $h = 1$ y $h = 3$

$$P'(78)_{h=1}\approx\frac{P(78+1)-P(78-1)}{2(1)}=\frac{P(79)-P(77)}{2}=\frac{148,7-141,5}{2}\\
P'(78)_{h=3}\approx\frac{P(78+3)-P(78-3)}{2(3)}=\frac{P(81)-P(75)}{6}=\frac{149,7-122,7}{6}$$

Finalmente obtenemos:\
Derivada con $h = 3: 4.5\ mm/h$\
Derivada con $h = 1: 3.6\ mm/h$\
Diferencia: $0.9\ mm/h$

El paso $h=1$ utiliza datos más cercanos al instante evaluado y representa mejor la variacion local que $h=3$.


### 3.3 Mayor intensidad de inciso 1 en m³ de agua / hora

Tomando encuentra que 1 mm de agua sobre 1 km² equivale a 1000 m³:
$$volumen = intensidad \cdot area_{km^2} \cdot 1000$$

Con la intensidad máxima obtenida en inciso 1 de $4.5\ mm/h$ y el área de Talca de $232.00\ km^2$:
$$volumen = 4.5\ mm/h \cdot 232.00\ km^2 \cdot 1000$$

Obtenemos que el volumen de agua que cayó por hora sobre toda la comuna de Talca es $1044000\ m^3/h$


### 3.4 Tabla Q′(t) con fórmula central (h = 1 día)
Siguiendo el mismo procedimiento que en la pregunta anterior, usamos la fórmula de 3 puntos central para obtener $Q'(t)$:
$$Q'(t)\approx\frac{Q(t+h)-Q(t-h)}{2h}$$

Se utiliza $h=1$ día y se evalúa en los tiempos $t=\{1,2,3,4,5,6,7\}$.

Ejemplo con $t=1$:
$$Q'(1)\approx\frac{Q(1+1)-Q(1-1)}{2(1)}=\frac{Q(2)-Q(0)}{2}$$

Reemplazando con los valores en asociados de caudal:
$$Q'(1)\approx\frac{5481,77-1072,99}{2}=2204.39$$

Repitiendo el procedimiento con el resto de tiempos obtenemos:

| Tiempo t [días]  | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Derivada Q′(t) [(m³/s)/día] | 2204,39 | 884,225 | -975,47 | -1398,245 | -775,15 | -377,9350 | -261,36 |

![variacion_caudal.png](results/p3/variacion_caudal.png)

Dentro del intervalo analizado, se observa una mayor subida el **23-06-2023  con 2204,39 (m³/s)/dia**. Mientras que la mayor bajada ocurre el **26-06-2023 con -1398.245 (m³/s)/dia**

**CAMBIOS DE SIGNO DE Q'(t)**\
Q'(t) cambia de signo entre 24-06-2023 y 25-06-2023, lo cual indica que el caudal pasa de aumentar a disminuir. Esto coincide con el peak estimado mediante interpolacion en P2, donde se estimó el caudal máximo el 24-06-2023 a las 09:11 con un caudal de $5650,9958\ m^3/s$.


## Pregunta 4 — ¿Cuántos metros cúbicos evacuó el Maule? (Integración de NewtonCotes por tramos)
Se utilizan los 13 nodos entre $t=0$ y $t=12$ días. El paso es $h=86400$ s y los resultados se dividen por $10^6$ para expresarlos en millones de metros cúbicos (Mm³).

### 4.1 Aproximación de V con regla del Trapecio
$V_i=\frac{h}{2}(Q_i+Q_{i+1})$

Primer tramo:

$V_0=\frac{86400}{2\cdot10^6}(1072.99+3442.50)=195.0692\ \mathrm{Mm^3}$

| Intervalo (días) | Volumen (Mm³) |
| -- | -- |
| [0,1] | 195,0692 |
| [1,2] | 385,5285 |
| [2,3] | 461,9255 |
| [3,4] | 377,6449 |
| [4,5] | 256,8365 |
| [5,6] | 189,8636 |
| [6,7] | 157,2100 |
| [7,8] | 134,6285 |
| [8,9] | 120,4096 |
| [9,10] | 116,8845 |
| [10,11] | 125,7047 |
| [11,12] | 130,5495 |
| Total | 2652,2549 |

La suma de los 12 trapecios estima un volumen de 2652,2549 Mm³. El mayor aporte parcial corresponde al intervalo [2,3].


### 4.2 Aproximacion de V con regla de Simpson
$V_i=\frac{h}{3}(Q_i+4Q_{i+1}+Q_{i+2})$

Primer bloque:

$V_0=\frac{86400}{3\cdot10^6}[1072.99+4(3442.50)+5481.77]=585.3531\ \mathrm{Mm^3}$

| Intervalo (días) | Volumen (Mm³) |
| -- | -- |
| [0,2] | 585,3531 |
| [2,4] | 859,8643 |
| [4,6] | 436,8730 |
| [6,8] | 290,0938 |
| [8,10] | 234,7724 |
| [10,12] | 259,1726 |
| Total | 2666,1292 |

La suma de los seis bloques estima un volumen de 2666,1292 Mm³, superior al obtenido mediante Trapecio.


### 4.3 Aproximacion de V con regla de Simpson 3/8
$V_i=\frac{3h}{8}(Q_i+3Q_{i+1}+3Q_{i+2}+Q_{i+3})$

Primer bloque:

$V_0=\frac{3(86400)}{8\cdot10^6}[1072.99+3(3442.50)+3(5481.77)+5210.95]=1071.0387\ \mathrm{Mm^3}$

| Intervalo (días) | Volumen (Mm³) |
| -- | -- |
| [0,3] | 1071,0387 |
| [3,6] | 810,8861 |
| [6,9] | 410,1574 |
| [9,12] | 374,1325 |
| Total | 2666,2148 |

Los cuatro bloques entregan un volumen de 2666,2148 Mm³, que difiere del resultado de Simpson 1/3 en 0,0856 Mm³.


### 4.4 Aproximacion de V con Newton-Cotes cerrada n = 4
$V_i=\frac{2h}{45}(7Q_i+32Q_{i+1}+12Q_{i+2}+32Q_{i+3}+7Q_{i+4})$

Primer bloque:

$V_0=\frac{2(86400)}{45\cdot10^6}[7(1072.99)+32(3442.50)+12(5481.77)+32(5210.95)+7(3530.83)]=1439.6866\ \mathrm{Mm^3}$

| Intervalo (días) | Volumen (Mm³) |
| -- | -- |
| [0,4] | 1439,6866 |
| [4,8] | 725,8538 |
| [8,12] | 494,4228 |
| Total | 2659,9633 |

Los tres bloques entregan una estimación intermedia entre Trapecio y los métodos de Simpson. Los totales se calculan sin redondear los volúmenes parciales.


### 4.5 Exceso de volumen y comparación con Colbún
El caudal base es 268,15 m³/s y la capacidad del embalse Colbún es 1544 Mm³.

$V_{base}=\frac{268.15(12)(86400)}{10^6}=278.0179\ \mathrm{Mm^3}\\
V_{exceso}=2666.129184-278.017920=2388.1113\ \mathrm{Mm^3}\\
\text{Porcentaje}=\frac{2388.111264}{1544}\cdot100=154.6704\%.$

El exceso estimado equivale al 154,6704 % de la capacidad del embalse Colbún, es decir, la supera en un 54,6704 %. Se trata de una comparación de volúmenes, no del agua efectivamente ingresada al embalse.





## Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico
### 5.1 Volumen de agua sobre Talca en 4 días



### 5.2 Comparación de mm de lluvia el 23 y 24
### 5.3
### 5.4






## Prompts utilizados
| N° | Pregunta e inciso | Herramienta y modelo | Prompt textual | Qué usó de la respuesta | Cómo lo verificó |
| --- | --- | --- | --- | --- | --- |
| 1 | General / P1 | ChatGPT — GPT-6.2 | "me ayudas a comprender este problema a resolver" | Interpretación del enunciado y requisitos. | Contraste con los incisos y tablas del laboratorio. |
| 2 | P1.1–P1.4 y otras preguntas | ChatGPT — GPT-6.2 | "como resolverias esta problematica, paso a paso" | Fórmulas y desarrollo matemático de referencia. | Se recalcularon los coeficientes y las estimaciones con aritmética racional usando el CSV. |
| 3 | Organización | ChatGPT — GPT-6.2 | "como dividirías de forma equitativa el proyecto para dos personas sin que nos pisemos" | Propuesta de división de archivos y ramas. | Revisar autorización docente para trabajo en pareja y estructura del repositorio. |
| 4 | Organización | ChatGPT — GPT-6.2 | "listo iniciemos con la creación de todo el repositorio" | Estructura inicial y archivos de datos. | Se contrastaron los encabezados de los CSV finalmente utilizados. |
| 5 | P1.1 | ChatGPT — GPT-6.2 | "listo, como iniciamos con newton" | Lectura de CSV y algoritmo de diferencias divididas. | Contraste de la tabla con el cálculo de referencia; revisar salida local. |
|  | P4.1 | ChatGPT — GPT-6.2 | "como resolvemos la pregunta 4 | Lectura del CSV, fórmula y código del Trapecio. | Ejecutar el script y contrastar los 12 tramos y el total. |