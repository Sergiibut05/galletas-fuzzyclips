# Galletas de la abuela María — Control difuso de un horno con FuzzyCLIPS

Máster de FP en Inteligencia Artificial y Big Data.

Sistema experto difuso que decide la temperatura del horno a partir del
índice cromático de las galletas (0 = cruda, 10 = chamuscada).

## Contenido del repositorio

| Fichero / carpeta | Descripción |
|---|---|
| [`galletas.clp`](galletas.clp) | Código fuente FuzzyCLIPS: variables lingüísticas, base de hechos y base de conocimientos (reglas) |
| [`ejecutar.clp`](ejecutar.clp) | Fichero de órdenes (batch) para ejecutar el sistema |
| [`graficas.py`](graficas.py) | Script Python (matplotlib) que genera las gráficas |
| [`img/`](img) | Gráficas de las funciones de pertenencia y del proceso de inferencia |
| [`capturas/`](capturas) | Capturas de pantalla de la ejecución en FuzzyCLIPS |

## Enunciado

Reglas de la abuela María:

- **a)** Si las galletas están *un poco crudas* → la temperatura del horno debe ser *media*.
- **b)** Si las galletas están *medio hechas* → la temperatura del horno debe ser *alta*.
- **c)** Si las galletas están *doraditas* → la temperatura del horno debe ser *baja*.

Conjuntos difusos (notación μ/x):

| Variable | Etiqueta | Puntos |
|---|---|---|
| Índice cromático | un poco crudas | 1/0, 1/4, 0.5/6, 0/7 |
| | medio hechas | 0/3, 1/5, 1/6, 0/8 |
| | doraditas | 0/5, 1/7, 1/10 |
| Temperatura (°C) | baja | 0/150, 1/160, 1/180, 0/190 |
| | media | 0/170, 1/190, 1/210, 0/230 |
| | alta | 0/210, 1/220, 1/240, 0/250 |

## 1. Funciones de pertenencia

### Variable de entrada: índice cromático

![Entrada](img/entrada_indice.png)

### Variable de salida: temperatura del horno

![Salida](img/salida_temperatura.png)

## 2. Resolución manual para un índice cromático = 6

### 2.1 Difusificación

Se calcula el grado de pertenencia de x = 6 a cada conjunto de entrada
(interpolando linealmente entre los puntos dados):

- **un poco crudas**: x = 6 es justo un punto definido → **μ = 0.5**
  (tramo de (4, 1) a (6, 0.5): μ(6) = 1 − 0.5·(6−4)/(6−4) = 0.5).
- **medio hechas**: x = 6 está en la meseta [5, 6] con μ = 1 → **μ = 1**.
- **doraditas**: tramo de subida de (5, 0) a (7, 1): μ(6) = (6 − 5)/(7 − 5) → **μ = 0.5**.

![Difusificación](img/difusificacion_x6.png)

### 2.2 Inferencia (método de Mamdani, mínimo = recorte)

Cada regla tiene un solo antecedente, así que su grado de activación es el
grado de pertenencia calculado. El consecuente se **recorta** a esa altura
(implicación por mínimo):

| Regla | Antecedente | Activación | Consecuente recortado |
|---|---|---|---|
| a) | un poco crudas | 0.5 | media ∧ 0.5 → (170, 0) (180, 0.5) (220, 0.5) (230, 0) |
| b) | medio hechas | 1 | alta ∧ 1 → (210, 0) (220, 1) (240, 1) (250, 0) (sin cambios) |
| c) | doraditas | 0.5 | baja ∧ 0.5 → (150, 0) (155, 0.5) (185, 0.5) (190, 0) |

Cálculo de los puntos de corte:

- *baja* sube de 0 a 1 entre 150 y 160 → vale 0.5 en **155**; baja de 1 a 0 entre 180 y 190 → vale 0.5 en **185**.
- *media* sube entre 170 y 190 → vale 0.5 en **180**; baja entre 210 y 230 → vale 0.5 en **220**.

### 2.3 Agregación (máximo)

Se une el resultado de las tres reglas tomando el máximo punto a punto:

- 150 → 155: sube *baja* recortada de 0 a 0.5.
- 155 → 215: el máximo vale 0.5 (*baja* hasta 185, *media* desde 180; se solapan en [180, 185]).
- 215 → 220: *alta* supera a 0.5 (alta = 0.5 en x = 215) y sube hasta 1.
- 220 → 240: meseta de *alta* con μ = 1.
- 240 → 250: baja *alta* de 1 a 0.

**Conjunto agregado:** (150, 0) (155, 0.5) (215, 0.5) (220, 1) (240, 1) (250, 0)

![Agregación y desdifusificación](img/agregacion_desdifusificacion.png)

### 2.4 Desdifusificación

#### Media de los máximos (MOM)

El valor máximo del conjunto agregado es μ = 1 y se alcanza en el intervalo
[220, 240]:

$$T_{MOM} = \frac{220 + 240}{2} = \mathbf{230\ °C}$$

#### Centro de gravedad (COG)

$$T_{COG} = \frac{\int x\,\mu(x)\,dx}{\int \mu(x)\,dx}$$

Se divide el área en figuras simples (triángulos y rectángulos), calculando
el área A y el centroide x̄ de cada una (momento = A · x̄):

| Tramo | Figura | Área A | Centroide x̄ | Momento A·x̄ |
|---|---|---|---|---|
| 150–155 | triángulo (base 5, altura 0.5) | ½·5·0.5 = 1.25 | 150 + ⅔·5 = 153.333 | 191.667 |
| 155–215 | rectángulo (base 60, altura 0.5) | 60·0.5 = 30 | 185 | 5550.000 |
| 215–220 | rectángulo (base 5, altura 0.5) | 5·0.5 = 2.5 | 217.5 | 543.750 |
| 215–220 | triángulo (base 5, altura 0.5) | ½·5·0.5 = 1.25 | 215 + ⅔·5 = 218.333 | 272.917 |
| 220–240 | rectángulo (base 20, altura 1) | 20·1 = 20 | 230 | 4600.000 |
| 240–250 | triángulo (base 10, altura 1) | ½·10·1 = 5 | 240 + ⅓·10 = 243.333 | 1216.667 |
| **Total** | | **60** | | **12375** |

$$T_{COG} = \frac{12375}{60} = \mathbf{206.25\ °C}$$

### Resumen

| Método | Temperatura del horno |
|---|---|
| Media de los máximos | **230 °C** |
| Centro de gravedad | **206.25 °C** |

## 3. Implementación en FuzzyCLIPS

En [`galletas.clp`](galletas.clp):

- **Variables lingüísticas**: dos `deftemplate` difusos (`indice`, universo 0–10, y
  `temperatura`, universo 150–250 °C) con los conjuntos definidos por puntos `(x μ)`.
- **Base de hechos**: `deffacts observacion` con el índice cromático 6
  introducido como valor nítido (singleton `(6 0) (6 1) (6 0)`).
- **Base de conocimientos**: reglas `regla-a`, `regla-b` y `regla-c`. FuzzyCLIPS
  usa por defecto la inferencia *max-min* (recorte + unión de las conclusiones sobre el
  mismo hecho difuso), igual que en la resolución manual.
- **Difusificación** (regla `mostrar-difusificacion`) que imprime los grados de pertenencia.
- **Desdifusificación** (regla `desdifusificar`, prioridad baja para ejecutarse tras
  la agregación): `maximum-defuzzify` (media de los máximos) y `moment-defuzzify`
  (centro de gravedad).

### Ejecución

Con la consola de FuzzyCLIPS, en la carpeta del repositorio:

```
fzclipscmd.exe -f ejecutar.clp
```

o bien, dentro de FuzzyCLIPS:

```
(load "galletas.clp")
(reset)
(run)
```

## 4. Capturas de la ejecución en FuzzyCLIPS

**Carga del programa y base de hechos inicial**

![Carga](capturas/01_carga_base_hechos.png)

**Difusificación e inferencia paso a paso** (`watch rules` / `watch facts`): se ve cómo cada
regla añade su conclusión recortada y FuzzyCLIPS la agrega con el máximo hasta llegar al
conjunto final `(150 0) (155 0.5) (215 0.5) (220 1) (240 1) (250 0)`.

![Inferencia](capturas/02_difusificacion_inferencia.png)

**Conjunto agregado y desdifusificación**

![Desdifusificación](capturas/03_desdifusificacion.png)

**Hechos finales**

![Hechos finales](capturas/04_hechos_finales.png)

## 5. Comprobación

| | Cálculo manual | FuzzyCLIPS |
|---|---|---|
| μ un poco crudas (6) | 0.5 | 0.5 |
| μ medio hechas (6) | 1 | 1.0 |
| μ doraditas (6) | 0.5 | 0.5 |
| Conjunto agregado | (150,0) (155,0.5) (215,0.5) (220,1) (240,1) (250,0) | (150.0 0.0) (155.0 0.5) (215.0 0.5) (220.0 1.0) (240.0 1.0) (250.0 0.0) |
| Media de los máximos | 230 °C | 230.0 |
| Centro de gravedad | 206.25 °C | 206.25 |

Los resultados obtenidos con FuzzyCLIPS **coinciden exactamente** con los calculados a mano.
