---
title: "1. Introducción"
weight: 1
outputs: [html, slides]
---

[Abrir la presentación →](slides.html)

**Al terminar:** defines con precisión qué es una serie de tiempo, manejas las herramientas de probabilidad que usa el resto del curso (momentos, distribuciones conjuntas, esperanza condicional y cuantiles) y sabes guardar muchas series en formato panel con `polars`.

## 1. ¿Qué es una serie de tiempo?

Una serie de tiempo es una colección de observaciones de una misma magnitud registradas en instantes ordenados: ventas diarias de un producto, la temperatura mínima de cada día, el número mensual de pasajeros de una aerolínea. Lo que la distingue de los datos que usaste en aprendizaje de máquina no es que tenga una columna de fecha, sino que **el orden importa**: lo que pasó ayer dice algo sobre lo que pasará hoy.

![Cuatro series reales](ejemplos.png)

Las cuatro series anteriores muestran casi todo lo que estudiaremos:

- **Pasajeros aéreos:** tendencia creciente y un patrón que se repite cada 12 meses, con amplitud que crece con el nivel.
- **Temperatura mínima en Melbourne:** estacionalidad anual muy marcada y mucho ruido de un día a otro.
- **Manchas solares:** ciclos de unos 11 años, pero de longitud y amplitud irregulares; no es una estacionalidad de calendario.
- **CO₂ per cápita en México:** sin estacionalidad (es anual), con cambios de régimen: crecimiento hasta 1982, meseta y descenso reciente.

En ML tradicional suponemos que las filas $(x_i, y_i)$ son **independientes e idénticamente distribuidas** (i.i.d.). Ese supuesto es el que justifica partir los datos al azar en entrenamiento y prueba. En una serie de tiempo falla por partida doble: las observaciones no son independientes (hay dependencia temporal) y frecuentemente tampoco idénticamente distribuidas (la media o la varianza cambian con el tiempo). Las semanas 2 y 3 sacan las consecuencias; esta semana ponemos el lenguaje.

## 2. Definiciones

Trabajamos sobre un espacio de probabilidad $(\Omega, \mathcal{F}, \mathbb{P})$: $\Omega$ es el conjunto de resultados posibles, $\mathcal{F}$ los eventos a los que asignamos probabilidad y $\mathbb{P}$ la medida de probabilidad. Una **variable aleatoria** es una función (medible) $Y : \Omega \to \mathbb{R}$.

{{< callout type="info" >}}
**Proceso estocástico.** Dado un conjunto de índices $\mathcal{T}$, un proceso estocástico es una familia de variables aleatorias $\{Y_t : t \in \mathcal{T}\}$ definidas sobre el mismo espacio de probabilidad. En este curso $\mathcal{T} = \mathbb{Z}$ o $\mathcal{T} = \{1, 2, \dots\}$: tiempo discreto y equiespaciado.
{{< /callout >}}

Un proceso es una función de dos argumentos, $(t, \omega) \mapsto Y_t(\omega)$, y se puede leer de dos maneras:

- **Fijando $t$:** $Y_t$ es una variable aleatoria; describe la incertidumbre sobre el valor en el instante $t$.
- **Fijando $\omega$:** $t \mapsto Y_t(\omega)$ es una sucesión de números, llamada **realización** o **trayectoria** del proceso.

{{< callout type="info" >}}
**Serie de tiempo.** Es un tramo finito de una realización: los números $y_1, y_2, \dots, y_T$ con $y_t = Y_t(\omega)$ para un único $\omega$. Usamos mayúsculas ($Y_t$) para la variable aleatoria y minúsculas ($y_t$) para el valor observado.
{{< /callout >}}

Esta distinción es el problema central de la disciplina: **observamos una sola realización** y queremos aprender sobre el proceso que la generó. Con datos i.i.d. tenemos $n$ réplicas de la misma distribución; con una serie, cada $Y_t$ se observa exactamente una vez. Solo hay esperanza si el proceso tiene alguna regularidad en el tiempo (estacionariedad, semana 2) que permita sustituir promedios sobre $\omega$ por promedios sobre $t$.

**Distribución de un proceso.** Lo que el proceso "es" desde el punto de vista probabilístico queda determinado por sus **distribuciones finito-dimensionales**: para cualesquiera $t_1 < \dots < t_k$, la distribución conjunta de $(Y_{t_1}, \dots, Y_{t_k})$,

$$
F_{t_1, \dots, t_k}(y_1, \dots, y_k) = \mathbb{P}(Y_{t_1} \le y_1, \dots, Y_{t_k} \le y_k).
$$

Conocer la distribución de cada $Y_t$ por separado no basta: dos procesos con las mismas marginales pueden tener dependencias temporales completamente distintas. Por eso el repaso de probabilidad que sigue pone el énfasis en distribuciones **conjuntas** y en la **covarianza**.

## 3. Repaso de probabilidad

Lo que sigue es exactamente lo que se usará más adelante: la covarianza da lugar a la autocovarianza (semana 2), la esperanza condicional define qué es un pronóstico puntual (todo el curso) y los cuantiles definen los pronósticos probabilísticos (semana 8) y la decisión óptima de inventario (semana 10).

### 3.1 Distribuciones conjunta, marginal y condicional

Para un vector aleatorio $(X, Y)$ con densidad conjunta $f_{X,Y}$:

- **Marginal:** $f_Y(y) = \int f_{X,Y}(x, y)\, dx$.
- **Condicional:** si $f_X(x) > 0$, $\; f_{Y \mid X}(y \mid x) = \dfrac{f_{X,Y}(x, y)}{f_X(x)}$.
- **Independencia:** $X \perp Y$ si y solo si $f_{X,Y}(x, y) = f_X(x) f_Y(y)$ para todo $(x, y)$, equivalentemente $f_{Y \mid X}(y \mid x) = f_Y(y)$: conocer $X$ no cambia la distribución de $Y$.

En el caso discreto se sustituyen densidades por probabilidades y las integrales por sumas. Aplicando la definición de condicional repetidamente se obtiene la **regla de la cadena**, que en series de tiempo factoriza la distribución conjunta en el orden natural del tiempo:

$$
f(y_1, \dots, y_T) = f(y_1)\, \prod_{t=2}^{T} f(y_t \mid y_1, \dots, y_{t-1}).
$$

Cada factor es una distribución **predictiva a un paso**. Esta identidad es la base de la verosimilitud de los modelos ARIMA y ETS (semanas 5–7) y de los modelos autorregresivos de deep learning.

### 3.2 Esperanza, varianza, covarianza

$$
\mathbb{E}[Y] = \int y\, f_Y(y)\, dy, \qquad \mathbb{E}[g(X, Y)] = \iint g(x, y)\, f_{X,Y}(x, y)\, dx\, dy.
$$

La esperanza es **lineal**: $\mathbb{E}[aX + bY + c] = a\,\mathbb{E}[X] + b\,\mathbb{E}[Y] + c$, sin importar si $X$ y $Y$ son independientes.

$$
\operatorname{Var}(Y) = \mathbb{E}\big[(Y - \mathbb{E}Y)^2\big] = \mathbb{E}[Y^2] - (\mathbb{E}Y)^2,
$$

$$
\operatorname{Cov}(X, Y) = \mathbb{E}\big[(X - \mathbb{E}X)(Y - \mathbb{E}Y)\big] = \mathbb{E}[XY] - \mathbb{E}[X]\,\mathbb{E}[Y],
\qquad
\operatorname{Corr}(X, Y) = \frac{\operatorname{Cov}(X, Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}.
$$

Propiedades que usaremos sin volver a demostrarlas:

1. **Bilinealidad:** $\operatorname{Cov}\big(\sum_i a_i X_i, \sum_j b_j Y_j\big) = \sum_i \sum_j a_i b_j \operatorname{Cov}(X_i, Y_j)$, y $\operatorname{Cov}(X, X) = \operatorname{Var}(X)$.
2. **Varianza de una suma:** $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$.
3. **Cauchy–Schwarz:** $|\operatorname{Cov}(X, Y)| \le \sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}$, de donde $-1 \le \operatorname{Corr}(X, Y) \le 1$, con igualdad si y solo si $Y = a + bX$ casi seguramente.
4. **Independencia implica covarianza cero, pero no al revés.** Si $X \sim \mathcal{N}(0, 1)$ y $Y = X^2$, entonces $\operatorname{Cov}(X, Y) = \mathbb{E}[X^3] = 0$, aunque $Y$ es función de $X$. La covarianza solo mide dependencia **lineal**.

El punto 4 reaparecerá: "ruido blanco" (sin autocorrelación) no es lo mismo que "ruido i.i.d.", y la diferencia importa en series financieras, donde los rendimientos casi no están correlacionados pero su volatilidad sí es predecible.

### 3.3 Vectores aleatorios y la matriz de covarianzas

Para $\mathbf{Y} = (Y_1, \dots, Y_T)^\top$ definimos el vector de medias $\boldsymbol{\mu} = \mathbb{E}[\mathbf{Y}]$ y la matriz de covarianzas

$$
\boldsymbol{\Sigma} = \operatorname{Cov}(\mathbf{Y}) = \mathbb{E}\big[(\mathbf{Y} - \boldsymbol{\mu})(\mathbf{Y} - \boldsymbol{\mu})^\top\big], \qquad \Sigma_{st} = \operatorname{Cov}(Y_s, Y_t).
$$

Para una matriz fija $A$ y vector fijo $\mathbf{b}$: $\mathbb{E}[A\mathbf{Y} + \mathbf{b}] = A\boldsymbol{\mu} + \mathbf{b}$ y $\operatorname{Cov}(A\mathbf{Y} + \mathbf{b}) = A \boldsymbol{\Sigma} A^\top$. En particular, para todo vector $\mathbf{a}$,

$$
0 \le \operatorname{Var}(\mathbf{a}^\top \mathbf{Y}) = \mathbf{a}^\top \boldsymbol{\Sigma}\, \mathbf{a},
$$

es decir, **$\boldsymbol{\Sigma}$ es simétrica y semidefinida positiva**. Esta propiedad, aparentemente técnica, restringe qué funciones pueden ser una autocovarianza (semana 2) y es la que hace funcionar la reconciliación MinT de pronósticos jerárquicos (semana 14).

**Normal multivariada.** $\mathbf{Y} \sim \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$ queda determinada por sus dos primeros momentos. Si partimos $\mathbf{Y} = (\mathbf{Y}_1, \mathbf{Y}_2)$ con bloques $\boldsymbol{\mu}_i$ y $\boldsymbol{\Sigma}_{ij}$, la condicional también es normal:

$$
\mathbf{Y}_2 \mid \mathbf{Y}_1 = \mathbf{y}_1 \;\sim\; \mathcal{N}\!\Big(\boldsymbol{\mu}_2 + \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}(\mathbf{y}_1 - \boldsymbol{\mu}_1),\;\; \boldsymbol{\Sigma}_{22} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}\Big).
$$

Léela como un pronóstico: si $\mathbf{Y}_1$ es el pasado observado y $\mathbf{Y}_2$ el futuro, la media condicional es **lineal en el pasado** y la varianza condicional **no depende de lo observado** y nunca es mayor que la varianza marginal $\boldsymbol{\Sigma}_{22}$. Observar el pasado reduce la incertidumbre en la medida en que el pasado y el futuro estén correlacionados. Los intervalos de pronóstico de ARIMA y ETS salen de esta fórmula.

### 3.4 Esperanza condicional

Para $(X, Y)$ con densidad conjunta, la esperanza de $Y$ dado $X = x$ es la media de la distribución condicional:

$$
m(x) = \mathbb{E}[Y \mid X = x] = \int y\, f_{Y \mid X}(y \mid x)\, dy.
$$

La **esperanza condicional** $\mathbb{E}[Y \mid X] := m(X)$ es una **variable aleatoria**: una función de $X$. Sus propiedades clave (con $g$ cualquier función tal que las esperanzas existan):

1. **Ley de la esperanza total (torre):** $\mathbb{E}\big[\mathbb{E}[Y \mid X]\big] = \mathbb{E}[Y]$.
2. **Lo conocido sale:** $\mathbb{E}[g(X)\, Y \mid X] = g(X)\, \mathbb{E}[Y \mid X]$.
3. **Independencia:** si $X \perp Y$, entonces $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$.
4. **Ortogonalidad del error:** $\mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])\, g(X)\big] = 0$. Se sigue de 1 y 2.
5. **Ley de la varianza total:** $\operatorname{Var}(Y) = \mathbb{E}\big[\operatorname{Var}(Y \mid X)\big] + \operatorname{Var}\big(\mathbb{E}[Y \mid X]\big)$.

**Teorema (la esperanza condicional es el mejor predictor cuadrático).** Si $\mathbb{E}[Y^2] < \infty$, entonces para toda función $g$ con $\mathbb{E}[g(X)^2] < \infty$,

$$
\mathbb{E}\big[(Y - g(X))^2\big] \;\ge\; \mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])^2\big],
$$

con igualdad si y solo si $g(X) = \mathbb{E}[Y \mid X]$ casi seguramente.

*Demostración.* Sea $m(X) = \mathbb{E}[Y \mid X]$. Sumando y restando $m(X)$,

$$
\mathbb{E}\big[(Y - g(X))^2\big] = \mathbb{E}\big[(Y - m(X))^2\big] + 2\,\mathbb{E}\big[(Y - m(X))(m(X) - g(X))\big] + \mathbb{E}\big[(m(X) - g(X))^2\big].
$$

El término cruzado es cero por la propiedad 4, porque $m(X) - g(X)$ es función de $X$. El último término es no negativo y vale cero solo si $g(X) = m(X)$ c.s. $\blacksquare$

**Consecuencia para el curso.** Sea $\mathcal{I}_T = (Y_1, \dots, Y_T)$ la información disponible al tiempo $T$. El **pronóstico puntual óptimo bajo pérdida cuadrática** a horizonte $h$ es

$$
\hat{y}_{T+h \mid T} = \mathbb{E}[Y_{T+h} \mid Y_1, \dots, Y_T].
$$

Todos los modelos del curso, desde el naive hasta un Transformer, son maneras distintas de aproximar esta función del pasado (o, en los probabilísticos, la distribución condicional completa). La figura usa la temperatura de Melbourne: cada punto es un par (temperatura de ayer, temperatura de hoy) y la curva azul estima $\mathbb{E}[Y_t \mid Y_{t-1} = x]$ promediando $y_t$ entre los días cuyo $y_{t-1}$ redondea a $x$.

![Esperanza condicional estimada con datos de temperatura](condicional.png)

Dos lecturas de la figura. Primero, la media condicional se aleja mucho de la media marginal (línea roja): saber lo que pasó ayer mejora el pronóstico de hoy, y eso es precisamente la dependencia temporal. Segundo, la banda de cuantiles condicionales no es angosta: incluso conociendo el pasado queda incertidumbre irreducible, que un buen pronóstico debe comunicar.

### 3.5 Cuantiles

La **función de distribución** de $Y$ es $F(y) = \mathbb{P}(Y \le y)$: no decreciente, continua por la derecha, con límites 0 y 1. Para $\tau \in (0, 1)$, el **cuantil** $\tau$ es

$$
q_\tau = F^{-1}(\tau) := \inf\{\, y \in \mathbb{R} : F(y) \ge \tau \,\}.
$$

Con el ínfimo, $q_\tau$ está bien definido aunque $F$ tenga saltos (variables discretas, como la demanda en unidades) o tramos planos. Si $F$ es continua y estrictamente creciente, $q_\tau$ es simplemente la solución de $F(q) = \tau$. La mediana es $q_{0.5}$, y un intervalo de predicción al 80 % se construye con $[q_{0.1}, q_{0.9}]$, como la banda de la figura anterior.

Así como la media es el minimizador de la pérdida cuadrática, cada cuantil minimiza una pérdida. Para $\tau \in (0, 1)$ define la **pérdida pinball** (o de cuantil)

$$
\rho_\tau(u) = \begin{cases} \tau\, u & u \ge 0, \\ (\tau - 1)\, u & u < 0, \end{cases}
$$

que castiga quedarse corto ($u = y - q > 0$) con peso $\tau$ y pasarse con peso $1 - \tau$. Entonces

$$
q_\tau \in \arg\min_{q \in \mathbb{R}} \; \mathbb{E}\big[\rho_\tau(Y - q)\big].
$$

*Idea de la demostración.* Si $Y$ tiene densidad, derivando bajo la integral, $\frac{d}{dq}\mathbb{E}[\rho_\tau(Y - q)] = -\tau\,(1 - F(q)) + (1 - \tau)\, F(q) = F(q) - \tau$, que se anula en $F(q) = \tau$; la función es convexa en $q$, así que ese punto es un mínimo. $\blacksquare$

Con $\tau = 1/2$, $\rho_{1/2}(u) = |u|/2$: **la mediana minimiza el error absoluto esperado**. La moraleja, que repetiremos en las semanas 3, 8, 10 y 15, es que **el pronóstico "correcto" depende de la pérdida**: con pérdida cuadrática conviene la media condicional; con absoluta, la mediana; con costos asimétricos de faltante y sobrante, un cuantil. En la semana 10 veremos que el inventario óptimo del problema del *newsvendor* es exactamente un cuantil de la demanda.

### 3.6 Promedios de variables dependientes

Si $Y_1, \dots, Y_T$ tienen media común $\mu$, la media muestral $\bar{Y} = \frac{1}{T}\sum_{t=1}^T Y_t$ es insesgada, y por bilinealidad

$$
\operatorname{Var}(\bar{Y}) = \frac{1}{T^2} \sum_{s=1}^{T} \sum_{t=1}^{T} \operatorname{Cov}(Y_s, Y_t).
$$

Si las $Y_t$ son i.i.d. con varianza $\sigma^2$, solo sobreviven los $T$ términos diagonales y recuperamos $\operatorname{Var}(\bar{Y}) = \sigma^2 / T$: la ley de los grandes números y el $\sqrt{T}$ de los intervalos de confianza. Con dependencia, los $T^2 - T$ términos fuera de la diagonal no desaparecen. Si las covarianzas son positivas (lo usual en series económicas), la media muestral es **menos precisa** de lo que sugiere $\sigma^2/T$; si no decaen al alejarse $s$ de $t$, $\operatorname{Var}(\bar{Y})$ puede no tender a cero y promediar en el tiempo deja de aprender sobre $\mu$. Cuándo sí funciona es una de las preguntas de la semana 2.

## 4. Momentos de un proceso

Aplicando las definiciones anteriores a cada $Y_t$ y a cada par $(Y_s, Y_t)$ obtenemos las funciones que describen un proceso hasta segundo orden:

$$
\mu_t = \mathbb{E}[Y_t], \qquad \gamma(s, t) = \operatorname{Cov}(Y_s, Y_t), \qquad \rho(s, t) = \frac{\gamma(s, t)}{\sqrt{\gamma(s, s)\, \gamma(t, t)}}.
$$

$\mu_t$ es la **función de medias** y $\gamma$ la **función de autocovarianza**. El prefijo "auto" indica que medimos la covarianza de la serie consigo misma en dos instantes. En general dependen de $s$ y $t$ por separado y, con una sola realización, no hay forma de estimarlas. La semana 2 impone la condición que lo hace posible: que $\mu_t$ no dependa de $t$ y que $\gamma(s, t)$ dependa solo de la distancia $|s - t|$ (estacionariedad débil). Por 3.3, para todo $t_1, \dots, t_k$ la matriz $\big[\gamma(t_i, t_j)\big]_{i,j}$ es semidefinida positiva.

## 5. Formato panel: `unique_id`, `ds`, `y`

En la práctica casi nunca se pronostica una sola serie: una cadena de tiendas pronostica cada producto en cada sucursal; un operador eléctrico, cada nodo de la red. A esa colección de series la llamamos **panel**. Todo el ecosistema que usaremos (`statsforecast`, `mlforecast`, `neuralforecast`, `hierarchicalforecast`, `utilsforecast`) recibe el panel en **formato largo** con tres columnas:

| Columna | Contenido | Tipo |
|---|---|---|
| `unique_id` | Identificador de la serie | texto o entero |
| `ds` | Marca de tiempo | fecha / fecha-hora (o entero) |
| `y` | Valor observado | numérico |

Una fila es una observación $(i, t, y_{i,t})$. Las variables exógenas (precio, feriados, temperatura) se agregan como columnas adicionales. Ejemplo con datos reales de emisiones de CO₂ per cápita de [Our World in Data](https://github.com/owid/co2-data):

```python
import polars as pl

OWID = "https://raw.githubusercontent.com/owid/co2-data/7c2082bcb5a4d340aa8b32a3374c68743848e2b0/owid-co2-data.csv"
PAISES = ["Mexico", "Brazil", "Argentina", "Chile", "Colombia"]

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

```text
shape: (5, 3)
┌───────────┬────────────┬───────┐
│ unique_id ┆ ds         ┆ y     │
│ ---       ┆ ---        ┆ ---   │
│ str       ┆ date       ┆ f64   │
╞═══════════╪════════════╪═══════╡
│ Argentina ┆ 1950-01-01 ┆ 1.758 │
│ Argentina ┆ 1951-01-01 ┆ 1.925 │
│ Argentina ┆ 1952-01-01 ┆ 1.944 │
│ Argentina ┆ 1953-01-01 ┆ 1.848 │
│ Argentina ┆ 1954-01-01 ┆ 1.899 │
└───────────┴────────────┴───────┘
```

Cinco series de 76 años (1950–2025), 380 filas en total:

![Panel de CO₂ per cápita](panel.png)

Detalles que causan errores silenciosos:

- **Tipos:** `ds` debe ser fecha, no texto. Aquí `schema_overrides` evita que `polars` lea `y` como texto porque las primeras filas del archivo están vacías.
- **Frecuencia y huecos:** las librerías infieren la frecuencia (`"1d"`, `"1mo"`, `"1y"`…) y suponen que no faltan fechas intermedias. Una fecha ausente no es lo mismo que un cero: en ventas, cero significa "no se vendió" y una fila faltante puede significar "no hay registro".
- **Orden:** ordena por `unique_id` y `ds`. Operaciones como `shift` (rezagos) asumen ese orden dentro de cada serie.
- **Largo vs. ancho:** una tabla con una columna por país es formato ancho; `panel.pivot(on="unique_id", index="ds", values="y")` pasa de largo a ancho y `unpivot` regresa.

¿Por qué largo? Porque escala a miles de series con distinta longitud, permite entrenar **un solo modelo global** sobre todas (semana 9) y es la forma natural de expresar jerarquías, como producto → categoría → total (semana 14).

## 6. El arco del curso

| Bloque | Semanas | Pregunta |
|---|---|---|
| Fundamentos | 1–4 | ¿Qué estructura tiene una serie y cómo se evalúa honestamente un pronóstico? |
| Clásicos | 5–7 | ETS y ARIMA: modelos explícitos de $\mathbb{E}[Y_{T+h} \mid \mathcal{I}_T]$ y su incertidumbre. |
| Probabilístico | 8 | Pronosticar cuantiles y distribuciones, no solo un número. |
| ML | 9 | Rezagos y calendario como variables; un modelo global para todo el panel. |
| Negocio | 10, 15 | Del pronóstico a la decisión: costos asimétricos, inventario. |
| Deep learning y fundacionales | 11–13 | Redes para series; modelos preentrenados que pronostican sin ajuste. |
| Jerárquicos | 14 | Pronósticos coherentes entre niveles de agregación. |

El hilo común es la sección 3: cada familia de modelos aproxima la distribución condicional del futuro dado el pasado, y la elección entre media, mediana o cuantil depende del costo de equivocarse.

El laboratorio de esta semana es de preparación: entorno de trabajo con `uv` (Python 3.13) y agentes.

## Para pensar

- Si mezclas al azar el orden de las filas de la serie de temperatura, ¿qué cambia en la figura de la sección 3.4? ¿Qué se conserva?
- ¿Por qué la amplitud estacional de los pasajeros aéreos crece con el nivel y qué transformación la estabilizaría?
- Piensa en una serie de tu trabajo. ¿Qué es $\omega$? ¿Tiene sentido imaginar "otra realización"?
- ¿En qué situación de negocio te importaría más no quedarte corto que pasarte? ¿Qué cuantil pronosticarías?

## Referencias

- Hyndman, R. J. y Athanasopoulos, G. *Forecasting: Principles and Practice*, 3.ª ed. [otexts.com/fpp3](https://otexts.com/fpp3/), caps. 1–2.
- Shumway, R. H. y Stoffer, D. S. *Time Series Analysis and Its Applications*, 4.ª ed., Springer, cap. 1.
- Brockwell, P. J. y Davis, R. A. *Introduction to Time Series and Forecasting*, 3.ª ed., Springer, cap. 1.
- Wasserman, L. *All of Statistics*, Springer, caps. 2–3 (repaso de probabilidad).

## Datos y figuras

Las figuras se generan con [`figuras.py`](figuras.py) desde la raíz del repo:

```bash
uv run --with polars --with matplotlib site/content/semanas/01-introduccion/figuras.py
```

Fuentes: pasajeros aéreos, temperatura mínima de Melbourne y manchas solares del repositorio público [jbrownlee/Datasets](https://github.com/jbrownlee/Datasets); CO₂ per cápita de [Our World in Data](https://github.com/owid/co2-data). Ambas se descargan de un commit fijo.
