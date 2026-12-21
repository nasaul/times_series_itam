# Introducción a las series de tiempo

Semana 1 · Series de Tiempo · ITAM

---

## Hoy

1. Tema 1.1 · ¿Qué es una serie de tiempo?
2. Tema 1.2 · Por qué no es ML tradicional
3. Tema 1.3 · Proceso estocástico
4. Tema 1.4 · Repaso de probabilidad y estadística
5. Tema 1.5 · Momentos de un proceso
6. Tema 1.6 · Estacionariedad y ergodicidad
7. Tema 1.7 · Formato panel
8. Tema 1.8 · El arco del curso

Empezamos por mirar datos antes de definir nada.

---

# Tema 1.1

¿Qué es una serie de tiempo?

---

## Cuatro series reales

![Cuatro series reales](ejemplos.png)

Observaciones de una misma magnitud, ordenadas en el tiempo. ¿Qué tienen en común? ¿En qué se distinguen? Vamos rasgo por rasgo.

---

## Tendencia

Movimiento de **largo plazo** del nivel de la serie: no se repite, acumula.

![Población de México y su crecimiento anual](tendencia.png)

La población siempre sube, pero su tasa de crecimiento cae desde los 60: la tendencia no es una recta. Lo que sube y baja **y se repite** es otra cosa.

---

## Estacionalidad

Patrón que se repite con un **periodo fijo de calendario** (día, semana, año).

![Temperatura mínima en Melbourne](estacionalidad.png)

Cada año dibuja casi la misma curva. ¿Y si las subidas y bajadas se repiten, pero sin calendario fijo?

---

## Ciclos irregulares

Subidas y bajadas recurrentes **sin periodo fijo**.

![Manchas solares](ciclos.png)

La distancia y la altura entre picos cambian: no es estacionalidad. Por último, a veces la serie cambia de comportamiento de golpe.

---

## Cambios de régimen

El comportamiento de la serie **cambia de golpe** a partir de una fecha.

![CO₂ per cápita en México](regimen.png)

Lo aprendido antes de 1982 no sirve para después. Además, los rasgos pueden combinarse. Juntos dicen algo incómodo para quien viene de ML: las filas no son intercambiables.

---

## Componentes que interactúan

![Pasajeros: amplitud estacional contra nivel](interaccion.png)

En pasajeros aéreos la tendencia y la estacionalidad no se suman sin más: la amplitud del patrón anual crece con el nivel. Tendencia, estacionalidad y régimen dicen lo mismo a quien viene de ML: las filas no son intercambiables.

---

# Tema 1.2

Por qué no es ML tradicional

---

## El supuesto i.i.d.

- ML supone filas **i.i.d.**: eso justifica el split aleatorio
- En una serie falla dos veces:
  - **no independientes:** el pasado informa el futuro
  - **no idénticamente distribuidas:** la media y la varianza cambian (tendencia, estacionalidad, régimen)

¿Qué pasa si aun así evaluamos como en ML? Hagamos el experimento.

---

## Evaluar como en ML: split aleatorio

![Split aleatorio con vecinos en el tiempo](split_aleatorio.png)

- Modelo: promedio de los $k$ meses de entrenamiento más cercanos en el tiempo
- $k$ se elige en calibración; se reporta el error en prueba: **26.9** miles de pasajeros

Cada mes de prueba tiene vecinos a ambos lados, incluso del futuro. ¿Es realista?

---

## Evaluar bien: split temporal

![Split temporal con el mismo modelo](split_temporal.png)

Mismo modelo y mismos datos, pero se entrena con el pasado y se prueba en el futuro, como al pronosticar de verdad: los únicos vecinos son los últimos meses conocidos.

---

## El split aleatorio subestima el error

![Comparación de errores](split_comparacion.png)

El error real es 2.5 veces el reportado. "i.i.d." junta dos supuestos, idénticamente distribuidas e independientes, y la serie rompe ambos. Para decir qué los reemplaza necesitamos un lenguaje para "una serie como resultado del azar".

---

# Tema 1.3

Proceso estocástico

---

## Variable aleatoria: fijo $t$

![Muchas realizaciones y la distribución en un instante](variable_aleatoria.png)

Imagina todas las series que pudieron ocurrir. Antes de observar, $Y_{60}$ no es un número: es una **distribución** de valores posibles. Juntemos todos los instantes.

---

## Proceso estocástico

Espacio de probabilidad $(\Omega, \mathcal{F}, \mathbb{P})$.

**Proceso estocástico:** familia $\{Y_t : t \in \mathcal{T}\}$ de variables aleatorias sobre el mismo espacio. Aquí $\mathcal{T} = \mathbb{Z}$: tiempo discreto y equiespaciado.

$$
(t, \omega) \mapsto Y_t(\omega)
$$

- Fijo $t$: $Y_t$ es una **variable aleatoria** (lo que acabamos de ver)
- Fijo $\omega$: $t \mapsto Y_t(\omega)$ es una **realización** (lo que sigue)

---

## Realización: fijo $\omega$

![Una realización entre muchas](realizacion.png)

Una serie de tiempo es un tramo finito de **una** realización: $y_1, \dots, y_T$ con $y_t = Y_t(\omega)$. Eso tiene una consecuencia fuerte.

---

## Una sola realización

- Mayúsculas: variable aleatoria. Minúsculas: valor observado
- Con datos i.i.d. hay $n$ réplicas; aquí cada $Y_t$ se observa **una vez**
- La línea roja es todo lo que tenemos; las grises nunca las vemos
- Aprender del proceso exige que tenga alguna regularidad en el tiempo (tema 1.6)

Entonces, ¿qué describe por completo al proceso?

---

## Distribución de un proceso

![Cortes en t1 y t2 y su dispersión conjunta](finito_dimensional.png)

$$
F_{t_1, \dots, t_k}(y_1, \dots, y_k) = \mathbb{P}(Y_{t_1} \le y_1, \dots, Y_{t_k} \le y_k)
$$

Los cortes por separado **no bastan**: la dependencia vive en la nube conjunta. Para trabajar con nubes conjuntas repasamos probabilidad.

---

# Tema 1.4

Repaso de probabilidad y estadística

---

## Conjunta, marginal, condicional

![Conjunta, marginales y condicional con temperaturas](conjunta.png)

$$
f_Y(y) = \int f_{X,Y}(x, y)\, dx, \qquad f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)}
$$

Ayer y hoy en Melbourne: la condicional (rojo) es distinta de la marginal. Eso es, justamente, dependencia.

---

## Independencia y regla de la cadena

Independencia: $f_{X,Y} = f_X f_Y \iff f_{Y \mid X} = f_Y$. En la figura anterior la condicional **no** es la marginal: hoy depende de ayer.

**Regla de la cadena** en el orden del tiempo:

$$
f(y_1, \dots, y_T) = f(y_1) \prod_{t=2}^{T} f(y_t \mid y_1, \dots, y_{t-1})
$$

Describir una serie = describir, paso a paso, el siguiente valor dado lo anterior. Las distribuciones completas son difíciles; resumámoslas con momentos.

---

## Momentos

![Nubes con distintas correlaciones](correlacion.png)

$$
\operatorname{Var}(Y) = \mathbb{E}[Y^2] - (\mathbb{E}Y)^2, \qquad \operatorname{Cov}(X, Y) = \mathbb{E}[XY] - \mathbb{E}X\,\mathbb{E}Y
$$

- Esperanza **lineal** siempre; covarianza **bilineal**
- $\operatorname{Var}(X + Y) = \operatorname{Var}X + \operatorname{Var}Y + 2\operatorname{Cov}(X, Y)$
- Cauchy–Schwarz: $|\operatorname{Corr}(X, Y)| \le 1$

Último panel: $Y = X^2$ tiene correlación cero aunque depende por completo de $X$; volveremos a él. Desarrollo en las notas, §1.4.2. Con muchas variables, las covarianzas se ordenan en una matriz.

---

## Matriz de covarianzas

![Media, banda y covarianzas entre instantes](momentos.png)

$\boldsymbol{\Sigma}_{st} = \operatorname{Cov}(Y_s, Y_t)$, $\quad \operatorname{Cov}(A\mathbf{Y} + \mathbf{b}) = A\boldsymbol{\Sigma}A^\top$, $\quad 0 \le \operatorname{Var}(\mathbf{a}^\top \mathbf{Y}) = \mathbf{a}^\top \boldsymbol{\Sigma}\,\mathbf{a}$

$\boldsymbol{\Sigma}$ es **simétrica y semidefinida positiva**. Hay una distribución que queda determinada solo por media y $\boldsymbol{\Sigma}$: la normal (§1.4.3).

---

## Normal multivariada: condicional

![Normal bivariada y su condicional](normal_condicional.png)

$$
\mathbf{Y}_2 \mid \mathbf{Y}_1 = \mathbf{y}_1 \sim \mathcal{N}\!\Big(\boldsymbol{\mu}_2 + \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}(\mathbf{y}_1 - \boldsymbol{\mu}_1),\; \boldsymbol{\Sigma}_{22} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}\Big)
$$

Observar el pasado mueve la media y **reduce** la varianza (§1.4.4). La media condicional merece un nombre propio.

---

## Esperanza condicional

$$
\mathbb{E}[Y \mid X = x] = \int y\, f_{Y \mid X}(y \mid x)\, dy, \qquad \mathbb{E}[Y \mid X] = m(X)
$$

1. Torre: $\mathbb{E}\big[\mathbb{E}[Y \mid X]\big] = \mathbb{E}[Y]$
2. Lo conocido sale: $\mathbb{E}[g(X) Y \mid X] = g(X)\,\mathbb{E}[Y \mid X]$
3. $X \perp Y \Rightarrow \mathbb{E}[Y \mid X] = \mathbb{E}[Y]$
4. Ortogonalidad: $\mathbb{E}\big[(Y - m(X))\, g(X)\big] = 0$
5. $\operatorname{Var}(Y) = \mathbb{E}[\operatorname{Var}(Y \mid X)] + \operatorname{Var}(\mathbb{E}[Y \mid X])$

Demostraciones en §1.4.5. Veámosla en datos reales.

---

## Con datos: temperatura de Melbourne

![Esperanza condicional estimada](condicional.png)

La curva azul es $m(x)$ estimada: el promedio de hoy entre los días con el mismo ayer. ¿Por qué esta curva y no otra?

---

## El mejor predictor

**Teorema.** Para toda $g$ con segundo momento finito,

$$
\mathbb{E}\big[(Y - g(X))^2\big] \ge \mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])^2\big]
$$

Idea: sumar y restar $m(X)$; el término cruzado se anula por ortogonalidad (§1.4.6). Si $X$ es el pasado, esto define qué es pronosticar:

$$
\hat{y}_{T+h \mid T} = \mathbb{E}[Y_{T+h} \mid Y_1, \dots, Y_T]
$$

Aun conociéndola, la banda de Melbourne no desaparece. ¿Y si la media condicional no cambia con el pasado? Distingamos grados de dependencia.

---

## Tres grados de dependencia

![Independencia, independencia en media y no correlación](dependencia_variables.png)

$$
X \perp Y \;\Longrightarrow\; \mathbb{E}[Y \mid X] = \mathbb{E}[Y] \;\Longrightarrow\; \operatorname{Cov}(X, Y) = 0
$$

Ninguna flecha se invierte: en el centro la media no cambia pero la dispersión sí; a la derecha, $Y = X^2$. Prueba en §1.4.7. La covarianza solo ve lo lineal: ¿cuál es el mejor predictor **lineal**?

---

## Proyección lineal

![Proyección lineal contra esperanza condicional](proyeccion.png)

$$
L(Y \mid 1, Z) = \beta_0 + Z^\top \beta, \qquad \beta = \operatorname{Var}(Z)^{-1}\operatorname{Cov}(Z, Y), \qquad \beta_0 = \mathbb{E}Y - \mathbb{E}Z^\top \beta
$$

Error $U = Y - L$: $\;\mathbb{E}[U] = 0$, $\mathbb{E}[ZU] = 0$. Coincide con $\mathbb{E}[Y \mid Z]$ cuando esta es lineal, como en la normal (§1.4.8). Media o recta dan un número; para describir la banda necesitamos cuantiles.

---

## Cuantiles

![Distribución empírica y pérdida asimétrica](cuantiles.png)

$$
q_\tau = F^{-1}(\tau) = \inf\{\, y : F(y) \ge \tau \,\}
$$

Mediana: $q_{0.5}$. Intervalo al 80 %: $[q_{0.1}, q_{0.9}]$. Siguiente paso: volver al proceso estocástico, o detenernos en la pérdida del panel derecho.

---

## Cada cuantil minimiza una pérdida

$$
\rho_\tau(u) = \begin{cases} \tau\, u & u \ge 0 \\ (\tau - 1)\, u & u < 0 \end{cases}
\qquad\Longrightarrow\qquad
q_\tau \in \arg\min_q \mathbb{E}\big[\rho_\tau(Y - q)\big]
$$

Derivada: $F(q) - \tau = 0$; convexa en $q$.

| Pérdida | Mejor pronóstico |
|---|---|
| Cuadrática | Media condicional |
| Absoluta | Mediana condicional |
| Asimétrica (quedarse corto ≠ pasarse) | Cuantil condicional |

Demostración en §1.4.11. Antes, ¿cuánto ayuda tener más información?

---

## Más información, menor error

![Error cuadrático según la información](informacion.png)

Temperatura de Melbourne: condicionar en ayer **y** en el mes reduce el error de 16.6 a 5.2 °C². Con las esperanzas verdaderas, condicionar en más nunca empeora: $\mathbb{E}[(Y - \mathbb{E}[Y \mid X, Z])^2] \le \mathbb{E}[(Y - \mathbb{E}[Y \mid X])^2]$ (§1.4.9). Dos identidades más sobre condicionar.

---

## Dos identidades al condicionar

![Jensen condicional y covarianza con la media condicional](jensen_cov.png)

$$
\big(\mathbb{E}[Y \mid Z]\big)^2 \le \mathbb{E}[Y^2 \mid Z], \qquad \operatorname{Cov}(Y, Z) = \operatorname{Cov}\big(\mathbb{E}[Y \mid Z], Z\big)
$$

La diferencia de la izquierda es $\operatorname{Var}(Y \mid Z) \ge 0$; a la derecha, la covarianza con $Z$ solo ve la parte de $Y$ que $Z$ explica. Pruebas en §1.4.9. Y no solo la media cambia con lo que condicionamos: también la dispersión.

---

## Cuantiles que cambian con el mes

![Cuantiles por mes](cuantiles_mes.png)

La distribución condicional al mes cambia de posición **y** de ancho: el invierno es más estrecho que el verano. ¿Por qué el cuantil es el pronóstico correcto para la pérdida asimétrica? Comprobémoslo con datos.

---

## Verificación numérica con datos reales

![Pérdidas promedio contra el pronóstico constante](perdidas.png)

Cada curva es la pérdida promedio en la temperatura de Melbourne; el mínimo cae en el cuantil, la media o la mediana empíricos. La demostración está en §1.4.11. Con estas herramientas volvemos al proceso estocástico.

---

# Tema 1.5

Momentos de un proceso

---

## Media y autocovarianza

![Media, banda y covarianzas entre instantes](momentos.png)

$$
\mu_t = \mathbb{E}[Y_t], \qquad \gamma(s, t) = \operatorname{Cov}(Y_s, Y_t), \qquad \rho(s, t) = \frac{\gamma(s, t)}{\sqrt{\gamma(s, s)\gamma(t, t)}}
$$

Con 300 realizaciones se estiman; con una sola, no. ¿Qué tiene que cumplir el proceso para que una sola baste?

---

# Tema 1.6

Estacionariedad y ergodicidad

---

## i.i.d. = idénticas + independientes

![Los cuatro casos](id_ind.png)

Idénticamente distribuidas → **estacionariedad**. Independientes → **ergodicidad**. Empecemos por lo idéntico.

---

## Estacionariedad estricta

![Distribuciones que no dependen de t](estacionaria.png)

$$
(Y_{t_1}, \dots, Y_{t_k}) \overset{d}{=} (Y_{t_1 + h}, \dots, Y_{t_k + h}) \quad \text{para todo } k,\ t_1, \dots, t_k,\ h
$$

Cada $Y_t$ tiene la misma distribución **y** la dependencia solo depende de la distancia (§1.6.2). Pedir todas las distribuciones es mucho; basta con dos momentos.

---

## Estacionariedad débil

![El proceso simulado del tema 1.3 no es estacionario](momentos.png)

$\mathbb{E}[Y_t^2] < \infty$, $\;\mu_t = \mu$, $\;\gamma(s, t) = \gamma(|s - t|)$.

Estricta con $\mathbb{E}Y_t^2 < \infty$ ⇒ débil; en la normal son equivalentes. El proceso simulado **no** es estacionario: $\operatorname{Var}(Y_t) = t$. ¿Cuándo un proceso estacionario no tiene nada que predecir?

---

## Nada que predecir: tres definiciones

| Proceso | Definición | Entre variables |
|---|---|---|
| i.i.d. | independientes, misma distribución | $X \perp Y$ |
| Diferencia de martingala | $\mathbb{E}[Y_t \mid Y_{t-1}, Y_{t-2}, \dots] = 0$ | $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$ |
| Ruido blanco | media 0, varianza $\sigma^2$, sin correlación | $\operatorname{Cov}(X, Y) = 0$ |

$$
\text{i.i.d. (media 0, varianza finita)} \;\Rightarrow\; \text{diferencia de martingala} \;\Rightarrow\; \text{ruido blanco}
$$

Es la escalera de los tres grados de dependencia, ahora entre pasado y presente.

---

## Las implicaciones no se invierten

![i.i.d., diferencia de martingala y ruido blanco](jerarquia_procesos.png)

Centro: la media no se puede predecir, la dispersión sí. Derecha: cada valor de $t$ par es el cuadrado del anterior; sin correlación, pero predecible. Pruebas en §1.6.3. Falta lo que reemplaza a la independencia.

---

## Ergodicidad

![Promedios temporales en procesos ergódicos y no ergódicos](ergodicidad.png)

Ergódico: el promedio en el tiempo de **una** realización se acerca a $\mathbb{E}[Y_t]$, porque la dependencia se desvanece con la distancia. $Y_t = Z + \varepsilon_t$ es estacionario, pero cada realización se queda en su $Z$ (§1.6.4). Con estacionariedad y ergodicidad, una sola realización basta para aprender del proceso.

---

## Promediar variables dependientes

![Media muestral con y sin dependencia](promedio.png)

$$
\operatorname{Var}(\bar{Y}) = \frac{1}{T^2} \sum_{s=1}^{T}\sum_{t=1}^{T} \operatorname{Cov}(Y_s, Y_t)
$$

i.i.d.: $\sigma^2 / T$; con dependencia, $\bar Y$ es unas tres veces más dispersa. Desarrollo en §1.6.5. ¿Y si ni siquiera existe la media?

---

## Estacionaria sin media

![Promedios de normales y de Cauchy](cauchy.png)

Cauchy i.i.d. es estrictamente estacionaria pero no tiene media, así que no es débilmente estacionaria: el promedio de 1000 valores es tan disperso como el de 10. En la práctica, además, no hay una serie sino muchas.

---

# Tema 1.7

Formato panel

---

## Formato panel

Muchas series en una tabla **larga**: una fila por observación.

| Columna | Contenido |
|---|---|
| `unique_id` | Identificador de la serie |
| `ds` | Marca de tiempo (fecha) |
| `y` | Valor |

Otras variables (precio, feriados) van como columnas adicionales. Construyámoslo con `polars`.

---

## Panel con `polars`

```python
panel = (
    pl.read_csv(OWID, columns=["country", "year", "co2_per_capita"],
                schema_overrides={"co2_per_capita": pl.Float64})
    .filter(pl.col("country").is_in(PAISES), pl.col("year") >= 1950)
    .select(
        pl.col("country").alias("unique_id"),
        pl.date(pl.col("year"), 1, 1).alias("ds"),
        pl.col("co2_per_capita").alias("y"),
    )
    .drop_nulls()
    .sort("unique_id", "ds")
)
```

¿Cómo se ve el resultado?

---

## La tabla y las series

![Tabla larga y gráfica del panel](panel.png)

Cada color es un `unique_id`: un bloque de filas en la tabla = una línea en la gráfica. Así se organizan todas las series del curso; algunos detalles causan errores silenciosos.

---

## Errores silenciosos

- `ds` como fecha, no texto; `y` numérica
- Frecuencia y huecos: fecha ausente ≠ cero
- Ordena por `unique_id`, `ds` antes de usar el valor anterior (`shift`)
- Ancho ↔ largo: `pivot` / `unpivot`

Largo escala a miles de series de distinta longitud con el mismo código. Dos de estos detalles se ven mejor con datos reales. Y después, ¿a dónde vamos con todo esto?

---

## Huecos reales

![Fechas faltantes en Melbourne](huecos.png)

```python
completas = pl.DataFrame({"Date": pl.date_range(df["Date"].min(), df["Date"].max(), "1d", eager=True)})
faltan = completas.join(df, on="Date", how="anti")   # 1984-12-31 y 1988-12-31
```

Con la serie completa, falta decidir su forma: ancha o larga.

---

## Ancho ↔ largo

![Formato ancho y largo](ancho_largo.png)

```python
ancho = panel.pivot(on="unique_id", index="ds", values="y")
largo = ancho.unpivot(index="ds", variable_name="unique_id", value_name="y")
```

Con el panel en forma, ¿a dónde vamos con todo esto?

---

# Tema 1.8

El arco del curso

---

## El arco del curso

| Bloque | Semanas |
|---|---|
| Fundamentos | 1–4 |
| Clásicos: ETS, ARIMA | 5–7 |
| Probabilístico | 8 |
| ML | 9 |
| Negocio: del pronóstico a la decisión | 10, 15 |
| Deep learning y fundacionales | 11–13 |
| Jerárquicos | 14 |

Hilo común: aproximar la distribución del futuro dado el pasado y elegir media, mediana o cuantil según el costo.

---

## Para pensar

- Si revuelves el orden de los días, ¿qué cambia en la figura de Melbourne?
- ¿Qué es $\omega$ en una serie de tu trabajo? ¿Tiene sentido "otra realización"?
- ¿Te parece ergódica la temperatura mínima de Melbourne? ¿Y el CO₂ per cápita de México?
- ¿Cuándo te importa más no quedarte corto que pasarte? ¿Qué cuantil pronosticarías?
