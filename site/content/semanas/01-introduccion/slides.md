# Introducción a las series de tiempo

Semana 1 · Series de Tiempo · ITAM

---

## Hoy

1. Tema 1.1 · ¿Qué es una serie de tiempo?
2. Tema 1.2 · Por qué no es ML tradicional
3. Tema 1.3 · Proceso estocástico
4. Tema 1.4 · Repaso de probabilidad y estadística
5. Tema 1.5 · Momentos de un proceso
6. Tema 1.6 · Formato panel
7. Tema 1.7 · El arco del curso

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

El error real es 2.5 veces el reportado. Para entender por qué el orden importa tanto, necesitamos un lenguaje para "una serie como resultado del azar".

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
- Aprender del proceso exige que tenga alguna regularidad en el tiempo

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

Mira el último panel: correlación cero, pero dependencia perfecta.

---

## Covarianza cero ≠ independencia

$X \sim \mathcal{N}(0, 1)$, $\; Y = X^2$:

$$
\operatorname{Cov}(X, Y) = \mathbb{E}[X^3] = 0
$$

pero $Y$ es función de $X$. La covarianza mide dependencia **lineal**. Con muchas variables a la vez, las covarianzas se ordenan en una matriz.

---

## Matriz de covarianzas

![Media, banda y covarianzas entre instantes](momentos.png)

$\boldsymbol{\Sigma}_{st} = \operatorname{Cov}(Y_s, Y_t)$, $\quad \operatorname{Cov}(A\mathbf{Y} + \mathbf{b}) = A\boldsymbol{\Sigma}A^\top$, $\quad 0 \le \operatorname{Var}(\mathbf{a}^\top \mathbf{Y}) = \mathbf{a}^\top \boldsymbol{\Sigma}\,\mathbf{a}$

$\boldsymbol{\Sigma}$ es **simétrica y semidefinida positiva**. Hay una distribución que queda determinada solo por media y $\boldsymbol{\Sigma}$: la normal.

---

## Normal multivariada: condicional

![Normal bivariada y su condicional](normal_condicional.png)

$$
\mathbf{Y}_2 \mid \mathbf{Y}_1 = \mathbf{y}_1 \sim \mathcal{N}\!\Big(\boldsymbol{\mu}_2 + \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}(\mathbf{y}_1 - \boldsymbol{\mu}_1),\; \boldsymbol{\Sigma}_{22} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}\Big)
$$

Observar el pasado mueve la media y **reduce** la varianza. La media condicional merece un nombre propio.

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

Veámosla en datos reales.

---

## Con datos: temperatura de Melbourne

![Esperanza condicional estimada](condicional.png)

La curva azul es $m(x)$ estimada: el promedio de hoy entre los días con el mismo ayer. ¿Por qué esta curva y no otra?

---

## El mejor predictor cuadrático

**Teorema.** Para toda $g$ con segundo momento finito,

$$
\mathbb{E}\big[(Y - g(X))^2\big] \ge \mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])^2\big]
$$

*Demostración.* Suma y resta $m(X)$:

$$
\mathbb{E}(Y - g)^2 = \mathbb{E}(Y - m)^2 + 2\,\underbrace{\mathbb{E}\big[(Y - m)(m - g)\big]}_{= 0 \text{ por ortogonalidad}} + \underbrace{\mathbb{E}(m - g)^2}_{\ge 0} \qquad \blacksquare
$$

Si $X$ es el pasado, esto define qué es pronosticar.

---

## Pronosticar = esperanza condicional

$$
\hat{y}_{T+h \mid T} = \mathbb{E}[Y_{T+h} \mid Y_1, \dots, Y_T]
$$

- En la figura de Melbourne: $T$ = ayer, $h = 1$
- Pronosticar bien = aproximar bien esta función del pasado
- Aun conociéndola, la banda no desaparece: queda incertidumbre

Para describir esa banda necesitamos cuantiles.

---

## Cuantiles

![Distribución empírica y pérdida asimétrica](cuantiles.png)

$$
q_\tau = F^{-1}(\tau) = \inf\{\, y : F(y) \ge \tau \,\}
$$

Mediana: $q_{0.5}$. Intervalo al 80 %: $[q_{0.1}, q_{0.9}]$. Igual que la media, cada cuantil es la respuesta óptima a una pérdida (panel derecho).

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

Con estas herramientas podemos volver al proceso estocástico, o profundizar antes en esperanza condicional y cuantiles.

---

## Más información, menor error

![Error cuadrático según la información](informacion.png)

Temperatura de Melbourne: condicionar en ayer **y** en el mes reduce el error de 16.6 a 5.2 °C². ¿Siempre ayuda agregar información?

---

## Por qué más información nunca empeora

Si $g(X)$ es función de $X$, también es función de $(X, Z)$. Por el teorema del mejor predictor:

$$
\mathbb{E}\big[(Y - \mathbb{E}[Y \mid X, Z])^2\big] \le \mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])^2\big]
$$

Torre generalizada: $\mathbb{E}\big[\mathbb{E}[Y \mid X, Z] \mid X\big] = \mathbb{E}[Y \mid X]$.

Ojo: con estimaciones, celdas con pocos datos hacen que el error medido en la misma muestra sea optimista. En la normal, el efecto de condicionar tiene fórmula exacta.

---

## Derivación: normal bivariada condicional

Sea $\beta = \Sigma_{21}/\Sigma_{11}$ y $\varepsilon = Y_2 - \mu_2 - \beta (Y_1 - \mu_1)$.

1. $\operatorname{Cov}(\varepsilon, Y_1) = \Sigma_{21} - \beta\,\Sigma_{11} = 0$
2. $(\varepsilon, Y_1)$ es normal conjunta (transformación lineal) $\Rightarrow$ covarianza cero **implica** independencia
3. $\operatorname{Var}(\varepsilon) = \Sigma_{22} - 2\beta\Sigma_{21} + \beta^2\Sigma_{11} = \Sigma_{22} - \Sigma_{21}^2/\Sigma_{11}$

Entonces $Y_2 \mid Y_1 = y_1 \sim \mathcal{N}\big(\mu_2 + \beta(y_1 - \mu_1),\; \Sigma_{22} - \Sigma_{21}^2/\Sigma_{11}\big)$. $\blacksquare$

---

## La derivación, en la figura

![Normal bivariada y su condicional](normal_condicional.png)

Pendiente de la recta: $\beta$. Ancho de la curva roja: $\sqrt{\operatorname{Var}(\varepsilon)}$, el mismo para todo $y_1$. En datos reales, en cambio, el ancho sí puede cambiar.

---

## Cuantiles que cambian con el mes

![Cuantiles por mes](cuantiles_mes.png)

La distribución condicional al mes cambia de posición **y** de ancho: el invierno es más estrecho que el verano. ¿Por qué el cuantil es el pronóstico correcto para la pérdida asimétrica?

---

## Derivación: cada cuantil minimiza $\rho_\tau$

$$
L(q) = \mathbb{E}\big[\rho_\tau(Y - q)\big] = \tau \int_q^\infty (y - q) f(y)\, dy + (1 - \tau)\int_{-\infty}^q (q - y) f(y)\, dy
$$

Por la regla de Leibniz (los términos de frontera valen cero):

$$
L'(q) = -\tau\,\big(1 - F(q)\big) + (1 - \tau)\, F(q) = F(q) - \tau, \qquad L''(q) = f(q) \ge 0
$$

$L$ es convexa y $L'(q_\tau) = 0$. $\blacksquare$ Comprobémoslo con datos.

---

## Verificación numérica con datos reales

![Pérdidas promedio contra el pronóstico constante](perdidas.png)

Cada curva es la pérdida promedio en la temperatura de Melbourne; el mínimo cae en el cuantil, la media o la mediana empíricos. Con estas herramientas volvemos al proceso estocástico.

---

# Tema 1.5

Momentos de un proceso

---

## Media y autocovarianza

![Media, banda y covarianzas entre instantes](momentos.png)

$$
\mu_t = \mathbb{E}[Y_t], \qquad \gamma(s, t) = \operatorname{Cov}(Y_s, Y_t), \qquad \rho(s, t) = \frac{\gamma(s, t)}{\sqrt{\gamma(s, s)\gamma(t, t)}}
$$

Con 300 realizaciones se estiman; con una sola, no. ¿Y si promediamos en el tiempo?

---

## Promediar variables dependientes

![Media muestral con y sin dependencia](promedio.png)

$$
\operatorname{Var}(\bar{Y}) = \frac{1}{T^2} \sum_{s=1}^{T}\sum_{t=1}^{T} \operatorname{Cov}(Y_s, Y_t)
$$

i.i.d.: $\sigma^2 / T$; con dependencia, $\bar Y$ es unas tres veces más dispersa. En la práctica, además, no hay una serie sino muchas.

---

# Tema 1.6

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

Cada color es un `unique_id`: un bloque de filas en la tabla = una línea en la gráfica. Ojo con algunos detalles.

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

# Tema 1.7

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
- ¿Cuándo te importa más no quedarte corto que pasarte? ¿Qué cuantil pronosticarías?
