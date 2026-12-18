# Galletas de la abuela María – Control difuso de un horno en FuzzyCLIPS

Ejercicio del Máster de FP en Inteligencia Artificial y Big Data.

## Ficheros

- `galletas.clp`: código FuzzyCLIPS (variables difusas, base de hechos y reglas).
- `ejecutar.clp`: órdenes para ejecutarlo (`fzclipscmd.exe -f ejecutar.clp`).
- `graficas.py`: genera las gráficas de `img/`.
- `img/`: funciones de pertenencia.
- `capturas/`: capturas de la ejecución en FuzzyCLIPS.

## Funciones de pertenencia

![Entrada](img/entrada_indice.png)

![Salida](img/salida_temperatura.png)

## Resolución manual (índice cromático = 6)

### Difusificación

- Un poco crudas: μ(6) = 0.5
- Medio hechas: μ(6) = 1 (meseta entre 5 y 6)
- Doraditas: μ(6) = (6 − 5) / (7 − 5) = 0.5

![Difusificación](img/difusificacion_x6.png)

### Inferencia y agregación

Cada consecuente se recorta al grado de su antecedente (mínimo):

- a) media recortada a 0.5 → (170,0) (180,0.5) (220,0.5) (230,0)
- b) alta recortada a 1 → (210,0) (220,1) (240,1) (250,0)
- c) baja recortada a 0.5 → (150,0) (155,0.5) (185,0.5) (190,0)

Uniendo los tres con el máximo queda:

(150,0) (155,0.5) (215,0.5) (220,1) (240,1) (250,0)

![Agregación](img/agregacion_desdifusificacion.png)

### Desdifusificación

Media de los máximos: el máximo (μ = 1) está entre 220 y 240, así que
T = (220 + 240) / 2 = 230 °C.

Centro de gravedad: se divide el área en figuras simples.

| Tramo | Área | Centroide | Área · centroide |
|---|---|---|---|
| 150–155 (triángulo) | 1.25 | 153.33 | 191.67 |
| 155–215 (rectángulo) | 30 | 185 | 5550 |
| 215–220 (rectángulo) | 2.5 | 217.5 | 543.75 |
| 215–220 (triángulo) | 1.25 | 218.33 | 272.92 |
| 220–240 (rectángulo) | 20 | 230 | 4600 |
| 240–250 (triángulo) | 5 | 243.33 | 1216.67 |
| Total | 60 | | 12375 |

T = 12375 / 60 = 206.25 °C

## Ejecución en FuzzyCLIPS

![Carga](capturas/01_carga_base_hechos.png)

![Inferencia](capturas/02_difusificacion_inferencia.png)

![Desdifusificación](capturas/03_desdifusificacion.png)

![Hechos finales](capturas/04_hechos_finales.png)

FuzzyCLIPS da 230 °C (media de los máximos) y 206.25 °C (centro de gravedad),
igual que el cálculo manual.
