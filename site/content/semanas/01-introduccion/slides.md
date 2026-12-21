# Introducción a las series de tiempo

Semana 1 · Series de Tiempo · ITAM

---

## Hoy

1. ¿Qué es una serie de tiempo? Sus componentes
2. Definición formal: proceso estocástico y realización
3. Repaso de probabilidad
4. Formato panel: `unique_id`, `ds`, `y`
5. El arco del curso

---

## Cuatro series reales

![Cuatro series reales](ejemplos.png)

¿Qué tienen en común? ¿En qué se distinguen?

---

## Tendencia

Movimiento de **largo plazo** del nivel de la serie: no se repite, acumula.

![Población de México](tendencia.png)

La tendencia no tiene que ser una recta: aquí el crecimiento se desacelera.

---

## Estacionalidad

Patrón que se repite con un **periodo fijo de calendario** (día, semana, año).

![Temperatura mínima en Melbourne](estacionalidad.png)

Cada año dibuja casi la misma curva: frío en junio–julio, calor en enero.

---

## Ciclos irregulares

Subidas y bajadas recurrentes **sin periodo fijo**.

![Manchas solares](ciclos.png)

No es estacionalidad: la distancia y la altura entre picos cambian.

---

## Cambios de régimen

El comportamiento de la serie **cambia de golpe** a partir de una fecha.

![CO₂ per cápita en México](regimen.png)

Lo aprendido antes del quiebre puede no servir después.

---

## ¿Por qué no es ML tradicional?

- ML supone filas **i.i.d.**: eso justifica el split aleatorio
- En una serie falla dos veces:
  - **no independientes:** el pasado informa el futuro
  - **no idénticamente distribuidas:** la media y la varianza cambian

---

## Split aleatorio vs. split temporal

![Split aleatorio y temporal](split.png)

Con split aleatorio, el modelo "ve" meses vecinos e incluso posteriores a los de prueba: el error medido es optimista.

---

## Variable aleatoria: fijo $t$

![Muchas realizaciones y la distribución en un instante](variable_aleatoria.png)

Antes de observar, $Y_{60}$ no es un número: es una **distribución** de valores posibles.

---

## Proceso estocástico

Espacio de probabilidad $(\Omega, \mathcal{F}, \mathbb{P})$.

**Proceso estocástico:** familia $\{Y_t : t \in \mathcal{T}\}$ de variables aleatorias sobre el mismo espacio. Aquí $\mathcal{T} = \mathbb{Z}$: tiempo discreto y equiespaciado.

$$
(t, \omega) \mapsto Y_t(\omega)
$$

- Fijo $t$: $Y_t$ es una **variable aleatoria** (diapositiva anterior)
- Fijo $\omega$: $t \mapsto Y_t(\omega)$ es una **realización** (siguiente)

---

## Realización: fijo $\omega$

![Una realización entre muchas](realizacion.png)

Una serie de tiempo es un tramo finito de **una** realización: $y_1, \dots, y_T$ con $y_t = Y_t(\omega)$.

---

## Una sola realización

- Mayúsculas: variable aleatoria. Minúsculas: valor observado
- Con datos i.i.d. hay $n$ réplicas; aquí cada $Y_t$ se observa **una vez**
- La línea roja es todo lo que tenemos; las grises nunca las vemos
- Aprender del proceso exige que tenga alguna regularidad en el tiempo

---

## Distribución de un proceso

![Cortes en t1 y t2 y su dispersión conjunta](finito_dimensional.png)

$$
F_{t_1, \dots, t_k}(y_1, \dots, y_k) = \mathbb{P}(Y_{t_1} \le y_1, \dots, Y_{t_k} \le y_k)
$$

Las distribuciones de cada corte **no bastan**: la dependencia vive en la nube conjunta.

---

## Conjunta, marginal, condicional

![Conjunta, marginales y condicional con temperaturas](conjunta.png)

$$
f_Y(y) = \int f_{X,Y}(x, y)\, dx, \qquad f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)}
$$

---

## Independencia y regla de la cadena

Independencia: $f_{X,Y} = f_X f_Y \iff f_{Y \mid X} = f_Y$. En la figura anterior la condicional (rojo) **no** es la marginal (azul): hoy depende de ayer.

**Regla de la cadena** en el orden del tiempo:

$$
f(y_1, \dots, y_T) = f(y_1) \prod_{t=2}^{T} f(y_t \mid y_1, \dots, y_{t-1})
$$

Describir una serie completa = describir, paso a paso, el siguiente valor dado todo lo anterior.

---

## Momentos

![Nubes con distintas correlaciones](correlacion.png)

$$
\operatorname{Var}(Y) = \mathbb{E}[Y^2] - (\mathbb{E}Y)^2, \qquad \operatorname{Cov}(X, Y) = \mathbb{E}[XY] - \mathbb{E}X\,\mathbb{E}Y
$$

- Esperanza **lineal** siempre; covarianza **bilineal**
- $\operatorname{Var}(X + Y) = \operatorname{Var}X + \operatorname{Var}Y + 2\operatorname{Cov}(X, Y)$
- Cauchy–Schwarz: $|\operatorname{Corr}(X, Y)| \le 1$

---

## Covarianza cero ≠ independencia

$X \sim \mathcal{N}(0, 1)$, $\; Y = X^2$ (último panel):

$$
\operatorname{Cov}(X, Y) = \mathbb{E}[X^3] = 0
$$

pero $Y$ es función de $X$. La covarianza mide dependencia **lineal**.

---

## Matriz de covarianzas

![Media, banda y covarianzas entre instantes](momentos.png)

$\boldsymbol{\Sigma}_{st} = \operatorname{Cov}(Y_s, Y_t)$, $\quad \operatorname{Cov}(A\mathbf{Y} + \mathbf{b}) = A\boldsymbol{\Sigma}A^\top$, $\quad 0 \le \operatorname{Var}(\mathbf{a}^\top \mathbf{Y}) = \mathbf{a}^\top \boldsymbol{\Sigma}\,\mathbf{a}$

$\boldsymbol{\Sigma}$ es **simétrica y semidefinida positiva**.

---

## Normal multivariada: condicional

![Normal bivariada y su condicional](normal_condicional.png)

$$
\mathbf{Y}_2 \mid \mathbf{Y}_1 = \mathbf{y}_1 \sim \mathcal{N}\!\Big(\boldsymbol{\mu}_2 + \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}(\mathbf{y}_1 - \boldsymbol{\mu}_1),\; \boldsymbol{\Sigma}_{22} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}\Big)
$$

Media **lineal** en el pasado; varianza **menor** que la marginal y sin depender de lo observado.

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

---

## Con datos: temperatura de Melbourne

![Esperanza condicional estimada](condicional.png)

La curva azul es $m(x)$ estimada: el promedio de hoy entre los días con el mismo ayer.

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

---

## Pronosticar = esperanza condicional

$$
\hat{y}_{T+h \mid T} = \mathbb{E}[Y_{T+h} \mid Y_1, \dots, Y_T]
$$

- En la figura de Melbourne: $T$ = ayer, $h = 1$
- Pronosticar bien = aproximar bien esta función del pasado
- Aun conociéndola, la banda no desaparece: queda incertidumbre

---

## Cuantiles

![Distribución empírica y pérdida asimétrica](cuantiles.png)

$$
q_\tau = F^{-1}(\tau) = \inf\{\, y : F(y) \ge \tau \,\}
$$

Mediana: $q_{0.5}$. Intervalo al 80 %: $[q_{0.1}, q_{0.9}]$.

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

---

## Promediar variables dependientes

![Media muestral con y sin dependencia](promedio.png)

$$
\operatorname{Var}(\bar{Y}) = \frac{1}{T^2} \sum_{s=1}^{T}\sum_{t=1}^{T} \operatorname{Cov}(Y_s, Y_t)
$$

i.i.d.: solo la diagonal $\Rightarrow \sigma^2 / T$. Covarianzas positivas: $\bar{Y}$ es **menos precisa**.

---

## Momentos de un proceso

![Media, banda y covarianzas entre instantes](momentos.png)

$$
\mu_t = \mathbb{E}[Y_t], \qquad \gamma(s, t) = \operatorname{Cov}(Y_s, Y_t), \qquad \rho(s, t) = \frac{\gamma(s, t)}{\sqrt{\gamma(s, s)\gamma(t, t)}}
$$

Con una sola realización, no se pueden estimar si dependen de $s$ y $t$ libremente.

---

## Formato panel

Muchas series en una tabla **larga**: una fila por observación.

| Columna | Contenido |
|---|---|
| `unique_id` | Identificador de la serie |
| `ds` | Marca de tiempo (fecha) |
| `y` | Valor |

Otras variables (precio, feriados) van como columnas adicionales.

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

---

## La tabla y las series

![Tabla larga y gráfica del panel](panel.png)

Cada color es un `unique_id`: un bloque de filas en la tabla = una línea en la gráfica.

---

## Errores silenciosos

- `ds` como fecha, no texto; `y` numérica
- Frecuencia y huecos: fecha ausente ≠ cero
- Ordena por `unique_id`, `ds` antes de usar rezagos (`shift`)
- Ancho ↔ largo: `pivot` / `unpivot`

Largo escala a miles de series de distinta longitud con el mismo código.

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
