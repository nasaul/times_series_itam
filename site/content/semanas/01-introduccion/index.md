---
title: "1. Introducción"
weight: 1
outputs: [html, slides]
---

[Abrir la presentación →](slides.html)

**Al terminar:** defines con precisión qué es una serie de tiempo, reconoces sus componentes, manejas las herramientas de probabilidad que usa el resto del curso (momentos, distribuciones conjuntas, esperanza condicional, proyección lineal y cuantiles), explicas por qué la estacionariedad y la ergodicidad reemplazan al supuesto i.i.d. y sabes guardar muchas series en formato panel con `polars`.

Estas notas acompañan a la presentación y desarrollan cada resultado paso a paso: las diapositivas muestran el enunciado y la figura; aquí está la derivación completa.

## Tema 1.1 ¿Qué es una serie de tiempo?

Una serie de tiempo es una colección de observaciones de una misma magnitud registradas en instantes ordenados: ventas diarias de un producto, la temperatura mínima de cada día, el número mensual de pasajeros de una aerolínea. Lo que la distingue de los datos que usaste en aprendizaje de máquina no es que tenga una columna de fecha, sino que **el orden importa**: lo que pasó ayer dice algo sobre lo que pasará hoy.

![Cuatro series reales](ejemplos.png)

### 1.1.1 Componentes

Al mirar una serie buscamos, primero, cuatro rasgos. No son excluyentes: los pasajeros aéreos tienen a la vez tendencia y estacionalidad.

**Tendencia.** Movimiento de largo plazo del nivel de la serie: no se repite, se acumula. No tiene que ser lineal. Para ver si una tendencia se acelera o se frena conviene mirar su **tasa de crecimiento**,

$$
r_t = 100 \cdot \frac{P_t - P_{t-1}}{P_{t-1}} \quad (\%),
$$

que mide el cambio relativo de un periodo al siguiente. Una recta $P_t = a + b\,t$ con $b > 0$ tiene $r_t = 100\, b / (a + b(t-1))$, que decrece lentamente; un crecimiento exponencial $P_t = P_0 (1+g)^t$ tiene $r_t = 100\, g$ constante. La población de México siempre crece, pero su tasa anual pasó de más de 3 % en los años sesenta a menos de 1 %: la desaceleración, casi invisible en el nivel, es evidente en la tasa.

![Tendencia: población de México y su crecimiento anual](tendencia.png)

**Estacionalidad.** Patrón que se repite con un periodo fijo $m$ ligado al calendario: $m = 24$ horas, $m = 7$ días, $m = 12$ meses. Al encimar los años de la temperatura mínima de Melbourne (panel derecho, promedio de cada mes), cada año dibuja casi la misma curva.

![Estacionalidad: temperatura mínima en Melbourne](estacionalidad.png)

**Ciclos irregulares.** Subidas y bajadas recurrentes **sin periodo fijo**. En las manchas solares suavizamos con una media móvil de 13 meses, $\tilde y_t = \frac{1}{13}\sum_{j=-6}^{6} y_{t+j}$, y marcamos sus máximos locales: los picos aparecen cada 8 a 17 años, con alturas muy distintas. Como el periodo no es fijo, no se puede describir como una estacionalidad de calendario.

![Ciclos irregulares: manchas solares](ciclos.png)

**Cambios de régimen (quiebres estructurales).** El comportamiento de la serie cambia de golpe a partir de una fecha. Las emisiones per cápita de México crecieron sin pausa hasta 1982, año de la crisis de la deuda, y después se estancaron. Lo que se aprenda de los datos antes del quiebre puede no servir después.

![Cambio de régimen: CO₂ per cápita en México](regimen.png)

### 1.1.2 Componentes que interactúan

Los componentes no siempre se suman sin más. En los pasajeros aéreos, la amplitud del patrón anual $A_a = \max_{\text{mes}} y - \min_{\text{mes}} y$ del año $a$ crece casi en proporción al nivel del año $\bar y_a$: en 1949 el año varía 44 mil pasajeros alrededor de un nivel de 127 mil; en 1960, 232 mil alrededor de 476 mil. Si la estacionalidad fuera un patrón fijo que se suma a la tendencia, $A_a$ sería aproximadamente constante; en cambio, la amplitud se multiplica por más de 5 mientras el cociente $A_a / \bar y_a$ apenas pasa de 0.35 a 0.49.

![Pasajeros: amplitud estacional contra nivel](interaccion.png)

## Tema 1.2 Por qué no es aprendizaje de máquina tradicional

En ML tradicional suponemos que las filas $(x_i, y_i)$ son **independientes e idénticamente distribuidas** (i.i.d.). Ese supuesto es el que justifica partir los datos al azar en entrenamiento, calibración y prueba: si las filas son intercambiables, cualquier subconjunto al azar es una muestra representativa de los datos futuros. En una serie de tiempo falla por partida doble: las observaciones no son independientes (hay dependencia temporal) y frecuentemente tampoco idénticamente distribuidas (la media o la varianza cambian con el tiempo, como en los componentes de arriba).

¿Qué pasa si aun así evaluamos como en ML? Hagamos el experimento con los 144 meses de pasajeros aéreos y un modelo deliberadamente simple, que no supone nada sobre la serie. Si $\mathcal{C}$ es el conjunto de meses conocidos y $N_k(t) \subset \mathcal{C}$ los $k$ meses de $\mathcal{C}$ más cercanos a $t$ en el tiempo, el pronóstico es

$$
\hat y_t = \frac{1}{k} \sum_{s \in N_k(t)} y_s,
$$

y medimos el **error absoluto medio** sobre un conjunto de meses $\mathcal{P}$:

$$
\mathrm{EAM} = \frac{1}{|\mathcal{P}|} \sum_{t \in \mathcal{P}} |y_t - \hat y_t|.
$$

El protocolo es el de ML: entrenamiento (86 meses, 60 %), calibración (29) y prueba (29). Con $\mathcal{C}$ = entrenamiento elegimos $k \in \{1, \dots, 6\}$ con el menor EAM en calibración; después, con $\mathcal{C}$ = entrenamiento ∪ calibración, reportamos el EAM en prueba.

**Split aleatorio.** Los meses se asignan a los tres conjuntos al azar. Cada mes de prueba queda rodeado de meses conocidos, casi siempre a uno o dos meses de distancia y a ambos lados, incluso posteriores. El modelo solo interpola entre vecinos y el EAM en prueba es de **26.9** miles de pasajeros.

![Split aleatorio](split_aleatorio.png)

**Split temporal.** Mismo modelo, mismos datos, mismo protocolo, pero los conjuntos son bloques consecutivos: entrenamiento son los primeros 86 meses, calibración los 29 siguientes y prueba los últimos 29, como al pronosticar de verdad. Ahora el vecino más cercano de un mes de prueba puede estar a 29 meses de distancia, y todos están en el pasado: el pronóstico es plano en el nivel de los últimos meses conocidos, mientras la serie sigue creciendo y oscilando. El EAM sube a **68.2**.

![Split temporal](split_temporal.png)

![Comparación de errores](split_comparacion.png)

El error que reportaríamos con el split aleatorio es 2.5 veces menor que el que encontraríamos al usar el modelo: **el split aleatorio subestima el error** porque filtra información del futuro al entrenamiento. La razón de fondo es la dependencia: si $y_t$ y $y_{t+1}$ son muy parecidos, conocer $y_{t+1}$ casi revela $y_t$. Para precisar qué significa "dependencia" necesitamos un lenguaje para "una serie como resultado del azar". Y conviene notar que "i.i.d." junta dos supuestos distintos, idénticamente distribuidas e independientes; el tema 1.6 explica qué reemplaza a cada uno en series de tiempo.

## Tema 1.3 Proceso estocástico

Trabajamos sobre un espacio de probabilidad $(\Omega, \mathcal{F}, \mathbb{P})$: $\Omega$ es el conjunto de resultados posibles, $\mathcal{F}$ los eventos a los que asignamos probabilidad y $\mathbb{P}$ la medida de probabilidad. Una **variable aleatoria** es una función (medible) $Y : \Omega \to \mathbb{R}$; su **función de distribución** es $F_Y(y) = \mathbb{P}(\{\omega : Y(\omega) \le y\})$.

{{< callout type="info" >}}
**Proceso estocástico.** Dado un conjunto de índices $\mathcal{T}$, un proceso estocástico es una familia de variables aleatorias $\{Y_t : t \in \mathcal{T}\}$ definidas sobre el mismo espacio de probabilidad. En este curso $\mathcal{T} = \mathbb{Z}$ o $\mathcal{T} = \{1, 2, \dots\}$: tiempo discreto y equiespaciado.
{{< /callout >}}

### 1.3.1 Variable aleatoria y realización

Un proceso es una función de dos argumentos, $(t, \omega) \mapsto Y_t(\omega)$, y se puede leer de dos maneras. Las figuras usan un proceso simulado: $Y_t = \varepsilon_1 + \varepsilon_2 + \dots + \varepsilon_t$ con $\varepsilon_j$ i.i.d. $\mathcal{N}(0, 1)$, es decir, cada paso suma un choque aleatorio al valor anterior. Sus momentos se calculan en el tema 1.5.

**Fijando $t$:** $Y_t$ es una variable aleatoria; describe la incertidumbre sobre el valor en el instante $t$. Antes de observar, $Y_{60}$ no es un número sino una distribución de valores posibles. En el proceso simulado, $Y_{60}$ es una suma de 60 normales independientes, así que $Y_{60} \sim \mathcal{N}(0, 60)$: el histograma de la derecha.

![Fijo t: la distribución de Y_60](variable_aleatoria.png)

**Fijando $\omega$:** $t \mapsto Y_t(\omega)$ es una sucesión de números, llamada **realización** o **trayectoria** del proceso. Cada línea gris es una realización distinta (un $\omega$ distinto).

![Fijo ω: una realización](realizacion.png)

{{< callout type="info" >}}
**Serie de tiempo.** Es un tramo finito de una realización: los números $y_1, y_2, \dots, y_T$ con $y_t = Y_t(\omega)$ para un único $\omega$. Usamos mayúsculas ($Y_t$) para la variable aleatoria y minúsculas ($y_t$) para el valor observado.
{{< /callout >}}

Esta distinción es el problema central de la disciplina: **observamos una sola realización** (la línea roja) y queremos aprender sobre el proceso que la generó (todas las grises, que nunca vemos). Con datos i.i.d. tenemos $n$ réplicas de la misma distribución; con una serie, cada $Y_t$ se observa exactamente una vez. Solo hay esperanza si el proceso tiene alguna regularidad en el tiempo que permita sustituir promedios sobre $\omega$ (verticales en la figura) por promedios sobre $t$ (horizontales); ese es el tema 1.6.

### 1.3.2 Distribución de un proceso

Lo que el proceso "es" desde el punto de vista probabilístico queda determinado por sus **distribuciones finito-dimensionales**: para cualesquiera $t_1 < \dots < t_k$, la distribución conjunta de $(Y_{t_1}, \dots, Y_{t_k})$,

$$
F_{t_1, \dots, t_k}(y_1, \dots, y_k) = \mathbb{P}(Y_{t_1} \le y_1, \dots, Y_{t_k} \le y_k).
$$

Estas distribuciones no son arbitrarias: deben ser **consistentes** entre sí. Si dejamos que una coordenada crezca sin límite, el evento $\{Y_{t_k} \le y_k\}$ tiende a todo $\Omega$ y recuperamos la distribución de las demás:

$$
\lim_{y_k \to \infty} F_{t_1, \dots, t_k}(y_1, \dots, y_k) = F_{t_1, \dots, t_{k-1}}(y_1, \dots, y_{k-1}).
$$

![Cortes en t1 y t2 y su dispersión conjunta](finito_dimensional.png)

En la figura, cada realización corta las líneas verticales en $t_1$ y $t_2$ y aporta un punto $(Y_{t_1}, Y_{t_2})$ a la nube de la derecha; esa nube es una muestra de $F_{t_1, t_2}$. Conocer la distribución de cada corte por separado no basta: dos procesos con los mismos cortes pueden tener nubes conjuntas completamente distintas. Por ejemplo, si en lugar de sumar choques tomáramos $Y_t \sim \mathcal{N}(0, t)$ independientes entre sí, cada corte tendría exactamente la misma distribución que en nuestro proceso, pero la nube sería redonda en lugar de inclinada. Por eso el repaso de probabilidad que sigue pone el énfasis en distribuciones **conjuntas** y en la **covarianza**.

## Tema 1.4 Repaso de probabilidad y estadística

Escribimos todo para variables con densidad. En el caso discreto se sustituyen densidades por probabilidades y las integrales por sumas; los argumentos no cambian.

### 1.4.1 Distribuciones conjunta, marginal y condicional

Para un vector aleatorio $(X, Y)$ con densidad conjunta $f_{X,Y}$, la probabilidad de cualquier región $B \subset \mathbb{R}^2$ es $\mathbb{P}((X, Y) \in B) = \iint_B f_{X,Y}(x, y)\, dx\, dy$.

**Marginal.** Tomando $B = \mathbb{R} \times (-\infty, y]$,

$$
F_Y(y) = \mathbb{P}(Y \le y) = \int_{-\infty}^{y} \Big( \int_{-\infty}^{\infty} f_{X,Y}(x, v)\, dx \Big) dv,
$$

y derivando respecto de $y$ obtenemos la densidad marginal: $f_Y(y) = \int f_{X,Y}(x, y)\, dx$. "Marginalizar" es integrar la variable que no nos interesa.

**Condicional.** Si $f_X(x) > 0$, la densidad condicional de $Y$ dado $X = x$ es

$$
f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)}.
$$

Para cada $x$ fijo es una densidad en $y$: es no negativa y $\int f_{Y \mid X}(y \mid x)\, dy = \frac{1}{f_X(x)} \int f_{X,Y}(x, y)\, dy = \frac{f_X(x)}{f_X(x)} = 1$. Geométricamente es la rebanada de la densidad conjunta en $X = x$, reescalada para que integre 1. Despejando, $f_{X,Y}(x, y) = f_X(x)\, f_{Y \mid X}(y \mid x)$, y si también despejamos al revés obtenemos la **regla de Bayes**:

$$
f_{X \mid Y}(x \mid y) = \frac{f_{Y \mid X}(y \mid x)\, f_X(x)}{f_Y(y)}.
$$

**Independencia.** $X \perp Y$ si $f_{X,Y}(x, y) = f_X(x)\, f_Y(y)$ para todo $(x, y)$. Dividiendo entre $f_X(x)$, esto equivale a $f_{Y \mid X}(y \mid x) = f_Y(y)$: conocer $X$ no cambia la distribución de $Y$.

![Conjunta, marginales y condicional con temperaturas](conjunta.png)

En la figura, $X$ es la temperatura mínima de ayer y $Y$ la de hoy en Melbourne. La nube es la conjunta; los histogramas de los bordes, las marginales. Los puntos rojos son los días en que ayer hubo unos 15 °C: su histograma aproxima la condicional $f_{Y \mid X}(\cdot \mid 15)$, que es mucho más angosta y está corrida respecto de la marginal. Si hoy fuera independiente de ayer, ambas coincidirían.

**Regla de la cadena.** Aplicando $f_{X,Y} = f_X\, f_{Y \mid X}$ con $X = (Y_1, \dots, Y_{T-1})$ y $Y = Y_T$,

$$
f(y_1, \dots, y_T) = f(y_1, \dots, y_{T-1})\; f(y_T \mid y_1, \dots, y_{T-1}),
$$

y repitiendo el mismo paso con $f(y_1, \dots, y_{T-1})$, luego con $f(y_1, \dots, y_{T-2})$, y así hasta llegar a $f(y_1)$ (inducción sobre $T$):

$$
f(y_1, \dots, y_T) = f(y_1)\, \prod_{t=2}^{T} f(y_t \mid y_1, \dots, y_{t-1}).
$$

Cada factor es la distribución del siguiente valor dado todo lo anterior: describir una serie completa equivale a describir, paso a paso, cómo se predice el siguiente valor. Si las $Y_t$ fueran independientes, cada factor sería la marginal $f(y_t)$ y recuperaríamos el producto de marginales de los datos i.i.d.

### 1.4.2 Esperanza, varianza y covarianza

$$
\mathbb{E}[Y] = \int y\, f_Y(y)\, dy, \qquad \mathbb{E}[g(X, Y)] = \iint g(x, y)\, f_{X,Y}(x, y)\, dx\, dy.
$$

**Linealidad.** Para constantes $a, b, c$,

$$
\begin{aligned}
\mathbb{E}[aX + bY + c] &= \iint (ax + by + c)\, f_{X,Y}\, dx\, dy \\
&= a \int x \Big(\int f_{X,Y}\, dy\Big) dx + b \int y \Big(\int f_{X,Y}\, dx\Big) dy \\
&\quad + c \iint f_{X,Y} \\
&= a\,\mathbb{E}[X] + b\,\mathbb{E}[Y] + c,
\end{aligned}
$$

usando que integrar la conjunta en una variable da la marginal de la otra y que la conjunta integra 1. No se usó independencia: la linealidad vale siempre.

**Producto de independientes.** Si $X \perp Y$, la conjunta se factoriza y la integral doble se separa:

$$
\begin{aligned}
\mathbb{E}[XY] &= \iint x\,y\, f_X(x) f_Y(y)\, dx\, dy \\
&= \Big(\int x f_X(x)\, dx\Big)\Big(\int y f_Y(y)\, dy\Big) = \mathbb{E}[X]\,\mathbb{E}[Y].
\end{aligned}
$$

**Varianza.** $\operatorname{Var}(Y) = \mathbb{E}\big[(Y - \mu)^2\big]$ con $\mu = \mathbb{E}[Y]$. Expandiendo el cuadrado y usando linealidad,

$$
\operatorname{Var}(Y) = \mathbb{E}[Y^2 - 2\mu Y + \mu^2] = \mathbb{E}[Y^2] - 2\mu\,\mathbb{E}[Y] + \mu^2 = \mathbb{E}[Y^2] - \mu^2.
$$

Además $\operatorname{Var}(aY + b) = \mathbb{E}\big[(aY + b - a\mu - b)^2\big] = a^2 \operatorname{Var}(Y)$: sumar una constante no cambia la dispersión y multiplicar escala la varianza al cuadrado.

**Covarianza y correlación.** Con $\mu_X = \mathbb{E}[X]$ y $\mu_Y = \mathbb{E}[Y]$,

$$
\begin{aligned}
\operatorname{Cov}(X, Y) &= \mathbb{E}\big[(X - \mu_X)(Y - \mu_Y)\big] \\
&= \mathbb{E}[XY] - \mu_X\,\mathbb{E}[Y] - \mu_Y\,\mathbb{E}[X] + \mu_X \mu_Y \\
&= \mathbb{E}[XY] - \mu_X \mu_Y,
\end{aligned}
$$

$$
\operatorname{Corr}(X, Y) = \frac{\operatorname{Cov}(X, Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}.
$$

La covarianza es positiva cuando $X$ y $Y$ tienden a estar del mismo lado de sus medias, y negativa cuando tienden a estar en lados opuestos. Por el resultado anterior, **si $X \perp Y$ entonces $\operatorname{Cov}(X, Y) = 0$**.

![Nubes con distintas correlaciones](correlacion.png)

**Bilinealidad.** Si $U = \sum_i a_i X_i$ y $V = \sum_j b_j Y_j$, entonces $U - \mathbb{E}U = \sum_i a_i (X_i - \mathbb{E}X_i)$ y lo mismo para $V$. Multiplicando las dos sumas y tomando esperanza término a término,

$$
\begin{aligned}
\operatorname{Cov}\Big(\sum_i a_i X_i, \sum_j b_j Y_j\Big) &= \sum_i \sum_j a_i b_j\, \mathbb{E}\big[(X_i - \mathbb{E}X_i)(Y_j - \mathbb{E}Y_j)\big] \\
&= \sum_i \sum_j a_i b_j \operatorname{Cov}(X_i, Y_j).
\end{aligned}
$$

**Varianza de una suma.** Como $\operatorname{Var}(U) = \operatorname{Cov}(U, U)$, la bilinealidad con $U = \sum_i a_i X_i$ da

$$
\begin{aligned}
\operatorname{Var}\Big(\sum_i a_i X_i\Big) &= \sum_i \sum_j a_i a_j \operatorname{Cov}(X_i, X_j) \\
&= \sum_i a_i^2 \operatorname{Var}(X_i) + 2 \sum_{i < j} a_i a_j \operatorname{Cov}(X_i, X_j).
\end{aligned}
$$

En particular $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$, y la varianza de una suma es la suma de las varianzas **solo** si las covarianzas son cero. Esta fórmula reaparece en 1.6.5 para promediar valores de una serie.

**Desigualdad de Cauchy–Schwarz.** $|\operatorname{Cov}(X, Y)| \le \sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}$, con igualdad si y solo si $Y = a + bX$ con probabilidad 1.

*Demostración.* Si $\operatorname{Var}(X) = 0$, $X$ es constante, la covarianza es cero y no hay nada que probar. Si no, para todo $\lambda \in \mathbb{R}$ la varianza de $Y - \lambda X$ es no negativa:

$$
h(\lambda) = \operatorname{Var}(Y - \lambda X) = \operatorname{Var}(Y) - 2\lambda \operatorname{Cov}(X, Y) + \lambda^2 \operatorname{Var}(X) \ge 0.
$$

$h$ es una parábola en $\lambda$ que nunca es negativa, así que su discriminante no es positivo: $4\operatorname{Cov}(X, Y)^2 - 4\operatorname{Var}(X)\operatorname{Var}(Y) \le 0$, que es la desigualdad. Hay igualdad exactamente cuando la parábola toca el cero, es decir, cuando existe $\lambda^*$ con $\operatorname{Var}(Y - \lambda^* X) = 0$: entonces $Y - \lambda^* X$ es una constante $a$ y $Y = a + \lambda^* X$. $\blacksquare$

Dividiendo entre $\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}$ se obtiene $-1 \le \operatorname{Corr}(X, Y) \le 1$, con $\pm 1$ solo para relaciones lineales exactas. En la figura, la nube con correlación $+0.9$ está cerca de una recta creciente y la de $-0.6$, de una decreciente pero más dispersa.

**Covarianza cero no implica independencia.** Sea $X \sim \mathcal{N}(0, 1)$ y $Y = X^2$ (último panel). Como la densidad normal es simétrica alrededor de 0, $\mathbb{E}[X] = 0$ y $\mathbb{E}[X^3] = \int x^3 \varphi(x)\, dx = 0$ (integrando impar). Entonces

$$
\operatorname{Cov}(X, Y) = \mathbb{E}[X \cdot X^2] - \mathbb{E}[X]\,\mathbb{E}[X^2] = \mathbb{E}[X^3] - 0 \cdot 1 = 0,
$$

aunque $Y$ es una función exacta de $X$: no son independientes, porque saber $X$ determina $Y$. La covarianza solo mide dependencia **lineal**: que una serie no esté correlacionada con su pasado no significa que el pasado no sirva para predecirla.

### 1.4.3 Vectores aleatorios y la matriz de covarianzas

Para $\mathbf{Y} = (Y_1, \dots, Y_T)^\top$ definimos el vector de medias $\boldsymbol{\mu} = \mathbb{E}[\mathbf{Y}]$ (entrada por entrada) y la matriz de covarianzas

$$
\boldsymbol{\Sigma} = \operatorname{Cov}(\mathbf{Y}) = \mathbb{E}\big[(\mathbf{Y} - \boldsymbol{\mu})(\mathbf{Y} - \boldsymbol{\mu})^\top\big], \qquad \Sigma_{st} = \operatorname{Cov}(Y_s, Y_t).
$$

En la diagonal están las varianzas, $\Sigma_{tt} = \operatorname{Var}(Y_t)$, y $\boldsymbol{\Sigma}$ es **simétrica** porque $\operatorname{Cov}(Y_s, Y_t) = \operatorname{Cov}(Y_t, Y_s)$.

**Transformaciones lineales.** Sean $A$ una matriz fija $k \times T$ y $\mathbf{b} \in \mathbb{R}^k$. La entrada $i$ de $A\mathbf{Y} + \mathbf{b}$ es $\sum_t A_{it} Y_t + b_i$; por linealidad su esperanza es $\sum_t A_{it}\mu_t + b_i$, así que $\mathbb{E}[A\mathbf{Y} + \mathbf{b}] = A\boldsymbol{\mu} + \mathbf{b}$. Para la covarianza, $A\mathbf{Y} + \mathbf{b} - (A\boldsymbol{\mu} + \mathbf{b}) = A(\mathbf{Y} - \boldsymbol{\mu})$, y como $A$ es fija sale de la esperanza:

$$
\begin{aligned}
\operatorname{Cov}(A\mathbf{Y} + \mathbf{b}) &= \mathbb{E}\big[A(\mathbf{Y} - \boldsymbol{\mu})(\mathbf{Y} - \boldsymbol{\mu})^\top A^\top\big] \\
&= A\, \mathbb{E}\big[(\mathbf{Y} - \boldsymbol{\mu})(\mathbf{Y} - \boldsymbol{\mu})^\top\big] A^\top = A \boldsymbol{\Sigma} A^\top.
\end{aligned}
$$

**Semidefinida positiva.** Con $A = \mathbf{a}^\top$ (una sola fila), $\mathbf{a}^\top \mathbf{Y}$ es una variable aleatoria escalar y

$$
0 \le \operatorname{Var}(\mathbf{a}^\top \mathbf{Y}) = \mathbf{a}^\top \boldsymbol{\Sigma}\, \mathbf{a} \qquad \text{para todo } \mathbf{a} \in \mathbb{R}^T.
$$

Es decir, **$\boldsymbol{\Sigma}$ es simétrica y semidefinida positiva**. Es la versión matricial de la fórmula de la varianza de una suma: $\mathbf{a}^\top \boldsymbol{\Sigma}\, \mathbf{a} = \sum_s \sum_t a_s a_t \Sigma_{st}$. No cualquier tabla simétrica de números puede ser una matriz de covarianzas. Por ejemplo, la matriz $2 \times 2$ con unos en la diagonal y $1.2$ fuera de ella daría, con $\mathbf{a} = (1, -1)^\top$, $\operatorname{Var}(Y_1 - Y_2) = 1 + 1 - 2(1.2) = -0.4 < 0$, imposible. (Equivalentemente, implicaría una correlación de $1.2$, que Cauchy–Schwarz prohíbe.)

### 1.4.4 Normal multivariada y su condicional

$\mathbf{Y} \sim \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$, con $\boldsymbol{\Sigma}$ invertible, tiene densidad

$$
f(\mathbf{y}) = (2\pi)^{-T/2} \det(\boldsymbol{\Sigma})^{-1/2} \exp\Big(-\tfrac{1}{2} (\mathbf{y} - \boldsymbol{\mu})^\top \boldsymbol{\Sigma}^{-1} (\mathbf{y} - \boldsymbol{\mu})\Big),
$$

así que queda determinada por sus dos primeros momentos. Usaremos dos propiedades:

1. **Transformaciones lineales de normales son normales:** si $\mathbf{Y} \sim \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$, entonces $A\mathbf{Y} + \mathbf{b} \sim \mathcal{N}(A\boldsymbol{\mu} + \mathbf{b}, A\boldsymbol{\Sigma}A^\top)$; los parámetros salen de 1.4.3.
2. **Para un vector normal, covarianza cero entre bloques implica independencia.** Si $\mathbf{Y} = (\mathbf{U}, \mathbf{V})$ y el bloque $\operatorname{Cov}(\mathbf{U}, \mathbf{V})$ es cero, $\boldsymbol{\Sigma}$ es diagonal por bloques, su inversa también y su determinante es el producto de los determinantes de los bloques. La forma cuadrática se separa, $(\mathbf{u} - \boldsymbol{\mu}_U)^\top \boldsymbol{\Sigma}_{UU}^{-1} (\mathbf{u} - \boldsymbol{\mu}_U) + (\mathbf{v} - \boldsymbol{\mu}_V)^\top \boldsymbol{\Sigma}_{VV}^{-1} (\mathbf{v} - \boldsymbol{\mu}_V)$, la exponencial de una suma es el producto de exponenciales y la densidad se factoriza como $f(\mathbf{u})\, f(\mathbf{v})$. Ojo: esto es especial de la normal; el ejemplo $Y = X^2$ muestra que en general no vale.

**La condicional.** Partimos $\mathbf{Y} = (\mathbf{Y}_1, \mathbf{Y}_2)$ con medias $\boldsymbol{\mu}_1, \boldsymbol{\mu}_2$ y bloques $\boldsymbol{\Sigma}_{11}, \boldsymbol{\Sigma}_{12}, \boldsymbol{\Sigma}_{21} = \boldsymbol{\Sigma}_{12}^\top, \boldsymbol{\Sigma}_{22}$. Entonces

$$
\mathbf{Y}_2 \mid \mathbf{Y}_1 = \mathbf{y}_1 \;\sim\; \mathcal{N}\!\Big(\boldsymbol{\mu}_2 + \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}(\mathbf{y}_1 - \boldsymbol{\mu}_1),\;\; \boldsymbol{\Sigma}_{22} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}\Big).
$$

*Demostración.* Sea $B = \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}$ y definamos el residuo

$$
\boldsymbol{\varepsilon} = \mathbf{Y}_2 - \boldsymbol{\mu}_2 - B(\mathbf{Y}_1 - \boldsymbol{\mu}_1).
$$

*Paso 1: el residuo no está correlacionado con $\mathbf{Y}_1$.* Por bilinealidad,
$\operatorname{Cov}(\boldsymbol{\varepsilon}, \mathbf{Y}_1) = \operatorname{Cov}(\mathbf{Y}_2, \mathbf{Y}_1) - B \operatorname{Cov}(\mathbf{Y}_1, \mathbf{Y}_1) = \boldsymbol{\Sigma}_{21} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{11} = \mathbf{0}.$

*Paso 2: por lo tanto es independiente de $\mathbf{Y}_1$.* $(\mathbf{Y}_1, \boldsymbol{\varepsilon})$ es una transformación lineal de $\mathbf{Y}$, luego normal (propiedad 1), y sus bloques no están correlacionados, luego son independientes (propiedad 2). Además $\mathbb{E}[\boldsymbol{\varepsilon}] = \mathbf{0}$.

*Paso 3: la varianza del residuo.* Por bilinealidad,

$$
\operatorname{Cov}(\boldsymbol{\varepsilon}) = \boldsymbol{\Sigma}_{22} - B\boldsymbol{\Sigma}_{12} - \boldsymbol{\Sigma}_{21}B^\top + B\boldsymbol{\Sigma}_{11}B^\top.
$$

Sustituyendo $B$, los tres últimos términos valen $\boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}$ cada uno (en el último, $\boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{11}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}$), con signos $-, -, +$:

$$
\operatorname{Cov}(\boldsymbol{\varepsilon}) = \boldsymbol{\Sigma}_{22} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}.
$$

*Paso 4: condicionar.* Despejando, $\mathbf{Y}_2 = \boldsymbol{\mu}_2 + B(\mathbf{Y}_1 - \boldsymbol{\mu}_1) + \boldsymbol{\varepsilon}$. Al fijar $\mathbf{Y}_1 = \mathbf{y}_1$, el primer sumando se vuelve constante y $\boldsymbol{\varepsilon}$, por ser independiente de $\mathbf{Y}_1$, conserva su distribución $\mathcal{N}(\mathbf{0}, \boldsymbol{\Sigma}_{22} - \boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12})$. Una constante más una normal es normal con la media desplazada. $\blacksquare$

**El caso bivariado.** Con $Y_1, Y_2$ escalares, desviaciones estándar $\sigma_1, \sigma_2$ y correlación $\rho$, se tiene $\Sigma_{21} = \rho\sigma_1\sigma_2$, $B = \rho\,\sigma_2/\sigma_1$ y

$$
Y_2 \mid Y_1 = y_1 \sim \mathcal{N}\Big(\mu_2 + \rho\,\frac{\sigma_2}{\sigma_1}(y_1 - \mu_1),\;\; \sigma_2^2(1 - \rho^2)\Big).
$$

![Normal bivariada y su condicional](normal_condicional.png)

Léela como un pronóstico, con $Y_1$ el pasado y $Y_2$ el futuro:

- La **media condicional es lineal en el pasado**, con pendiente $\rho\,\sigma_2/\sigma_1$ (la recta roja).
- La **varianza condicional no depende de lo observado** (la curva roja tiene el mismo ancho para todo $y_1$) y es la marginal multiplicada por $1 - \rho^2 \le 1$. En la figura $\rho = 0.8$: la varianza baja a $1 - 0.64 = 0.36$ de la marginal y la desviación estándar a $0.6$. En general, $\boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}\boldsymbol{\Sigma}_{12}$ es semidefinida positiva, así que la varianza condicional nunca supera a la marginal.

Observar el pasado reduce la incertidumbre en la medida en que el pasado y el futuro estén correlacionados; si $\rho = 0$ no aprendemos nada.

### 1.4.5 Esperanza condicional

Para $(X, Y)$ con densidad conjunta, la esperanza de $Y$ dado $X = x$ es la media de la distribución condicional:

$$
m(x) = \mathbb{E}[Y \mid X = x] = \int y\, f_{Y \mid X}(y \mid x)\, dy.
$$

La **esperanza condicional** $\mathbb{E}[Y \mid X] := m(X)$ es una **variable aleatoria**: la función $m$ evaluada en $X$. Análogamente, la varianza condicional es $\operatorname{Var}(Y \mid X) = \mathbb{E}\big[(Y - m(X))^2 \mid X\big]$. Sus propiedades, con $g$ cualquier función tal que las esperanzas existan, y sus demostraciones:

**1. Ley de la esperanza total (torre):** $\mathbb{E}\big[\mathbb{E}[Y \mid X]\big] = \mathbb{E}[Y]$.

$$
\begin{aligned}
\mathbb{E}[m(X)] &= \int m(x)\, f_X(x)\, dx = \int \Big(\int y\, \frac{f_{X,Y}(x, y)}{f_X(x)}\, dy\Big) f_X(x)\, dx \\
&= \iint y\, f_{X,Y}(x, y)\, dy\, dx = \mathbb{E}[Y].
\end{aligned}
$$

Promediar los promedios condicionales, ponderando por la frecuencia de cada $x$, devuelve el promedio total.

**2. Lo conocido sale:** $\mathbb{E}[g(X)\, Y \mid X] = g(X)\, \mathbb{E}[Y \mid X]$. Al condicionar en $X = x$, $g(x)$ es una constante:

$$
\begin{aligned}
\mathbb{E}[g(X)\, Y \mid X = x] &= \int g(x)\, y\, f_{Y \mid X}(y \mid x)\, dy \\
&= g(x) \int y\, f_{Y \mid X}(y \mid x)\, dy = g(x)\, m(x).
\end{aligned}
$$

**3. Independencia:** si $X \perp Y$, entonces $f_{Y \mid X}(y \mid x) = f_Y(y)$ y $m(x) = \int y f_Y(y)\, dy = \mathbb{E}[Y]$ para todo $x$.

**4. Ortogonalidad del error:** $\mathbb{E}\big[(Y - m(X))\, g(X)\big] = 0$. Por la torre y luego por la propiedad 2,

$$
\begin{aligned}
\mathbb{E}\big[(Y - m(X))\, g(X)\big] &= \mathbb{E}\Big[\mathbb{E}\big[(Y - m(X))\, g(X) \mid X\big]\Big] \\
&= \mathbb{E}\big[g(X)\, (m(X) - m(X))\big] = 0.
\end{aligned}
$$

El error $Y - m(X)$ no está correlacionado con **ninguna** función de $X$: toda la información de $X$ que sirve para predecir $Y$ en media ya está en $m(X)$.

**5. Ley de la varianza total:** $\operatorname{Var}(Y) = \mathbb{E}\big[\operatorname{Var}(Y \mid X)\big] + \operatorname{Var}\big(\mathbb{E}[Y \mid X]\big)$. Con $\mu = \mathbb{E}[Y]$, sumamos y restamos $m(X)$:

$$
\begin{aligned}
\operatorname{Var}(Y) &= \mathbb{E}\big[(Y - m(X) + m(X) - \mu)^2\big] \\
&= \mathbb{E}\big[(Y - m(X))^2\big] + 2\,\mathbb{E}\big[(Y - m(X))(m(X) - \mu)\big] \\
&\quad + \mathbb{E}\big[(m(X) - \mu)^2\big].
\end{aligned}
$$

El término cruzado es cero por ortogonalidad con $g(X) = m(X) - \mu$. El primero es $\mathbb{E}\big[\mathbb{E}[(Y - m(X))^2 \mid X]\big] = \mathbb{E}[\operatorname{Var}(Y \mid X)]$ por la torre. El último es $\operatorname{Var}(m(X))$, porque $\mathbb{E}[m(X)] = \mu$ por la torre. $\blacksquare$

La varianza total se reparte en lo que $X$ **no** explica (la dispersión dentro de cada rebanada) más lo que $X$ **sí** explica (cuánto se mueve la media condicional). En la normal bivariada, $\operatorname{Var}(Y_2 \mid Y_1) = \sigma_2^2(1 - \rho^2)$ y $\operatorname{Var}(m(Y_1)) = \rho^2\sigma_2^2$, que suman $\sigma_2^2$.

La figura usa la temperatura de Melbourne: cada punto es un par (temperatura de ayer, temperatura de hoy) y la curva azul estima $m(x) = \mathbb{E}[Y_t \mid Y_{t-1} = x]$ promediando $y_t$ entre los días cuyo $y_{t-1}$ redondea a $x$; es la versión muestral de la definición.

![Esperanza condicional estimada con datos de temperatura](condicional.png)

### 1.4.6 El mejor predictor cuadrático

Antes del caso condicional, el caso sin información. Para una constante $c$, sumando y restando $\mu = \mathbb{E}[Y]$,

$$
\begin{aligned}
\mathbb{E}\big[(Y - c)^2\big] &= \mathbb{E}\big[(Y - \mu)^2\big] + 2(\mu - c)\,\mathbb{E}[Y - \mu] + (\mu - c)^2 \\
&= \operatorname{Var}(Y) + (\mu - c)^2,
\end{aligned}
$$

porque $\mathbb{E}[Y - \mu] = 0$. Se minimiza en $c = \mu$: **la media es la mejor constante bajo pérdida cuadrática**, y el error mínimo es la varianza.

**Teorema.** Si $\mathbb{E}[Y^2] < \infty$, entonces para toda función $g$ con $\mathbb{E}[g(X)^2] < \infty$,

$$
\mathbb{E}\big[(Y - g(X))^2\big] \;\ge\; \mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])^2\big],
$$

con igualdad si y solo si $g(X) = \mathbb{E}[Y \mid X]$ con probabilidad 1.

*Demostración.* Sea $m(X) = \mathbb{E}[Y \mid X]$. Sumando y restando $m(X)$,

$$
\begin{aligned}
\mathbb{E}\big[(Y - g(X))^2\big] = \mathbb{E}\big[(Y - m(X))^2\big] &+ 2\,\mathbb{E}\big[(Y - m(X))(m(X) - g(X))\big] \\
&+ \mathbb{E}\big[(m(X) - g(X))^2\big].
\end{aligned}
$$

El término cruzado es cero por ortogonalidad (propiedad 4), porque $m(X) - g(X)$ es una función de $X$. El último término es la esperanza de un cuadrado, no negativa, y vale cero solo si $g(X) = m(X)$ con probabilidad 1. $\blacksquare$

Es el mismo argumento que para la constante, aplicado rebanada por rebanada: dentro de cada $X = x$, la mejor constante es la media de esa rebanada, $m(x)$.

**Consecuencia para el curso.** Sea $Y_1, \dots, Y_T$ la información disponible al tiempo $T$. El **pronóstico puntual óptimo bajo pérdida cuadrática** a horizonte $h$ es

$$
\hat{y}_{T+h \mid T} = \mathbb{E}[Y_{T+h} \mid Y_1, \dots, Y_T],
$$

y su error cuadrático esperado es $\mathbb{E}[\operatorname{Var}(Y_{T+h} \mid Y_1, \dots, Y_T)]$. Pronosticar bien es aproximar bien esta función del pasado. Dos lecturas de la figura de Melbourne: primero, la media condicional se aleja mucho de la media marginal (línea roja), así que saber lo que pasó ayer mejora el pronóstico de hoy; eso es precisamente la dependencia temporal. Segundo, la banda de cuantiles condicionales no es angosta: incluso conociendo el pasado queda incertidumbre irreducible, el término $\mathbb{E}[\operatorname{Var}(Y \mid X)]$ de la varianza total, que un buen pronóstico debe comunicar.

### 1.4.7 Tres grados de dependencia

El teorema dice que lo que importa para predecir en media es $\mathbb{E}[Y \mid X]$. Eso sugiere ordenar las formas en que $X$ puede "no decir nada" sobre $Y$, de la más fuerte a la más débil:

$$
X \perp Y \;\Longrightarrow\; \mathbb{E}[Y \mid X] = \mathbb{E}[Y] \;\Longrightarrow\; \operatorname{Cov}(X, Y) = 0.
$$

- **Independencia:** la distribución completa de $Y$ no cambia con $X$.
- **Independencia en media:** solo la media de $Y$ no cambia con $X$; otras características (la dispersión, por ejemplo) sí pueden cambiar.
- **No correlación:** solo la parte *lineal* de la relación es nula.

**Primera flecha.** Es la propiedad 3 de 1.4.5: si $X \perp Y$, $f_{Y \mid X}(y \mid x) = f_Y(y)$ y $\mathbb{E}[Y \mid X = x] = \mathbb{E}[Y]$ para todo $x$.

**Segunda flecha.** Supongamos $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$. Por la torre y "lo conocido sale", para cualquier función $g$,

$$
\mathbb{E}[g(X)\, Y] = \mathbb{E}\big[g(X)\, \mathbb{E}[Y \mid X]\big] = \mathbb{E}\big[g(X)\big]\, \mathbb{E}[Y].
$$

Con $g(x) = x$ queda $\mathbb{E}[XY] = \mathbb{E}[X]\,\mathbb{E}[Y]$, es decir, $\operatorname{Cov}(X, Y) = 0$. De hecho obtuvimos más: $Y$ no está correlacionada con **ninguna** función de $X$.

![Independencia, independencia en media y no correlación](dependencia_variables.png)

**Ninguna flecha se invierte.** La figura muestra un ejemplo de cada nivel, con $X \sim \mathcal{N}(0, 1)$ y la media condicional estimada en azul:

- *Independientes* (izquierda): $Y = \varepsilon$ con $\varepsilon \perp X$. La nube es igual para todo $x$.
- *Independencia en media sin independencia* (centro): $Y = (0.3 + |X|)\,\varepsilon$ con $\varepsilon \sim \mathcal{N}(0, 1)$ independiente de $X$. Por "lo conocido sale", $\mathbb{E}[Y \mid X] = (0.3 + |X|)\,\mathbb{E}[\varepsilon] = 0 = \mathbb{E}[Y]$, pero $\operatorname{Var}(Y \mid X) = (0.3 + |X|)^2$ cambia con $X$: la distribución condicional se abre en los extremos, así que $X$ y $Y$ no son independientes.
- *No correlación sin independencia en media* (derecha): el ejemplo de 1.4.2, $Y = X^2 - 1$ (más un poco de ruido). $\operatorname{Cov}(X, Y) = \mathbb{E}[X^3] = 0$, pero $\mathbb{E}[Y \mid X] = X^2 - 1$ cambia con $X$.

El caso de la derecha es el más importante para pronosticar: la correlación es cero y, sin embargo, conocer $X$ permite predecir $Y$ casi perfectamente. En el tema 1.6 esta misma escalera aparece entre el pasado y el presente de una serie.

### 1.4.8 Proyección lineal

La esperanza condicional puede ser cualquier función. Si nos restringimos a funciones **lineales** de un vector $Z$ (con $\operatorname{Var}(Z)$ invertible), el mejor predictor cuadrático es la **proyección lineal**

$$
\begin{gathered}
L(Y \mid 1, Z) = \beta_0 + Z^\top \beta, \\
\beta = \operatorname{Var}(Z)^{-1} \operatorname{Cov}(Z, Y), \qquad \beta_0 = \mathbb{E}[Y] - \mathbb{E}[Z]^\top \beta.
\end{gathered}
$$

*Derivación.* Buscamos $(b_0, b)$ que minimicen $Q(b_0, b) = \mathbb{E}\big[(Y - b_0 - Z^\top b)^2\big]$, una función cuadrática y convexa de $(b_0, b)$; basta igualar a cero sus derivadas.

1. Respecto de $b_0$: $-2\,\mathbb{E}[Y - b_0 - Z^\top b] = 0$, así que $b_0 = \mathbb{E}[Y] - \mathbb{E}[Z]^\top b$.
2. Sustituyendo, el error es $Y - b_0 - Z^\top b = (Y - \mathbb{E}Y) - (Z - \mathbb{E}Z)^\top b$, y la derivada respecto de $b$ es

$$
\begin{aligned}
&-2\,\mathbb{E}\Big[(Z - \mathbb{E}Z)\big((Y - \mathbb{E}Y) - (Z - \mathbb{E}Z)^\top b\big)\Big] \\
&\qquad = -2\big(\operatorname{Cov}(Z, Y) - \operatorname{Var}(Z)\, b\big) = 0,
\end{aligned}
$$

de donde $b = \operatorname{Var}(Z)^{-1}\operatorname{Cov}(Z, Y)$. $\blacksquare$

Con $Z$ escalar, $\beta = \operatorname{Cov}(Z, Y)/\operatorname{Var}(Z) = \rho\, \sigma_Y / \sigma_Z$: la pendiente de la recta de regresión.

**Ortogonalidad.** Las dos condiciones de primer orden dicen que el error $U = Y - L(Y \mid 1, Z)$ cumple

$$
\mathbb{E}[U] = 0, \qquad \mathbb{E}[Z\, U] = \mathbf{0}.
$$

La segunda sale de $\mathbb{E}[ZU] = \mathbb{E}[(Z - \mathbb{E}Z)U] + \mathbb{E}[Z]\,\mathbb{E}[U]$: el primer término es la condición 2 y el segundo vale cero por la condición 1. Es la versión lineal de la ortogonalidad de 1.4.5: allí el error era ortogonal a **toda** función de $X$; aquí solo a las funciones lineales de $Z$.

**Cuándo coincide con la esperanza condicional.** Si $\mathbb{E}[Y \mid Z] = a + Z^\top c$ es lineal, su error $V = Y - a - Z^\top c$ cumple $\mathbb{E}[V] = 0$ y $\mathbb{E}[Z V] = \mathbb{E}\big[Z\, \mathbb{E}[V \mid Z]\big] = \mathbf{0}$ por la ortogonalidad de 1.4.5. Esas son exactamente las condiciones de primer orden, que tienen solución única; luego $(a, c) = (\beta_0, \beta)$. La normal es el caso central: en 1.4.4, $\mathbb{E}[\mathbf{Y}_2 \mid \mathbf{Y}_1]$ es lineal con matriz $\boldsymbol{\Sigma}_{21}\boldsymbol{\Sigma}_{11}^{-1}$, la traspuesta de $\operatorname{Var}(\mathbf{Y}_1)^{-1}\operatorname{Cov}(\mathbf{Y}_1, \mathbf{Y}_2)$.

En general, como $L(Y \mid 1, Z)$ es una función de $Z$, el teorema de 1.4.6 da $\mathbb{E}\big[(Y - \mathbb{E}[Y \mid Z])^2\big] \le \mathbb{E}\big[(Y - L(Y \mid 1, Z))^2\big]$: la proyección lineal nunca le gana a la esperanza condicional.

![Proyección lineal contra esperanza condicional](proyeccion.png)

En el panel izquierdo (normal bivariada, $\rho = 0.8$) las dos coinciden. En el derecho, $Y = X^2 + \varepsilon$ con $X \sim \mathcal{N}(0, 1)$: $\beta = \operatorname{Cov}(X, X^2)/\operatorname{Var}(X) = 0$ y $\beta_0 = \mathbb{E}[Y] = 1$, así que la proyección es la recta horizontal $L = 1$, con error cuadrático $\operatorname{Var}(Y) = 2 + 0.25$; la esperanza condicional $X^2$ tiene error $0.25$. La proyección lineal solo usa covarianzas, y la covarianza no ve esta dependencia.

### 1.4.9 Más información, menor error

En la temperatura de Melbourne podemos condicionar en el día anterior, en el mes o en ambos. Estimando cada esperanza condicional con promedios por celda (ayer redondeado a 1 °C, mes), el error cuadrático medio baja de 16.6 °C² (sin información: la media marginal) a 7.7 (mes), 6.5 (ayer) y 5.2 (ayer y mes). El panel derecho muestra por qué ayudan ambos: con la misma temperatura ayer, el pronóstico de hoy es más alto en enero que en julio.

![Error cuadrático según la información](informacion.png)

No es casualidad. **Torre generalizada:** $\mathbb{E}\big[\mathbb{E}[Y \mid X, Z] \mid X\big] = \mathbb{E}[Y \mid X]$. En efecto, con $m(x, z) = \mathbb{E}[Y \mid X = x, Z = z]$,

$$
\begin{aligned}
\mathbb{E}\big[m(X, Z) \mid X = x\big] &= \int m(x, z)\, f_{Z \mid X}(z \mid x)\, dz \\
&= \iint y\, f_{Y \mid X, Z}(y \mid x, z)\, f_{Z \mid X}(z \mid x)\, dy\, dz \\
&= \int y\, f_{Y \mid X}(y \mid x)\, dy,
\end{aligned}
$$

porque $f_{Y \mid X, Z}\, f_{Z \mid X} = f_{Y, Z \mid X}$ (regla de la cadena condicionando en $x$) e integrar en $z$ deja $f_{Y \mid X}$.

**Más información nunca empeora.** Cualquier función de $X$ es también una función de $(X, Z)$ que ignora $Z$. Aplicando el teorema anterior con $(X, Z)$ en lugar de $X$ y $g(X, Z) = \mathbb{E}[Y \mid X]$:

$$
\mathbb{E}\big[(Y - \mathbb{E}[Y \mid X, Z])^2\big] \le \mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])^2\big].
$$

Una advertencia: esto vale para las esperanzas verdaderas. Con estimaciones, condicionar en más variables parte los datos en celdas más pequeñas; con pocos datos por celda el promedio de la celda se ajusta al ruido y el error medido en la misma muestra es optimista. Es el mismo fenómeno del tema 1.2: un error medido con datos que el modelo ya vio subestima el error real.

La ley de la varianza total de 1.4.5 da la misma conclusión desde otro ángulo: el error cuadrático del mejor predictor es $\mathbb{E}[\operatorname{Var}(Y \mid X)] = \operatorname{Var}(Y) - \operatorname{Var}(\mathbb{E}[Y \mid X])$. Agregar información solo puede aumentar la parte explicada $\operatorname{Var}(\mathbb{E}[Y \mid \cdot\,])$ y, por lo tanto, reducir la no explicada.

**Jensen condicional.** $\big(\mathbb{E}[Y \mid Z]\big)^2 \le \mathbb{E}[Y^2 \mid Z]$. Con $m(Z) = \mathbb{E}[Y \mid Z]$, la varianza condicional se expande igual que la varianza ordinaria de 1.4.2, usando "lo conocido sale" para sacar $m(Z)$:

$$
\begin{aligned}
0 \le \operatorname{Var}(Y \mid Z) &= \mathbb{E}\big[(Y - m(Z))^2 \mid Z\big] \\
&= \mathbb{E}[Y^2 \mid Z] - 2\, m(Z)\, \mathbb{E}[Y \mid Z] + m(Z)^2 \\
&= \mathbb{E}[Y^2 \mid Z] - m(Z)^2.
\end{aligned}
$$

La diferencia entre los dos lados es exactamente la varianza condicional. (Es el caso $\varphi(y) = y^2$ de la desigualdad de Jensen condicional, $\varphi(\mathbb{E}[Y \mid Z]) \le \mathbb{E}[\varphi(Y) \mid Z]$ para toda $\varphi$ convexa.) Tomando esperanzas y usando la torre, $\mathbb{E}\big[m(Z)^2\big] \le \mathbb{E}[Y^2]$: la media condicional nunca tiene más segundo momento que la variable original.

**Covarianza con la media condicional.** $\operatorname{Cov}(Y, Z) = \operatorname{Cov}\big(\mathbb{E}[Y \mid Z], Z\big)$. Por la torre y "lo conocido sale", $\mathbb{E}[YZ] = \mathbb{E}\big[Z\, \mathbb{E}[Y \mid Z]\big]$ y $\mathbb{E}[Y] = \mathbb{E}\big[\mathbb{E}[Y \mid Z]\big]$, así que

$$
\operatorname{Cov}(Y, Z) = \mathbb{E}\big[Z\, m(Z)\big] - \mathbb{E}\big[m(Z)\big]\, \mathbb{E}[Z] = \operatorname{Cov}\big(m(Z), Z\big).
$$

La covarianza con $Z$ solo "ve" la parte de $Y$ que $Z$ explica; el resto, $Y - m(Z)$, es ortogonal a $Z$. Una consecuencia: la proyección lineal de $Y$ sobre $Z$ y la de $m(Z)$ sobre $Z$ tienen la misma pendiente.

![Jensen condicional y covarianza con la media condicional](jensen_cov.png)

Con la temperatura de Melbourne ($Z$ = ayer, $Y$ = hoy): a la izquierda, $\mathbb{E}[Y^2 \mid Z] - (\mathbb{E}[Y \mid Z])^2$ estimado por celda es siempre positivo y crece en los días cálidos, que son más variables. A la derecha, la covarianza de hoy con ayer (10.98) y la de la media condicional con ayer (10.90) casi coinciden; la pequeña diferencia viene de estimar $m$ con celdas de 1 °C.

### 1.4.10 Cuantiles

La **función de distribución** de $Y$ es $F(y) = \mathbb{P}(Y \le y)$: no decreciente, continua por la derecha, con límites 0 en $-\infty$ y 1 en $+\infty$. Para $\tau \in (0, 1)$, el **cuantil** $\tau$ es

$$
q_\tau = F^{-1}(\tau) := \inf\{\, y \in \mathbb{R} : F(y) \ge \tau \,\}.
$$

Dos hechos que se siguen de la definición:

- **El ínfimo se alcanza: $F(q_\tau) \ge \tau$.** Hay puntos $y_n \downarrow q_\tau$ con $F(y_n) \ge \tau$, y por continuidad por la derecha $F(q_\tau) = \lim F(y_n) \ge \tau$.
- **Por debajo del cuantil, $F(y) < \tau$.** Si $y < q_\tau$ y fuera $F(y) \ge \tau$, $y$ estaría en el conjunto y $q_\tau$ no sería su ínfimo.

Así, $q_\tau$ está bien definido aunque $F$ tenga saltos (variables discretas, como la demanda en unidades) o tramos planos. Si $F$ es continua y estrictamente creciente, $q_\tau$ es simplemente la única solución de $F(q) = \tau$. La mediana es $q_{0.5}$, y un intervalo de predicción al 80 % se construye con $[q_{0.1}, q_{0.9}]$: contiene la observación con probabilidad $F(q_{0.9}) - F(q_{0.1}) = 0.8$ cuando $F$ es continua.

![Distribución empírica y pérdida asimétrica](cuantiles.png)

En el panel izquierdo, la función de distribución empírica de la temperatura mínima, $\hat F(y) = \frac{1}{n}\#\{i : y_i \le y\}$, con sus cuantiles 0.1, 0.5 y 0.9: se leen yendo de $\tau$ en el eje vertical hasta la curva y bajando al eje horizontal.

**Cuantiles que cambian con el mes.** Como con la media, podemos condicionar: los cuantiles de la temperatura en cada mes son cuantiles de la distribución condicional. La distribución cambia de posición **y** de ancho a lo largo del año: el invierno es más estrecho que el verano, y la media y la mediana casi coinciden porque cada mes es aproximadamente simétrico. Un intervalo de predicción honesto debe cambiar de ancho con el mes.

![Cuantiles por mes](cuantiles_mes.png)

### 1.4.11 La pérdida que minimiza cada cuantil

Así como la media es el minimizador de la pérdida cuadrática, cada cuantil minimiza una pérdida. Para $\tau \in (0, 1)$ define la pérdida asimétrica

$$
\rho_\tau(u) = \begin{cases} \tau\, u & u \ge 0, \\ (\tau - 1)\, u & u < 0, \end{cases}
$$

que castiga quedarse corto ($u = y - q > 0$) con peso $\tau$ y pasarse con peso $1 - \tau$ (panel derecho de la figura de cuantiles). Es no negativa, lineal a trozos y con un quiebre en 0.

**Teorema.** Si $Y$ tiene densidad $f$ y $\mathbb{E}|Y| < \infty$, entonces $q_\tau$ minimiza $L(q) = \mathbb{E}\big[\rho_\tau(Y - q)\big]$.

*Demostración.* Partimos la esperanza según el signo de $Y - q$:

$$
L(q) = \tau \int_q^\infty (y - q) f(y)\, dy + (1 - \tau)\int_{-\infty}^q (q - y) f(y)\, dy.
$$

Derivamos cada integral respecto de $q$ con la regla de Leibniz, $\frac{d}{dq}\int_{q}^{\infty} h(y, q)\, dy = -h(q, q) + \int_q^\infty \partial_q h(y, q)\, dy$ (y análogamente para el límite superior). Los términos de frontera valen cero porque los integrandos se anulan en $y = q$; quedan las derivadas de los integrandos, $-f(y)$ y $+f(y)$:

$$
\begin{aligned}
L'(q) &= -\tau \int_q^\infty f(y)\, dy + (1 - \tau)\int_{-\infty}^q f(y)\, dy \\
&= -\tau\,\big(1 - F(q)\big) + (1 - \tau)\, F(q) = F(q) - \tau.
\end{aligned}
$$

Como $L'(q) = F(q) - \tau$ es no decreciente, $L$ es convexa (si $f$ es continua, $L''(q) = f(q) \ge 0$). Una función convexa alcanza su mínimo donde la derivada cambia de signo: $L'(q) < 0$ para $q < q_\tau$ y $L'(q) \ge 0$ para $q \ge q_\tau$, por los dos hechos de 1.4.10. Así que $q_\tau$ es un minimizador. $\blacksquare$

La lectura intuitiva: mover el pronóstico un poco hacia arriba reduce la pérdida por quedarse corto en las observaciones de arriba (que tienen probabilidad $1 - F(q)$, cada una con peso $\tau$) y la aumenta en las de abajo (probabilidad $F(q)$, peso $1 - \tau$). En el óptimo ambos efectos se equilibran: $\tau(1 - F(q)) = (1 - \tau)F(q)$, es decir, $F(q) = \tau$.

Con $\tau = 1/2$, $\rho_{1/2}(u) = |u|/2$: **la mediana minimiza el error absoluto esperado**. La verificación numérica con la temperatura de Melbourne: la pérdida promedio $\frac{1}{n}\sum_i \rho_\tau(y_i - q)$ de un pronóstico constante $q$ se minimiza en el cuantil empírico correspondiente (líneas punteadas), y las pérdidas cuadrática y absoluta en la media y la mediana.

![Pérdidas promedio contra el pronóstico constante](perdidas.png)

La moraleja es que **el pronóstico "correcto" depende de la pérdida**: con pérdida cuadrática conviene la media condicional; con absoluta, la mediana; si quedarse corto cuesta distinto que pasarse, un cuantil. Si quedarse corto cuesta $c_1$ por unidad y pasarse $c_2$, la pérdida es proporcional a $\rho_\tau$ con $\tau = c_1/(c_1 + c_2)$.

## Tema 1.5 Momentos de un proceso

Aplicando las definiciones del tema 1.4 a cada $Y_t$ y a cada par $(Y_s, Y_t)$ obtenemos las funciones que describen un proceso hasta segundo orden:

$$
\mu_t = \mathbb{E}[Y_t], \qquad \gamma(s, t) = \operatorname{Cov}(Y_s, Y_t), \qquad \rho(s, t) = \frac{\gamma(s, t)}{\sqrt{\gamma(s, s)\, \gamma(t, t)}}.
$$

$\mu_t$ es la **función de medias** y $\gamma$ la **función de autocovarianza**. El prefijo "auto" indica que medimos la covarianza de la serie consigo misma en dos instantes. Por 1.4.3, $\gamma$ es simétrica, $\gamma(t, t) = \operatorname{Var}(Y_t)$, y para cualesquiera $t_1, \dots, t_k$ la matriz $\big[\gamma(t_i, t_j)\big]_{i,j}$ es semidefinida positiva.

### 1.5.1 Momentos del proceso simulado

Para el proceso de las figuras, $Y_t = \sum_{j=1}^{t} \varepsilon_j$ con $\varepsilon_j$ i.i.d. $\mathcal{N}(0, 1)$:

- **Media:** por linealidad, $\mu_t = \sum_{j=1}^t \mathbb{E}[\varepsilon_j] = 0$ para todo $t$.
- **Autocovarianza:** por bilinealidad, con $s \le t$,

$$
\gamma(s, t) = \operatorname{Cov}\Big(\sum_{i=1}^{s} \varepsilon_i, \sum_{j=1}^{t} \varepsilon_j\Big) = \sum_{i=1}^{s} \sum_{j=1}^{t} \operatorname{Cov}(\varepsilon_i, \varepsilon_j) = \sum_{i=1}^{s} \operatorname{Var}(\varepsilon_i) = s,
$$

porque $\operatorname{Cov}(\varepsilon_i, \varepsilon_j) = 0$ si $i \ne j$ y solo sobreviven los $s$ pares $i = j \le s$. En general, $\gamma(s, t) = \min(s, t)$.
- **Varianza y correlación:** $\operatorname{Var}(Y_t) = \gamma(t, t) = t$ y $\rho(s, t) = \min(s, t)/\sqrt{st} = \sqrt{s/t}$ para $s \le t$.

![Media, banda y covarianzas entre instantes del proceso simulado](momentos.png)

La figura confirma las fórmulas con 300 realizaciones: $\hat\mu_t$ se mantiene en cero, la banda $\pm 2\sqrt{\hat\gamma(t, t)} \approx \pm 2\sqrt{t}$ se abre con $t$, y el mapa de calor de $\hat\gamma(s, t)$ es $\min(s, t)$: crece al alejarse del origen aunque $|s - t|$ sea el mismo. Por ejemplo, $\rho(30, 80) = \sqrt{30/80} \approx 0.61$, la inclinación de la nube $(Y_{t_1}, Y_{t_2})$ del tema 1.3. Aquí pudimos estimar $\mu_t$ y $\gamma(s, t)$ porque tenemos muchas realizaciones; con una sola, si dependen de $s$ y $t$ libremente, no hay forma de estimarlas. El tema 1.6 estudia la condición que lo hace posible.

## Tema 1.6 Estacionariedad y ergodicidad

### 1.6.1 De i.i.d. a series de tiempo

En el tema 1.2 vimos que el split aleatorio falla porque una serie no es i.i.d. Conviene separar el supuesto en sus dos partes, porque cada una tiene un reemplazo distinto en series de tiempo:

| Supuesto de ML | Para qué sirve | Reemplazo en series de tiempo |
|---|---|---|
| **Idénticamente distribuidas** | Todas las filas hablan de la misma distribución: lo aprendido con unas vale para otras. | **Estacionariedad:** la distribución no depende de *cuándo* miramos. |
| **Independientes** | Cada fila aporta información nueva; promediar muchas filas acerca a la media verdadera. | **Ergodicidad:** la dependencia se desvanece lo suficiente como para que promediar en el tiempo funcione. |

![Los cuatro casos](id_ind.png)

La figura muestra las cuatro combinaciones. Arriba a la izquierda, i.i.d. Arriba a la derecha, valores idénticamente distribuidos pero dependientes: cada valor se parece al anterior. Abajo a la izquierda, independientes pero con varianza creciente. Abajo a la derecha, el proceso de sumas de choques del tema 1.3, que no cumple ninguna de las dos.

### 1.6.2 Estacionariedad estricta y débil

**Estacionariedad estricta.** $\{Y_t\}$ es estrictamente estacionario si para todo $k$, todos los instantes $t_1, \dots, t_k$ y todo desplazamiento $h$,

$$
(Y_{t_1}, \dots, Y_{t_k}) \overset{d}{=} (Y_{t_1 + h}, \dots, Y_{t_k + h}),
$$

donde $\overset{d}{=}$ significa "tienen la misma distribución". En el lenguaje de 1.3.2: todas las distribuciones finito-dimensionales son invariantes a desplazamientos en el tiempo. Con $k = 1$, cada $Y_t$ tiene la misma distribución, que es el "idénticamente distribuidas"; con $k \ge 2$, además, la dependencia entre instantes solo depende de sus distancias.

![Distribuciones que no dependen de t](estacionaria.png)

En la figura, un proceso estacionario simulado: la distribución de $Y_{20}$ y la de $Y_{70}$ coinciden (izquierda), y las nubes de los pares $(Y_{20}, Y_{25})$ y $(Y_{70}, Y_{75})$, a la misma distancia, también (derecha).

**Existencia de momentos.** Para hablar de media y covarianzas necesitamos que existan. $\mathbb{E}[Y_t]$ existe si $\mathbb{E}|Y_t| < \infty$; si además $\mathbb{E}[Y_t^2] < \infty$, todas las covarianzas son finitas por Cauchy–Schwarz (1.4.2): $|\gamma(s, t)| \le \sqrt{\gamma(s, s)\, \gamma(t, t)} < \infty$.

**Estacionariedad débil (o de segundo orden).** $\{Y_t\}$ es débilmente estacionario si

$$
\mathbb{E}[Y_t^2] < \infty, \qquad \mu_t = \mu \ \text{ para todo } t, \qquad \gamma(s, t) \ \text{ depende solo de } |s - t|.
$$

Escribimos entonces $\gamma(h) = \operatorname{Cov}(Y_t, Y_{t+h})$, la autocovarianza a distancia $h$.

**Estricta con segundo momento finito implica débil.** Si $Y_t \overset{d}{=} Y_s$, sus medias coinciden: $\mu_t = \mu_s$. Si $(Y_s, Y_t) \overset{d}{=} (Y_{s+h}, Y_{t+h})$, sus covarianzas coinciden: $\gamma(s, t) = \gamma(s + h, t + h)$ para todo $h$. Tomando $h = -s$, $\gamma(s, t) = \gamma(0, t - s)$, que solo depende de $t - s$; por simetría de la covarianza, solo de $|t - s|$. $\blacksquare$

**Débil no implica estricta.** El ejemplo de ruido blanco de 1.6.3 alterna valores normales (en $t$ impar) con valores $(\varepsilon^2 - 1)/\sqrt{2}$ (en $t$ par): tiene media 0, varianza 1 y covarianzas cero en todo $t$, así que es débilmente estacionario; pero la distribución en $t$ par no es normal (nunca baja de $-1/\sqrt{2}$), así que no es estrictamente estacionario.

**Estricta no implica débil.** Una sucesión i.i.d. siempre es estrictamente estacionaria: la distribución conjunta de $(Y_{t_1}, \dots, Y_{t_k})$ es el producto de $k$ marginales idénticas, que no depende de los instantes. Pero si las $Y_t$ son i.i.d. **Cauchy**, con densidad $f(y) = \frac{1}{\pi(1 + y^2)}$,

$$
\mathbb{E}|Y_t| = \int_{-\infty}^{\infty} \frac{|y|}{\pi(1 + y^2)}\, dy = \frac{2}{\pi}\int_0^\infty \frac{y}{1 + y^2}\, dy = \frac{1}{\pi} \lim_{b \to \infty} \log(1 + b^2) = \infty,
$$

así que la media no existe y el proceso no es débilmente estacionario. Un hecho conocido de la distribución de Cauchy (que no demostramos aquí) es que el promedio de $T$ Cauchy i.i.d. vuelve a ser Cauchy estándar, sin importar $T$: promediar no ayuda nada.

![Promedios de normales y de Cauchy](cauchy.png)

La figura repite 3000 veces el promedio de $T = 10$ y $T = 1000$ valores. Con normales, el promedio de 1000 valores se concentra mucho más cerca de 0 que el de 10; con Cauchy, las dos distribuciones son la misma (los valores fuera de $\pm 6$ se acumulan en los bordes).

**El caso normal: débil equivale a estricta.** Un proceso es **gaussiano** si todas sus distribuciones finito-dimensionales son normales multivariadas. Por 1.4.4, una normal multivariada queda determinada por su vector de medias y su matriz de covarianzas. Si el proceso es gaussiano y débilmente estacionario, $(Y_{t_1}, \dots, Y_{t_k})$ y $(Y_{t_1 + h}, \dots, Y_{t_k + h})$ tienen el mismo vector de medias ($\mu$ en cada entrada) y la misma matriz de covarianzas (entradas $\gamma(|t_i - t_j|)$), así que tienen la misma distribución: el proceso es estrictamente estacionario.

**Un proceso que no es estacionario.** El proceso de sumas de choques de 1.5.1 tiene $\mu_t = 0$ constante, pero $\operatorname{Var}(Y_t) = t$ crece y $\gamma(s, t) = \min(s, t)$ no depende solo de $|s - t|$: no es estacionario en ningún sentido. Es la banda que se abre en la figura del tema 1.5.

### 1.6.3 Ruido blanco y diferencias de martingala

Los procesos más simples son aquellos en los que el pasado no ayuda a predecir el presente. Hay tres versiones, que son la escalera de 1.4.7 aplicada al par (pasado, presente). Supongamos media cero; denotamos por $\mathcal{I}_{t-1} = (Y_{t-1}, Y_{t-2}, \dots)$ el pasado.

| Proceso | Definición | Análogo entre variables (1.4.7) |
|---|---|---|
| **i.i.d.** con media 0 y varianza $\sigma^2 < \infty$ | las $Y_t$ son independientes y con la misma distribución | $X \perp Y$ |
| **Diferencia de martingala** | $\mathbb{E}[Y_t \mid \mathcal{I}_{t-1}] = 0$ para todo $t$ | $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$ |
| **Ruido blanco** | $\mathbb{E}[Y_t] = 0$, $\operatorname{Var}(Y_t) = \sigma^2$, $\operatorname{Cov}(Y_t, Y_s) = 0$ si $t \ne s$ | $\operatorname{Cov}(X, Y) = 0$ |

Una diferencia de martingala es impredecible **en media**: por 1.4.6, el mejor pronóstico cuadrático de $Y_t$ con su pasado es $0$. Un ruido blanco es impredecible **linealmente**: ninguna combinación lineal del pasado ayuda (por 1.4.8, la proyección sobre el pasado tiene $\beta = 0$), pero una función no lineal sí podría.

**i.i.d. ⇒ diferencia de martingala.** Si las $Y_t$ son independientes, $Y_t$ es independiente de $\mathcal{I}_{t-1}$ y, por la propiedad 3 de 1.4.5, $\mathbb{E}[Y_t \mid \mathcal{I}_{t-1}] = \mathbb{E}[Y_t] = 0$.

**Diferencia de martingala con varianza constante ⇒ ruido blanco.** Por la torre, $\mathbb{E}[Y_t] = \mathbb{E}\big[\mathbb{E}[Y_t \mid \mathcal{I}_{t-1}]\big] = 0$. Para $h \ge 1$, $Y_{t-h}$ es parte del pasado $\mathcal{I}_{t-1}$, así que por "lo conocido sale",

$$
\operatorname{Cov}(Y_t, Y_{t-h}) = \mathbb{E}[Y_t\, Y_{t-h}] = \mathbb{E}\big[Y_{t-h}\, \mathbb{E}[Y_t \mid \mathcal{I}_{t-1}]\big] = \mathbb{E}[Y_{t-h} \cdot 0] = 0.
$$

La varianza constante hay que pedirla aparte: la definición de diferencia de martingala no dice nada sobre la varianza. $\blacksquare$

![i.i.d., diferencia de martingala y ruido blanco](jerarquia_procesos.png)

En la figura, arriba una realización de cada proceso; abajo, la nube de $(y_{t-1}, y_t)$ con la media condicional estimada (línea) y la banda entre los cuantiles 10 % y 90 %. Ninguna flecha se invierte:

**Diferencia de martingala que no es i.i.d.** (centro). Sea $\varepsilon_t$ i.i.d. $\mathcal{N}(0, 1)$, independiente del pasado, y

$$
Y_t = \sigma_t\, \varepsilon_t, \qquad \sigma_t^2 = 0.2 + 0.8\, Y_{t-1}^2.
$$

Dado el pasado, $\sigma_t$ es conocida, así que $\mathbb{E}[Y_t \mid \mathcal{I}_{t-1}] = \sigma_t\, \mathbb{E}[\varepsilon_t] = 0$: es una diferencia de martingala. Pero $\operatorname{Var}(Y_t \mid \mathcal{I}_{t-1}) = \sigma_t^2$ depende de $Y_{t-1}$: después de un valor grande viene, en promedio, un valor más disperso. Por eso los valores grandes llegan en rachas (arriba) y la banda se abre en los extremos (abajo), igual que en el caso central de 1.4.7. Su varianza es constante: si $\operatorname{Var}(Y_t) = v$ para todo $t$, por la ley de la varianza total $v = \mathbb{E}[\sigma_t^2] = 0.2 + 0.8\, v$, de donde $v = 1$. Por lo tanto también es ruido blanco.

**Ruido blanco que no es diferencia de martingala** (derecha). Sean $\varepsilon_t$ i.i.d. $\mathcal{N}(0, 1)$ y

$$
Y_t = \begin{cases} \varepsilon_t & t \text{ impar}, \\ (Y_{t-1}^2 - 1)/\sqrt{2} & t \text{ par}. \end{cases}
$$

Es el ejemplo $Y = X^2$ de 1.4.2 metido en el tiempo. Comprobemos que es ruido blanco:

- *Media:* en $t$ impar, $\mathbb{E}[\varepsilon_t] = 0$; en $t$ par, $\mathbb{E}[\varepsilon_{t-1}^2 - 1]/\sqrt{2} = (1 - 1)/\sqrt{2} = 0$.
- *Varianza:* en $t$ impar, 1; en $t$ par, $\operatorname{Var}(\varepsilon^2)/2 = (\mathbb{E}[\varepsilon^4] - 1)/2 = (3 - 1)/2 = 1$, usando $\mathbb{E}[\varepsilon^4] = 3$ para la normal estándar.
- *Covarianzas:* el único par que comparte un $\varepsilon$ es ($t - 1$ impar, $t$ par): $\operatorname{Cov}\big(\varepsilon_{t-1}, (\varepsilon_{t-1}^2 - 1)/\sqrt{2}\big) = \mathbb{E}[\varepsilon^3]/\sqrt{2} = 0$. Cualquier otro par depende de $\varepsilon$ distintos, independientes, y su covarianza es cero.

Pero en $t$ par, $\mathbb{E}[Y_t \mid \mathcal{I}_{t-1}] = (Y_{t-1}^2 - 1)/\sqrt{2} \ne 0$: el valor es **perfectamente** predecible con una función no lineal del pasado, aunque toda correlación sea cero. La correlación de la figura es $\approx 0$ y la nube es una parábola.

La moraleja para el curso: "la serie no tiene autocorrelación" no significa "no hay nada que predecir".

### 1.6.4 Ergodicidad

La estacionariedad garantiza que todos los $Y_t$ hablan de la misma media $\mu$. Pero en una serie observamos una sola realización (tema 1.3): no podemos promediar sobre $\omega$, solo sobre $t$. La pregunta es si el **promedio temporal** de una realización,

$$
\bar y_T = \frac{1}{T} \sum_{t=1}^{T} y_t,
$$

se acerca al **promedio sobre realizaciones** $\mu = \mathbb{E}[Y_t]$ cuando $T$ crece. Un proceso estacionario es **ergódico** (para la media) cuando sí: para $T$ grande, el promedio temporal de casi cualquier realización está cerca de $\mu$. Es lo que permite estimar con una sola realización, y es lo que en i.i.d. hacía la independencia: cada observación nueva aporta información que no estaba en las anteriores.

![Promedios temporales en procesos ergódicos y no ergódicos](ergodicidad.png)

**Un proceso ergódico** (izquierda). Cinco realizaciones de un proceso estacionario en el que cada valor se parece al anterior pero la dependencia se desvanece con la distancia: $\gamma(h) = 0.8^{h}$. Cada línea gruesa es el promedio acumulado $\bar y_t$ de una realización; al principio dependen mucho de dónde empezó cada una, pero todas terminan cerca de $\mu = 0$.

**Un proceso estacionario que no es ergódico** (derecha). Sea $Z \sim \mathcal{N}(0, 1)$, sorteada **una vez**, y $\varepsilon_t$ i.i.d. independientes de $Z$:

$$
Y_t = Z + \varepsilon_t.
$$

Es estrictamente estacionario: $(Y_{t_1 + h}, \dots, Y_{t_k + h}) = (Z + \varepsilon_{t_1 + h}, \dots)$ tiene la misma distribución que $(Z + \varepsilon_{t_1}, \dots)$, porque los $\varepsilon$ son i.i.d. e independientes de $Z$. Su media es $\mu = \mathbb{E}[Z] + 0 = 0$. Pero el promedio temporal de una realización es

$$
\bar y_T = Z + \bar\varepsilon_T,
$$

que se acerca a **su propio** $Z$, no a $\mu = 0$: cada realización se queda en su nivel. Las covarianzas muestran por qué: $\gamma(h) = \operatorname{Cov}(Z + \varepsilon_t, Z + \varepsilon_{t+h}) = \operatorname{Var}(Z) = 1$ para todo $h \ge 1$; la dependencia **no se desvanece** con la distancia. El caso extremo, $Y_t = Z$ para todo $t$ (sin $\varepsilon$), es el ejemplo clásico: estacionario, y una sola realización es una línea horizontal que no dice nada sobre la distribución de $Z$.

Para la temperatura de Melbourne esto significa: si el clima es estacionario y ergódico, diez años de una sola ciudad bastan para aprender su distribución; si cada ciudad tuviera su propio nivel fijo $Z$, una sola serie nunca nos diría nada sobre las demás.

La sección siguiente cuantifica qué tan rápido se acerca el promedio temporal cuando las covarianzas se desvanecen, y qué pasa cuando no lo hacen.

### 1.6.5 Promediar variables dependientes

Si $Y_1, \dots, Y_T$ tienen media común $\mu$, la media muestral $\bar{Y} = \frac{1}{T}\sum_{t=1}^T Y_t$ es insesgada por linealidad, y por la varianza de una suma (1.4.2) con $a_t = 1/T$,

$$
\operatorname{Var}(\bar{Y}) = \frac{1}{T^2} \sum_{s=1}^{T} \sum_{t=1}^{T} \gamma(s, t).
$$

Mientras más pequeña sea esta varianza, más cerca de $\mu$ suele estar el promedio de una realización.

**Caso independiente.** Si las $Y_t$ son i.i.d. con varianza $\sigma^2$, solo sobreviven los $T$ términos diagonales: $\operatorname{Var}(\bar{Y}) = T\sigma^2/T^2 = \sigma^2 / T$, que se hace tan pequeña como queramos aumentando $T$.

**Covarianzas que se desvanecen.** La serie dependiente de la figura se simuló con varianza 1 y $\gamma(s, t) = \phi^{|s - t|}$, $\phi = 0.8$: valores cercanos se parecen y la covarianza se desvanece con la distancia. Agrupando los pares por distancia $h = |s - t|$ (hay $T$ pares con $h = 0$ y $2(T - h)$ pares con distancia $h \ge 1$),

$$
\operatorname{Var}(\bar{Y}) = \frac{1}{T^2}\Big[T + 2\sum_{h=1}^{T-1} (T - h)\,\phi^h\Big].
$$

Con $T = 100$ la suma da $0.086$, contra $1/100 = 0.01$ en el caso independiente: casi nueve veces más varianza, desviación estándar $0.29$ contra $0.10$. Es lo que muestra el histograma. Aun así, la varianza sigue bajando al crecer $T$ (con $T = 1000$ es unas diez veces menor), porque cada término $\phi^h$ se desvanece: el proceso es ergódico, solo que aprende más despacio.

![Media muestral con y sin dependencia](promedio.png)

Dicho de otro modo, 100 observaciones dependientes informan sobre $\mu$ lo mismo que unas $100 \times 0.01/0.086 \approx 12$ independientes. La dependencia estorba al promediar, pero es justo lo que ayuda a pronosticar.

**Covarianzas que no se desvanecen.** En el ejemplo no ergódico de 1.6.4, $\gamma(s, t) = 1$ para $s \ne t$ y $\operatorname{Var}(Y_t) = 1 + \sigma_\varepsilon^2$, así que

$$
\operatorname{Var}(\bar Y) = \frac{1}{T^2}\big[T(1 + \sigma_\varepsilon^2) + T(T - 1)\big] = 1 + \frac{\sigma_\varepsilon^2}{T} \;\ge\; 1:
$$

por más que crezca $T$, la varianza del promedio nunca baja de $\operatorname{Var}(Z) = 1$. Y en el proceso de sumas de choques de 1.5.1, que ni siquiera es estacionario, $\gamma(s, t) = \min(s, t)$. Contando cuántos pares tienen $\min(s, t) = k$ (son $2(T - k) + 1$),

$$
\begin{aligned}
\sum_{s=1}^{T}\sum_{t=1}^{T} \min(s, t) &= \sum_{k=1}^{T} k\,\big(2(T - k) + 1\big) \\
&= (2T + 1)\frac{T(T+1)}{2} - 2\,\frac{T(T+1)(2T+1)}{6} \\
&= \frac{T(T+1)(2T+1)}{6},
\end{aligned}
$$

así que $\operatorname{Var}(\bar Y) = \frac{(T+1)(2T+1)}{6T} \approx T/3$, que **crece** con $T$: promediar más tiempo empeora las cosas.

## Tema 1.7 Formato panel

En la práctica casi nunca se pronostica una sola serie: una cadena de tiendas pronostica cada producto en cada sucursal; un operador eléctrico, cada nodo de la red. A esa colección de series la llamamos **panel**. Las librerías que usaremos en el curso reciben el panel en **formato largo** con tres columnas:

| Columna | Contenido | Tipo |
|---|---|---|
| `unique_id` | Identificador de la serie | texto o entero |
| `ds` | Marca de tiempo | fecha / fecha-hora (o entero) |
| `y` | Valor observado | numérico |

Una fila es una observación $(i, t, y_{i,t})$. Otras variables (precio, feriados, temperatura) se agregan como columnas adicionales. Ejemplo con datos reales de emisiones de CO₂ per cápita de [Our World in Data](https://github.com/owid/co2-data):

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

Cinco series de 76 años (1950–2025), 380 filas en total. Cada `unique_id` ocupa un bloque contiguo de filas ordenado por `ds`, y cada bloque es una línea de la gráfica:

![Tabla larga y gráfica del panel](panel.png)

Detalles que causan errores silenciosos:

- **Tipos:** `ds` debe ser fecha, no texto. Aquí `schema_overrides` evita que `polars` lea `y` como texto porque las primeras filas del archivo están vacías.
- **Frecuencia y huecos:** se suele suponer una frecuencia fija (`"1d"`, `"1mo"`, `"1y"`…) sin fechas intermedias faltantes. Una fecha ausente no es lo mismo que un cero: en ventas, cero significa "no se vendió" y una fila faltante puede significar "no hay registro".
- **Orden:** ordena por `unique_id` y `ds`. Operaciones como `shift` (el valor anterior) asumen ese orden dentro de cada serie.
- **Largo vs. ancho:** una tabla con una columna por país es formato ancho; `panel.pivot(on="unique_id", index="ds", values="y")` pasa de largo a ancho y `unpivot` regresa.

¿Por qué largo? Porque escala a miles de series de distinta longitud con el mismo código: agregar una serie es agregar filas, no columnas.

### 1.7.1 Huecos reales

Antes de analizar una serie hay que revisar que esté completa. El archivo de Melbourne tiene 3650 filas para 3652 días: faltan el 31 de diciembre de 1984 y el de 1988. Se detecta comparando contra la rejilla completa de fechas:

```python
completas = pl.DataFrame({"Date": pl.date_range(df["Date"].min(), df["Date"].max(), "1d", eager=True)})
faltan = completas.join(df, on="Date", how="anti")   # 1984-12-31 y 1988-12-31
```

![Fechas faltantes en Melbourne](huecos.png)

### 1.7.2 Ancho y largo

La misma información cabe en dos formas. `pivot` pasa de largo a ancho y `unpivot` regresa:

```python
ancho = panel.pivot(on="unique_id", index="ds", values="y")
largo = ancho.unpivot(index="ds", variable_name="unique_id", value_name="y")
```

![Formato ancho y largo](ancho_largo.png)

## Tema 1.8 El arco del curso

| Bloque | Semanas | Pregunta |
|---|---|---|
| Fundamentos | 1–4 | ¿Qué estructura tiene una serie y cómo se evalúa honestamente un pronóstico? |
| Clásicos | 5–7 | ETS y ARIMA: modelos explícitos de $\mathbb{E}[Y_{T+h} \mid Y_1, \dots, Y_T]$ y su incertidumbre. |
| Probabilístico | 8 | Pronosticar cuantiles y distribuciones, no solo un número. |
| ML | 9 | Rezagos y calendario como variables; un modelo global para todo el panel. |
| Negocio | 10, 15 | Del pronóstico a la decisión: costos asimétricos, inventario. |
| Deep learning y fundacionales | 11–13 | Redes para series; modelos preentrenados que pronostican sin ajuste. |
| Jerárquicos | 14 | Pronósticos coherentes entre niveles de agregación. |

El hilo común es el tema 1.4: cada familia de modelos aproxima la distribución condicional del futuro dado el pasado, y la elección entre media, mediana o cuantil depende del costo de equivocarse.

El laboratorio de esta semana es de preparación: entorno de trabajo con `uv` (Python 3.13) y agentes.

## Para pensar

- Si mezclas al azar el orden de las filas de la serie de temperatura, ¿qué cambia en la figura de la sección 1.4.5? ¿Qué se conserva?
- ¿Por qué la amplitud estacional de los pasajeros aéreos crece con el nivel?
- Piensa en una serie de tu trabajo. ¿Qué es $\omega$? ¿Tiene sentido imaginar "otra realización"?
- ¿Te parece ergódica la temperatura mínima de Melbourne? ¿Y el CO₂ per cápita de México? ¿Qué tendría que pasar para que no lo fueran?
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

Fuentes: pasajeros aéreos, temperatura mínima de Melbourne y manchas solares del repositorio público [jbrownlee/Datasets](https://github.com/jbrownlee/Datasets); CO₂ per cápita y población de [Our World in Data](https://github.com/owid/co2-data). Ambas se descargan de un commit fijo. Las figuras de procesos y de correlación son simulaciones con semilla fija.
