# Introducción a las series de tiempo

Semana 1 · Series de Tiempo · ITAM

---

## Hoy

1. ¿Qué es una serie de tiempo? Definición formal
2. Repaso de probabilidad: lo que usa el resto del curso
3. Formato panel: `unique_id`, `ds`, `y`
4. El arco del curso

---

## Cuatro series reales

![Cuatro series reales](ejemplos.png)

Tendencia, estacionalidad, ciclos irregulares, cambios de régimen.

---

## ¿Por qué no es ML tradicional?

- ML supone filas **i.i.d.**: eso justifica el split aleatorio
- En una serie falla dos veces:
  - **no independientes:** el pasado informa el futuro
  - **no idénticamente distribuidas:** la media y la varianza cambian
- Consecuencias en las semanas 2 y 3

---

## Proceso estocástico

Espacio de probabilidad $(\Omega, \mathcal{F}, \mathbb{P})$.

**Proceso estocástico:** familia $\{Y_t : t \in \mathcal{T}\}$ de variables aleatorias sobre el mismo espacio. Aquí $\mathcal{T} = \mathbb{Z}$: tiempo discreto y equiespaciado.

$$
(t, \omega) \mapsto Y_t(\omega)
$$

- Fijo $t$: $Y_t$ es una **variable aleatoria**
- Fijo $\omega$: $t \mapsto Y_t(\omega)$ es una **realización** (trayectoria)

---

## Serie de tiempo

Un tramo finito de **una** realización:

$$
y_1, \dots, y_T, \qquad y_t = Y_t(\omega)
$$

- Mayúsculas: variable aleatoria. Minúsculas: valor observado
- Con datos i.i.d. hay $n$ réplicas; aquí cada $Y_t$ se observa **una vez**
- Aprender del proceso exige regularidad en el tiempo → estacionariedad (semana 2)

---

## Distribución de un proceso

Distribuciones **finito-dimensionales**: para $t_1 < \dots < t_k$,

$$
F_{t_1, \dots, t_k}(y_1, \dots, y_k) = \mathbb{P}(Y_{t_1} \le y_1, \dots, Y_{t_k} \le y_k)
$$

Las marginales de cada $Y_t$ **no bastan**: la dependencia temporal vive en las conjuntas.

---

## Conjunta, marginal, condicional

$$
f_Y(y) = \int f_{X,Y}(x, y)\, dx, \qquad f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)}
$$

Independencia: $f_{X,Y} = f_X f_Y \iff f_{Y \mid X} = f_Y$.

**Regla de la cadena** en el orden del tiempo:

$$
f(y_1, \dots, y_T) = f(y_1) \prod_{t=2}^{T} f(y_t \mid y_1, \dots, y_{t-1})
$$

Cada factor es una predictiva a un paso: base de la verosimilitud de ARIMA y ETS.

---

## Momentos

$$
\operatorname{Var}(Y) = \mathbb{E}[Y^2] - (\mathbb{E}Y)^2, \qquad \operatorname{Cov}(X, Y) = \mathbb{E}[XY] - \mathbb{E}X\,\mathbb{E}Y
$$

- Esperanza **lineal** siempre
- Covarianza **bilineal**: $\operatorname{Cov}\big(\sum a_i X_i, \sum b_j Y_j\big) = \sum_{i,j} a_i b_j \operatorname{Cov}(X_i, Y_j)$
- $\operatorname{Var}(X + Y) = \operatorname{Var}X + \operatorname{Var}Y + 2\operatorname{Cov}(X, Y)$
- Cauchy–Schwarz: $|\operatorname{Corr}(X, Y)| \le 1$

---

## Covarianza cero ≠ independencia

$X \sim \mathcal{N}(0, 1)$, $\; Y = X^2$:

$$
\operatorname{Cov}(X, Y) = \mathbb{E}[X^3] = 0
$$

pero $Y$ es función de $X$.

La covarianza mide dependencia **lineal**. Ruido blanco ≠ ruido i.i.d.

---

## Matriz de covarianzas

$\mathbf{Y} = (Y_1, \dots, Y_T)^\top$, $\; \boldsymbol{\Sigma}_{st} = \operatorname{Cov}(Y_s, Y_t)$.

$$
\operatorname{Cov}(A\mathbf{Y} + \mathbf{b}) = A\boldsymbol{\Sigma}A^\top, \qquad 0 \le \operatorname{Var}(\mathbf{a}^\top \mathbf{Y}) = \mathbf{a}^\top \boldsymbol{\Sigma}\,\mathbf{a}
$$

$\boldsymbol{\Sigma}$ es **simétrica y semidefinida positiva**.

Restringe qué puede ser una autocovarianza (semana 2) y sostiene MinT (semana 14).

---

## Normal multivariada: condicional

$$
\mathbf{Y}_2 \mid \mathbf{Y}_1 = \mathbf{y}_1 \sim \mathcal{N}\!\Big(\boldsymbol{\mu}_2 + \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}(\mathbf{y}_1 - \boldsymbol{\mu}_1),\; \boldsymbol{\Sigma}_{22} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}\Big)
$$

Si $\mathbf{Y}_1$ es el pasado y $\mathbf{Y}_2$ el futuro:

- la media condicional es **lineal** en el pasado
- la varianza condicional **no depende** de lo observado y no supera $\boldsymbol{\Sigma}_{22}$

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

Todos los modelos del curso, del naive a un Transformer, aproximan esta función del pasado.

---

## Con datos: temperatura de Melbourne

![Esperanza condicional estimada](condicional.png)

---

## Cuantiles

$$
q_\tau = F^{-1}(\tau) = \inf\{\, y : F(y) \ge \tau \,\}
$$

- Bien definido con saltos (demanda discreta) o tramos planos
- Mediana: $q_{0.5}$. Intervalo al 80 %: $[q_{0.1}, q_{0.9}]$

---

## Cada cuantil minimiza una pérdida

Pérdida pinball:

$$
\rho_\tau(u) = \begin{cases} \tau\, u & u \ge 0 \\ (\tau - 1)\, u & u < 0 \end{cases}
\qquad\Longrightarrow\qquad
q_\tau \in \arg\min_q \mathbb{E}\big[\rho_\tau(Y - q)\big]
$$

Derivada: $F(q) - \tau = 0$; convexa en $q$.

| Pérdida | Pronóstico óptimo |
|---|---|
| Cuadrática | Media condicional |
| Absoluta | Mediana condicional |
| Asimétrica (faltante vs. sobrante) | Cuantil condicional → *newsvendor*, semana 10 |

---

## Promediar variables dependientes

$$
\operatorname{Var}(\bar{Y}) = \frac{1}{T^2} \sum_{s=1}^{T}\sum_{t=1}^{T} \operatorname{Cov}(Y_s, Y_t)
$$

- i.i.d.: solo la diagonal $\Rightarrow \sigma^2 / T$
- Covarianzas positivas: $\bar{Y}$ es **menos precisa** de lo que crees
- Si no decaen, promediar en el tiempo puede no aprender $\mu$

---

## Momentos de un proceso

$$
\mu_t = \mathbb{E}[Y_t], \qquad \gamma(s, t) = \operatorname{Cov}(Y_s, Y_t), \qquad \rho(s, t) = \frac{\gamma(s, t)}{\sqrt{\gamma(s, s)\gamma(t, t)}}
$$

- Con una realización, no se pueden estimar si dependen de $s$ y $t$ libremente
- Semana 2: $\mu_t = \mu$ y $\gamma(s, t) = \gamma(|s - t|)$ → estacionariedad débil

---

## Formato panel

Muchas series en una tabla **larga**: una fila por observación.

| Columna | Contenido |
|---|---|
| `unique_id` | Identificador de la serie |
| `ds` | Marca de tiempo (fecha) |
| `y` | Valor |

Exógenas: columnas adicionales. Es la entrada de `statsforecast`, `mlforecast`, `neuralforecast`, `hierarchicalforecast`.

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

## Cinco series, un panel

![Panel de CO₂ per cápita](panel.png)

---

## Errores silenciosos

- `ds` como fecha, no texto; `y` numérica
- Frecuencia y huecos: fecha ausente ≠ cero
- Ordena por `unique_id`, `ds` antes de usar rezagos
- Ancho ↔ largo: `pivot` / `unpivot`

¿Por qué largo? Escala a miles de series, permite **modelos globales** (semana 9) y **jerarquías** (semana 14).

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
