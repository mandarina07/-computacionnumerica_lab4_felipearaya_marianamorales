# Lab 4: Sistema frontal de junio 2023 en el Maule

### Autores: Felipe Araya - Mariana Morales
### Computación Numérica - Sección 2

Entre el 22 y el 26 de junio de 2023 la región del Maule se vió enfrentada a un sistema frontal tan intenso que resultó en varios daños materiales y registros de fallecidos como consecuencia de crecidas de ríos y acumnulación de agua en las calles.

El objetivo es analizar los datos haciendo uso de métodos numéricos de interpolación, derivación e integración (Interpolación de Newton, Vandermonde, Lagrange, Diferenciación numérica, Integración de Newton, etc.) con tal de responder las preguntas que se nos presentan.

Se trabajará sobre datos obtenidos de fuentes oficiales:

* El archivo [data\lluvia_talca.csv](data\lluvia_talca.csv) contiene 33 registros que muestran la cantidad de agua registrada cada 3 horas durante 4 días a partir del 22 de junio a las 00:00, con t siendo las horas transcurridas y P(t) la lluvia acumulada en mm. El sensor falló el 24-6 a las 00:00, por lo que no hay un registro para el instante t = 48.

* El archivo [data\caudal_maule.csv](data\caudal_maule.csv) contiene 31 registros que muestran el caudal de lluvia medio del río Maule en cada día desde el 15 de junio al 15 de julio, con t siendo los días transcurridos (el temporal empezando el 22 de junio (t = 0)) y Q(t) siendo el caudal medio de cada día en m^3/s.


## Ejecución
### Requisitos
* Python ver. 3.14.3
* numpy 1.26.4
* mpmath 1.4.1

**Instalar haciendo uso del comando:**

```bash
pip install -r requirements.txt
```

### Comandos de ejecución

**poner algo aqui (comando para correr cada script)**


## Estructura de carpetas del repositorio
La estructura de las carpetas se encuentra de la siguiente forma:

computacionnumerica_lab4_felipearaya_marianamorales/\
├── data/\
│ ├── lluvia_talca.csv\
│ └── caudal_maule.csv\
├── results/\
├── src/\
│ ├── p1_newton.py\
│ ├── p2_vandermonde_lagrange.py\
│ ├── p3_derivacion.py\
│ ├── p4_integracion.py\
│ └── p5_volumenes.py\
├── README.md\
├── informe.md\
├── requirements.txt\
├── .gitignore\
└── (tablas y gráficos generados)\


## Informe

[Aquí puede consultar el informe del laboratorio](informe.md).

## Licencia y uso académico

Este proyecto fue desarrollado con fines académicos para la asignatura Computación Numérica. Su código y documentación se presentan como material de estudio y evaluación del laboratorio. No se establece una licencia de software para su redistribución o uso comercial.

## Herramientas de IA utilizadas
* ChatGPT