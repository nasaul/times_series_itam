---
title: "2. Autocorrelación"
weight: 2
outputs: [html, slides]
---

[Abrir la presentación →](slides.html)

**Al terminar:** calculas e interpretas la función de autocorrelación (ACF) y la de autocorrelación parcial (PACF) de una serie; demuestras sus propiedades; sabes de dónde salen las bandas $\pm 1.96/\sqrt{T}$ y qué sesgo tiene la ACF muestral; derivas los momentos de la caminata aleatoria y explicas por qué no es estacionaria y qué hace la primera diferencia; evitas correlaciones espurias; eliges pocos rezagos con una razón para cada uno; y reconoces en un correlograma los patrones de tendencia, estacionalidad y dependencia de corto plazo.

Estas notas acompañan a la presentación y desarrollan cada resultado paso a paso: las diapositivas muestran el enunciado y la figura; aquí está la derivación completa. Usamos sin repetir lo de la semana 1: momentos de un proceso (§1.5), estacionariedad débil (§1.6.2), ruido blanco y diferencias de martingala (§1.6.3), la varianza de una suma (§1.4.2), la matriz de covarianzas semidefinida positiva (§1.4.3) y la proyección lineal (§1.4.8).

**Qué se demuestra y qué no.** Cada resultado dice sus hipótesis. Lo que se puede probar con las semanas 1 y 2 se prueba completo ($\blacksquare$ marca el final). Lo que necesita teoría más avanzada aparece como **teorema citado**, con sus hipótesis y una referencia. Los argumentos que solo dan una idea del tamaño de las cosas están marcados como **heurística**.

**La pregunta de la semana: ¿qué valores del pasado ayudan a explicar el de hoy?** Cada tema resuelve un problema que deja abierto el anterior:

1. **¿Cuánto se parece hoy a hace $h$ días?** La ACF lo mide, rezago por rezago (tema 2.1). Pero supone que la serie es estacionaria.
2. **¿Y si no lo es?** La ACF muestral engaña; la caminata aleatoria es el caso principal, y diferenciar lo arregla (tema 2.2). Pero aun con series estacionarias, la ACF mezcla lo directo con lo heredado.
3. **¿Qué rezagos importan por sí mismos?** La PACF quita lo que ya explican los intermedios (tema 2.3). Pero las series reales mezclan tendencia, estacionalidad y corto plazo.
4. **¿Qué hago frente a una serie nueva?** Leer ambas funciones y elegir pocos rezagos, con una razón para cada uno (tema 2.4).

Tres palabras que conviene no confundir. Un **rezago** es un valor pasado: $Y_{t-h}$ es el rezago $h$ de $Y_t$. Una **diferencia** es una operación, restar un rezago: $Y_t - Y_{t-h}$. El **drift** es una constante de un proceso particular, la caminata aleatoria: lo que sube en promedio por paso (§2.2.2).

## Tema 2.1 Autocovarianza y autocorrelación

En la semana 1 definimos la función de autocovarianza $\gamma(s, t) = \operatorname{Cov}(Y_s, Y_t)$ de cualquier proceso, y vimos que bajo estacionariedad débil solo depende de la distancia $h = |s - t|$. Esta semana la estudiamos como objeto principal: es el resumen de la dependencia temporal que usaremos para todo lo que sigue.

### 2.1.1 Mirar la dependencia: pares rezagados

Antes de las fórmulas, una forma de ver la dependencia. Para un rezago $h$ formamos los pares $(y_{t-h}, y_t)$, $t = h + 1, \dots, T$, y los dibujamos como nube. Si la serie fuera i.i.d., ninguna nube tendría inclinación (salvo la que produce el azar); si hay dependencia lineal, la nube se inclina.

![Pares (y_{t-h}, y_t) en la temperatura de Melbourne](rezagos.png)

En la temperatura mínima diaria de Melbourne (3650 observaciones, 1981–1990), la nube de $h = 1$ está muy inclinada (correlación $0.77$): un día frío suele seguir a otro día frío. A una semana sigue inclinada ($0.58$), a un trimestre es redonda ($-0.01$), a medio año se inclina al revés ($-0.51$: seis meses después de un día frío suele hacer calor) y a un año vuelve a ser positiva ($0.53$). Cada nube se resume en un número, su correlación. La ACF hace eso con todos los rezagos; §2.1.4 precisa en qué se distingue la barra de un correlograma de la correlación de su nube.

Los 3650 datos cubren 3652 días: faltan el 31 de diciembre de 1984 y el de 1988, los huecos que vimos en la semana 1 (§1.7.1). Aquí contamos rezagos en observaciones, no en fechas, y no estorban: como faltan justo en los dos años bisiestos, cada año tiene 365 observaciones y el rezago $365$ compara la misma fecha o, si uno de los dos años es bisiesto, a lo más una a un día de distancia. En general sí hay que rellenar los huecos antes de calcular rezagos.

### 2.1.2 Definición

{{< callout type="info" >}}
**Autocovarianza y autocorrelación.** Si $\{Y_t\}$ es débilmente estacionario con media $\mu$, su **función de autocovarianza** es
$$
\gamma(h) = \operatorname{Cov}(Y_{t+h}, Y_t) = \mathbb{E}\big[(Y_{t+h} - \mu)(Y_t - \mu)\big], \qquad h \in \mathbb{Z},
$$
y su **función de autocorrelación** (ACF) es
$$
\rho(h) = \frac{\gamma(h)}{\gamma(0)} = \operatorname{Corr}(Y_{t+h}, Y_t).
$$
{{< /callout >}}

Dos comentarios sobre la definición.

1. **No depende de $t$.** Es exactamente lo que pide la estacionariedad débil (§1.6.2): $\operatorname{Cov}(Y_s, Y_t)$ depende solo de $s - t$. Sin estacionariedad, $\operatorname{Cov}(Y_{t+h}, Y_t)$ es una función de dos argumentos y "la ACF" no está definida; en §2.2.1 vemos qué sale mal si se calcula de todos modos.
2. **$\rho(h)$ es una correlación de verdad.** Como $\operatorname{Var}(Y_{t+h}) = \operatorname{Var}(Y_t) = \gamma(0)$,
$$
\operatorname{Corr}(Y_{t+h}, Y_t) = \frac{\gamma(h)}{\sqrt{\operatorname{Var}(Y_{t+h})\operatorname{Var}(Y_t)}} = \frac{\gamma(h)}{\sqrt{\gamma(0)\,\gamma(0)}} = \frac{\gamma(h)}{\gamma(0)}.
$$
Es el $\rho(s, t)$ de §1.5 con $s = t + h$.

**Ejemplos.**

- *Ruido blanco* con varianza $\sigma^2$ (§1.6.3): $\gamma(0) = \sigma^2$ y $\gamma(h) = 0$ si $h \neq 0$, así que $\rho(0) = 1$ y $\rho(h) = 0$ para $h \neq 0$. Es la ACF de "nada que predecir linealmente".
- *Cada valor depende del anterior.* Sea $\varepsilon_t$ ruido blanco con varianza $\sigma^2$ y
$$
Y_t = \phi\, Y_{t-1} + \varepsilon_t, \qquad |\phi| < 1,
$$
donde $\varepsilon_t$ no está correlacionado con los valores pasados $Y_{t-1}, Y_{t-2}, \dots$ (el choque de hoy es nuevo). Es el proceso que usamos en la semana 1 para ilustrar la ergodicidad. Abajo probamos que existe una versión débilmente estacionaria con media cero; supongámosla por ahora. Para $h \ge 1$, por bilinealidad,
$$
\begin{aligned}
\gamma(h) &= \operatorname{Cov}(Y_t, Y_{t-h}) = \operatorname{Cov}(\phi Y_{t-1} + \varepsilon_t, Y_{t-h}) \\
&= \phi\, \operatorname{Cov}(Y_{t-1}, Y_{t-h}) + \underbrace{\operatorname{Cov}(\varepsilon_t, Y_{t-h})}_{0} = \phi\, \gamma(h-1).
\end{aligned}
$$
Repitiendo, $\gamma(h) = \phi^h \gamma(0)$. Para $\gamma(0)$, la varianza de una suma de dos términos no correlacionados da $\gamma(0) = \phi^2 \gamma(0) + \sigma^2$, de donde $\gamma(0) = \sigma^2/(1 - \phi^2)$, que es positiva solo si $|\phi| < 1$. Por la simetría que probamos en §2.1.3, $\gamma(-h) = \gamma(h)$; en resumen,
$$
\rho(h) = \phi^{|h|}.
$$
Con $\phi = 0.8$ la ACF decae geométricamente; con $\phi = -0.8$ alterna de signo: cada valor tiende a estar del lado opuesto de la media que el anterior, y la realización zigzaguea.

![ACF teórica de dos procesos donde cada valor depende del anterior](acf_teorica.png)

**La versión estacionaria existe.** La ecuación $Y_t = \phi Y_{t-1} + \varepsilon_t$ no basta para definir el proceso: hay que decir cómo empieza. La cuenta anterior indica qué varianza debe tener el arranque.

**Proposición.** Sean $|\phi| < 1$, $\{\varepsilon_t\}_{t \ge 1}$ ruido blanco con varianza $\sigma^2 > 0$ y $Y_0$ una variable con media $0$ y varianza $v = \sigma^2/(1 - \phi^2)$, no correlacionada con ningún $\varepsilon_t$. Definamos $Y_t = \phi Y_{t-1} + \varepsilon_t$ para $t \ge 1$. Entonces, para todo $t \ge 0$ y $h \ge 0$,
$$
\mathbb{E}[Y_t] = 0, \qquad \operatorname{Cov}(Y_{t+h}, Y_t) = \phi^h\, v,
$$
y $\varepsilon_t$ no está correlacionado con $Y_0, \dots, Y_{t-1}$. Es decir, $\{Y_t\}_{t \ge 0}$ es débilmente estacionario.

*Demostración.* Sustituyendo hacia atrás,
$$
Y_t = \phi^t Y_0 + \sum_{j=0}^{t-1} \phi^j \varepsilon_{t-j} .
$$

1. *El choque es nuevo.* $Y_s$ con $s < t$ es combinación lineal de $Y_0, \varepsilon_1, \dots, \varepsilon_s$, y $\varepsilon_t$ no está correlacionado con ninguno. Por bilinealidad, $\operatorname{Cov}(\varepsilon_t, Y_s) = 0$.
2. *Media.* Es combinación lineal de variables con media cero.
3. *Varianza.* Por inducción: $\operatorname{Var}(Y_0) = v$ y, si $\operatorname{Var}(Y_{t-1}) = v$, por el paso 1 las varianzas se suman: $\operatorname{Var}(Y_t) = \phi^2 v + \sigma^2 = \frac{\phi^2\sigma^2 + (1 - \phi^2)\sigma^2}{1 - \phi^2} = v$.
4. *Covarianzas.* Para $h \ge 1$, por el paso 1, $\operatorname{Cov}(Y_{t+h}, Y_t) = \phi \operatorname{Cov}(Y_{t+h-1}, Y_t) + 0$; repitiendo $h$ veces, $\phi^h \operatorname{Var}(Y_t) = \phi^h v$. $\blacksquare$

*¿Y con $t \in \mathbb{Z}$?* Las medias y covarianzas de $(Y_t, \dots, Y_{t+n})$ no dependen de dónde empieza la ventana, y todo lo que calculamos esta semana (ACF, proyecciones, PACF) usa solo ventanas finitas; por eso la construcción con $t \ge 0$ es suficiente. También existe un proceso sin inicio, $Y_t = \sum_{j=0}^{\infty} \phi^j \varepsilon_{t-j}$, donde la suma infinita es un límite en media cuadrática: el error de cortarla en $n$ términos tiene varianza $\sigma^2 \sum_{j \ge n} \phi^{2j} = \sigma^2 \phi^{2n}/(1 - \phi^2) \to 0$. Que ese límite exista es un resultado citado (Brockwell y Davis, 1991, cap. 2), y es la **única** solución débilmente estacionaria: si $D_t$ es la diferencia de dos, $D_t = \phi D_{t-1} = \phi^n D_{t-n}$ para todo $n$, así que $\mathbb{E}[D_t^2] = \phi^{2n}\,\mathbb{E}[D_{t-n}^2] \to 0$, porque $\mathbb{E}[D_{t-n}^2]$ está acotada.

*¿Y si empieza en otro lado?* Si $Y_0 = y_0$ es una constante, $\mathbb{E}[Y_t] = \phi^t y_0$ y $\operatorname{Var}(Y_t) = \sigma^2 \sum_{j=0}^{t-1}\phi^{2j} = v\,(1 - \phi^{2t})$: no es estacionario, pero se acerca a la versión estacionaria a velocidad geométrica. Por eso las simulaciones descartan los primeros valores.

### 2.1.3 Propiedades

**Teorema.** Si $\gamma$ es la autocovarianza de un proceso débilmente estacionario, entonces

1. $\gamma(0) = \operatorname{Var}(Y_t) \ge 0$;
2. **simetría:** $\gamma(-h) = \gamma(h)$ para todo $h$;
3. **cota:** $|\gamma(h)| \le \gamma(0)$, es decir, $|\rho(h)| \le 1$;
4. **semidefinida positiva:** para todo $n \ge 1$, todos los instantes $t_1, \dots, t_n$ y todo $\mathbf{a} \in \mathbb{R}^n$,
$$
\sum_{i=1}^n \sum_{j=1}^n a_i\, a_j\, \gamma(t_i - t_j) \ge 0.
$$

*Demostración.*

1. Por definición, $\gamma(0) = \operatorname{Cov}(Y_t, Y_t) = \operatorname{Var}(Y_t)$, que es la esperanza de un cuadrado.
2. Por estacionariedad, $\gamma(-h) = \operatorname{Cov}(Y_{t-h}, Y_t)$ no depende de $t$; evaluándola en $t + h$ en lugar de $t$, $\gamma(-h) = \operatorname{Cov}(Y_t, Y_{t+h})$, y como la covarianza es simétrica, $\operatorname{Cov}(Y_t, Y_{t+h}) = \operatorname{Cov}(Y_{t+h}, Y_t) = \gamma(h)$.
3. Por Cauchy–Schwarz (§1.4.2), $|\operatorname{Cov}(Y_{t+h}, Y_t)| \le \sqrt{\operatorname{Var}(Y_{t+h})\operatorname{Var}(Y_t)} = \sqrt{\gamma(0)\gamma(0)} = \gamma(0)$. Dividiendo entre $\gamma(0)$ (la ACF solo está definida si $\gamma(0) > 0$; si $\gamma(0) = 0$ el proceso es constante), $|\rho(h)| \le 1$.
4. Sea $\mathbf{Y} = (Y_{t_1}, \dots, Y_{t_n})^\top$. Su matriz de covarianzas tiene entradas $\Sigma_{ij} = \operatorname{Cov}(Y_{t_i}, Y_{t_j}) = \gamma(t_i - t_j)$. Por §1.4.3, $\operatorname{Var}(\mathbf{a}^\top \mathbf{Y}) = \mathbf{a}^\top \boldsymbol{\Sigma}\, \mathbf{a} = \sum_i \sum_j a_i a_j \gamma(t_i - t_j)$, y una varianza no puede ser negativa. $\blacksquare$

Con instantes consecutivos $t_i = i$, la matriz $\boldsymbol{\Gamma}_n = [\gamma(i - j)]_{i,j=1}^n$ tiene la misma entrada a lo largo de cada diagonal (es **de Toeplitz**): la diagonal principal es $\gamma(0)$, las dos siguientes $\gamma(1)$, etc. La propiedad 4 dice que todas estas matrices son semidefinidas positivas.

**La propiedad 4 no es redundante.** Una sucesión con $\rho(0) = 1$ y $|\rho(h)| \le 1$ no tiene por qué ser una ACF. Tomemos
$$
\rho(0) = 1, \qquad \rho(\pm 1) = r, \qquad \rho(h) = 0 \ \text{ si } |h| \ge 2,
$$
y el vector alternante $a_t = (-1)^t$, $t = 1, \dots, n$. En la doble suma solo sobreviven los términos con $|i - j| \le 1$: los $n$ de la diagonal, con $a_i^2 = 1$, y los $2(n - 1)$ pares de vecinos, con $a_i a_{i+1} = -1$. Entonces, si $\rho$ fuera una ACF (con $\gamma(0) = 1$),
$$
\operatorname{Var}\Big(\sum_{t=1}^n (-1)^t Y_t\Big) = n - 2(n - 1)\, r .
$$
Esto es negativo en cuanto $r > \frac{n}{2(n-1)}$. Como $\frac{n}{2(n-1)}$ baja hacia $\frac12$ al crecer $n$, para cada $r > \frac12$ hay un $n$ que da una varianza negativa. Para $r < -\frac12$ se usa $a_t = 1$, que da $n + 2(n-1)r$. Así que, con esta forma, $|r| \le 1/2$ es **necesario**. También es suficiente: en §2.3.5 construimos un proceso con cualquier $|r| \le 1/2$. Una "ACF" con $\rho(1) = 0.8$ y nada más es imposible aunque cumpla $|\rho| \le 1$.

![Varianzas negativas: una sucesión que no es ACF](semidefinida.png)

En la figura, a la izquierda la varianza por unidad, $1 - 2\frac{n-1}{n} r$: con $r = 0.8$ se vuelve negativa desde $n = 3$; con $r = 0.5$ se acerca a cero sin cruzarlo. A la derecha, los eigenvalores de la matriz $12 \times 12$ $[\rho(i-j)]$: con $r = 0.8$ hay eigenvalores negativos, que es otra forma de decir que existe un $\mathbf{a}$ con $\mathbf{a}^\top \boldsymbol{\Gamma}\, \mathbf{a} < 0$ (basta tomar como $\mathbf{a}$ el eigenvector).

*Un atajo para matrices chicas.* El determinante es el producto de los eigenvalores. Si $\det[\rho(i-j)] < 0$, algún eigenvalor es negativo y la sucesión no es una ACF. Al revés no: un determinante positivo puede venir de dos eigenvalores negativos.

El recíproco también es cierto.

**Teorema (citado).** Una función $\gamma: \mathbb{Z} \to \mathbb{R}$ es la autocovarianza de algún proceso débilmente estacionario **si y solo si** es simétrica y semidefinida positiva. En ese caso, el proceso se puede elegir gaussiano.

La ida es el teorema de arriba. La vuelta está en Brockwell y Davis (1991, teorema 1.5.1). La idea: por ser $\gamma$ semidefinida positiva, para cada conjunto finito de instantes existe una normal con covarianzas $\gamma(t_i - t_j)$; esas distribuciones son consistentes entre sí (§1.3.2), y el **teorema de extensión de Kolmogorov**, que es la parte que no probamos, garantiza que existe un proceso que las tiene todas a la vez.

### 2.1.4 La ACF muestral

Con una sola realización $y_1, \dots, y_T$ estimamos $\gamma$ y $\rho$ con promedios temporales. Para decir en qué sentido una estimación "se acerca" a algo cuando $T$ crece necesitamos vocabulario preciso, que usaremos en el resto de la semana.

{{< callout type="info" >}}
**Convergencia: lo mínimo.** Sean $X_1, X_2, \dots$ variables aleatorias, indexadas por el tamaño de muestra $T$.

- **En probabilidad:** $X_T \to c$ si $\mathbb{P}(|X_T - c| > \eta) \to 0$ para todo $\eta > 0$. Por la desigualdad de Markov, $\mathbb{P}(|X_T| > \eta) \le \mathbb{E}|X_T|/\eta$ y $\mathbb{P}(|X_T| > \eta) \le \mathbb{E}[X_T^2]/\eta^2$; así que basta con que $\mathbb{E}|X_T| \to 0$ o $\mathbb{E}[X_T^2] \to 0$ para que $X_T \to 0$ en probabilidad.
- **En distribución:** $X_T \to X$ si $\mathbb{P}(X_T \le x) \to \mathbb{P}(X \le x)$ en todo $x$ donde el límite es continuo. Para vectores, lo mismo con la función de distribución conjunta. Dice que la **forma** del histograma de $X_T$ se acerca a la de $X$; no dice nada, por sí sola, sobre la media ni la varianza de $X_T$.
- **Tamaños.** $a_T = O(r_T)$ significa $|a_T| \le C\, r_T$ para una constante $C$. $X_T = O_p(r_T)$ es la versión aleatoria: para cada $\eta > 0$ hay un $K$ con $\mathbb{P}(|X_T| > K\, r_T) \le \eta$ para todo $T$. Por Markov, basta con $\mathbb{E}|X_T| \le C\, r_T$ o $\mathbb{E}[X_T^2] \le C\, r_T^2$. Si $r_T \to 0$, implica convergencia a cero en probabilidad.

Usaremos cuatro teoremas citados (Brockwell y Davis, 1991, cap. 6). **Ley de los grandes números:** el promedio de variables i.i.d. con media finita converge a esa media en probabilidad. **Teorema central del límite:** si además tienen varianza finita $\sigma^2$, $\sqrt{T}\,(\bar X_T - \mu) \to \mathcal{N}(0, \sigma^2)$ en distribución, donde $\bar X_T$ es el promedio y $\mu$ la media. **Funciones continuas:** si $X_T \to X$ (en probabilidad o en distribución) y $g$ es continua, $g(X_T) \to g(X)$. **Slutsky:** si $X_T \to X$ en distribución, $A_T \to a$ y $B_T \to 0$ en probabilidad, entonces $A_T X_T + B_T \to a\,X$ en distribución. Los dos últimos valen igual si $X_T$ y $B_T$ son vectores y $A_T$ es una matriz.
{{< /callout >}}

En §1.6.4 definimos la ergodicidad para la media; aquí necesitamos la misma idea para las covarianzas: que, para cada $h$ fijo, $\hat\gamma(h) \to \gamma(h)$ en probabilidad cuando $T \to \infty$. Lo tomamos como **supuesto** sobre el proceso. Con $\bar y = \frac{1}{T}\sum_{t=1}^T y_t$,

$$
\hat\gamma(h) = \frac{1}{T} \sum_{t=1}^{T-h} (y_{t+h} - \bar y)(y_t - \bar y), \qquad \hat\rho(h) = \frac{\hat\gamma(h)}{\hat\gamma(0)}, \qquad 0 \le h < T,
$$

$\hat\gamma(-h) = \hat\gamma(h)$ y $\hat\gamma(h) = 0$ si $|h| \ge T$, donde no hay pares que promediar. La gráfica de $\hat\rho(h)$ contra $h$ se llama **correlograma**.

![El correlograma de Melbourne junta todas las nubes](correlograma.png)

**La barra y la nube.** Cada barra resume una nube de pares rezagados de §2.1.1 (los puntos rojos son las cinco que dibujamos), pero no es exactamente su correlación. En Melbourne, la nube de $h = 365$ tiene correlación $0.53$ y la barra mide $0.48$; en $h = 182$ son $-0.51$ y $-0.48$. La relación exacta es la siguiente. Sean $r_h$ la correlación muestral de la nube, $\bar y_+, s_+$ la media y la desviación estándar de $y_{h+1}, \dots, y_T$, y $\bar y_-, s_-$ las de $y_1, \dots, y_{T-h}$ (todas con divisor $T - h$). Escribiendo $y_{t+h} - \bar y = (y_{t+h} - \bar y_+) + (\bar y_+ - \bar y)$, y lo mismo con $y_t$, los términos cruzados suman cero y
$$
\hat\rho(h) = \frac{T - h}{T} \cdot \frac{r_h\, s_+ s_- + (\bar y_+ - \bar y)(\bar y_- - \bar y)}{\hat\gamma(0)} .
$$
La nube usa las medias y desviaciones de sus propios puntos; la barra usa una sola media $\bar y$ y una sola varianza $\hat\gamma(0)$ para todos los rezagos, y divide entre $T$. Si la serie es estacionaria, $\bar y_\pm \approx \bar y$ y $s_+ s_- \approx \hat\gamma(0)$ (las diferencias tienden a cero en probabilidad para $h$ fijo bajo el supuesto de ergodicidad), y queda
$$
\hat\rho(h) \approx \frac{T - h}{T}\; r_h .
$$
Con $T = 3650$: $\frac{3285}{3650} \cdot 0.53 = 0.48$ y $\frac{3468}{3650}\cdot(-0.51) = -0.48$. En rezagos cortos la barra y la nube casi coinciden. En Melbourne, la ACF muestral dibuja una onda con periodo de un año; la sección 2.4 explica por qué.

**¿Por qué dividir entre $T$ y no entre $T - h$?** La suma tiene $T - h$ términos, así que dividir entre $T - h$ parecería más natural. Dividimos entre $T$ porque así **la ACF muestral hereda la propiedad 4**: para todo $n$, la matriz $\hat{\boldsymbol{\Gamma}}_n = [\hat\gamma(i - j)]_{i,j=1}^n$ es semidefinida positiva.

*Demostración.* Sea $d_t = y_t - \bar y$ para $t = 1, \dots, T$ y $d_t = 0$ fuera de ese rango. Entonces, para cualquier $h$, $\hat\gamma(h) = \frac{1}{T}\sum_{t \in \mathbb{Z}} d_{t+h}\, d_t$, porque los términos agregados son cero. Para $\mathbf{a} \in \mathbb{R}^n$,
$$
\begin{aligned}
\sum_{i=1}^n \sum_{j=1}^n a_i a_j\, \hat\gamma(i - j) &= \frac{1}{T} \sum_{t \in \mathbb{Z}} \sum_{i=1}^n \sum_{j=1}^n a_i a_j\, d_{t+i}\, d_{t+j} \\
&= \frac{1}{T} \sum_{t \in \mathbb{Z}} \Big(\sum_{i=1}^n a_i\, d_{t+i}\Big)^2 \;\ge\; 0,
\end{aligned}
$$
donde en la primera igualdad reindexamos $\hat\gamma(i - j) = \frac1T \sum_s d_{s + i - j} d_s = \frac1T \sum_t d_{t+i} d_{t+j}$ (con $s = t + j$). $\blacksquare$

**La matriz es, de hecho, definida positiva.** Lo necesitaremos para calcular la PACF (§2.3.4).

**Proposición.** Si $y_1, \dots, y_T$ no son todos iguales, $\hat{\boldsymbol{\Gamma}}_n$ es definida positiva, y por lo tanto invertible, para **todo** $n \ge 1$.

*Demostración.* Por la cuenta anterior, basta ver que si $\mathbf{a} \ne \mathbf{0}$, alguna de las sumas $c_t = \sum_{i=1}^n a_i\, d_{t+i}$ no es cero. Sea $M$ el mayor índice con $d_M \ne 0$, que existe porque la serie no es constante, e $i^*$ el menor índice con $a_{i^*} \ne 0$. Tomemos $t = M - i^*$. En la suma $c_t$, los términos con $i < i^*$ son cero porque $a_i = 0$; los términos con $i > i^*$ también, porque $d_{t+i}$ tiene índice $M + (i - i^*) > M$. Solo queda $c_t = a_{i^*}\, d_M \ne 0$. $\blacksquare$

Con divisor $T - h$ esto falla, porque cada rezago se divide entre un número distinto. Un ejemplo con tres datos: $y = (1, 0, -1)$ tiene $\bar y = 0$; con divisor $T - h$, la varianza es $2/3$ y la autocovarianza en el rezago 2 es $(-1)(1)/1 = -1$, así que la "autocorrelación" sería $-1/(2/3) = -1.5$, fuera de $[-1, 1]$. Con divisor $T$ da $-1/2$. Además, el divisor $T$ encoge hacia cero los rezagos grandes, que promedian pocos productos y son los menos confiables. Por eso es el divisor habitual en las librerías.

*Una regla práctica, no un teorema:* no leas rezagos mayores que $T/4$. En $h = T/4$ se promedian tres cuartas partes de los productos posibles; más allá, cada barra descansa en menos datos.

**La cuenta a mano.** Tomemos $T = 6$ datos: $3, 4, 5, 6, 7, 5$.

*Paso 1: centrar.* $\bar y = 30/6 = 5$ y $d_t = y_t - \bar y$ es $(-2, -1, 0, 1, 2, 0)$.

*Paso 2: rezago 0.* $\sum_t d_t^2 = 4 + 1 + 0 + 1 + 4 + 0 = 10$, así que $\hat\gamma(0) = 10/6$. El factor $1/T$ se cancela en $\hat\rho(h)$, y basta dividir entre 10.

*Paso 3: multiplicar la serie por ella misma recorrida $h$ lugares y sumar.*
$$
\begin{aligned}
h = 1:&\quad (-1)(-2) + (0)(-1) + (1)(0) + (2)(1) + (0)(2) = 4 &&\hat\rho(1) = 0.4 \\
h = 2:&\quad (0)(-2) + (1)(-1) + (2)(0) + (0)(1) = -1 &&\hat\rho(2) = -0.1 \\
h = 3:&\quad (1)(-2) + (2)(-1) + (0)(0) = -4 &&\hat\rho(3) = -0.4 \\
h = 4:&\quad (2)(-2) + (0)(-1) = -4 &&\hat\rho(4) = -0.4 \\
h = 5:&\quad (0)(-2) = 0 &&\hat\rho(5) = 0
\end{aligned}
$$

![La serie, los productos a un rezago y el correlograma](acf_mano.png)

*Una comprobación.* Las cinco autocorrelaciones suman $0.4 - 0.1 - 0.4 - 0.4 + 0 = -\frac12$. No es casualidad: como $\sum_t d_t = 0$,
$$
0 = \Big(\sum_{t=1}^T d_t\Big)^2 = \sum_{t=1}^T d_t^2 + 2\sum_{h=1}^{T-1}\sum_{t=1}^{T-h} d_{t+h}\, d_t ,
$$
y dividiendo entre $\sum_t d_t^2$ queda $\sum_{h=1}^{T-1}\hat\rho(h) = -\frac12$ para **cualquier** serie no constante. Sirve para revisar la aritmética y deja una lección: el correlograma completo siempre tiene barras negativas, aunque la verdadera ACF sea positiva. Es otra cara del sesgo que sigue.

La banda que veremos en §2.1.6 sería $\pm 1.96/\sqrt{6} \approx \pm 0.80$, y ninguna barra la rebasa. (Es solo ilustrativo: la banda es una aproximación para $T$ grande, y seis datos no lo son.)

### 2.1.5 El sesgo de la ACF muestral

$\hat\gamma(h)$ y $\hat\rho(h)$ son estimadores sesgados por dos razones. El divisor $T$, con solo $T - h$ términos, multiplica por $\frac{T-h}{T}$: encoge **hacia cero**, sea cual sea el signo. Usar $\bar y$ en lugar de $\mu$ resta una cantidad positiva: empuja **hacia abajo**. Primero, una identidad que separa los dos efectos.

**La identidad.** Restar una constante a toda la serie no cambia $\hat\gamma$, así que tomamos $\mu = 0$. Sea $R_h = \sum_{t=1}^{h} Y_t + \sum_{t=T-h+1}^{T} Y_t$, la suma de los primeros $h$ valores más la de los últimos $h$. Como $\sum_{t=1}^{T-h} Y_t + \sum_{t=1}^{T-h} Y_{t+h} = 2T\bar Y - R_h$,
$$
\begin{aligned}
T\,\hat\gamma(h) &= \sum_{t=1}^{T-h} Y_{t+h} Y_t - \bar Y\,(2T\bar Y - R_h) + (T - h)\,\bar Y^2 \\
&= \sum_{t=1}^{T-h} Y_{t+h} Y_t - (T + h)\,\bar Y^2 + \bar Y R_h .
\end{aligned}
$$

**Proposición (sesgo de $\hat\gamma$).** Sea $\{Y_t\}$ débilmente estacionario con $G = \sum_{h=-\infty}^{\infty} |\gamma(h)| < \infty$. Para $0 \le h < T$,
$$
\mathbb{E}[\hat\gamma(h)] = \frac{T - h}{T}\Big(\gamma(h) - \operatorname{Var}(\bar Y)\Big) + e_h, \qquad |e_h| \le \frac{4hG}{T^2} .
$$

*Demostración.* Tomando esperanzas en la identidad y dividiendo entre $T$,
$$
\mathbb{E}[\hat\gamma(h)] = \frac{T-h}{T}\,\gamma(h) - \frac{T + h}{T}\operatorname{Var}(\bar Y) + \frac{1}{T}\operatorname{Cov}(\bar Y, R_h) .
$$
Restando el término principal, $e_h = -\frac{2h}{T}\operatorname{Var}(\bar Y) + \frac1T \operatorname{Cov}(\bar Y, R_h)$. Para acotarlo, $|\operatorname{Cov}(Y_s, \bar Y)| \le \frac1T \sum_{u=1}^T |\gamma(s - u)| \le \frac{G}{T}$. Promediando sobre $s$, $\operatorname{Var}(\bar Y) \le G/T$; y como $R_h$ tiene $2h$ sumandos, $|\operatorname{Cov}(\bar Y, R_h)| \le 2hG/T$. Luego $|e_h| \le \frac{2hG}{T^2} + \frac{2hG}{T^2}$. $\blacksquare$

Consecuencia: para $h$ fijo, el sesgo de $\hat\gamma(h)$ es $O(1/T)$ y desaparece con series largas. Pero $\operatorname{Var}(\bar Y)$ crece con la dependencia (§1.6.5: con $\gamma(h) = 0.8^{h}$ y $T = 100$ es casi nueve veces la del caso independiente), así que el sesgo es más grande justo cuando la dependencia es fuerte.

**Ruido blanco: el resto es cero.** Si las $Y_t$ no están correlacionadas y tienen varianza $\sigma^2$, $\operatorname{Var}(\bar Y) = \sigma^2/T$ y $\operatorname{Cov}(\bar Y, R_h) = 2h\sigma^2/T$, así que $e_h = 0$. Para $h \ge 1$ y para $h = 0$,
$$
\begin{aligned}
\mathbb{E}[\hat\gamma(h)] &= -\frac{(T - h)\,\sigma^2}{T^2}, \qquad \mathbb{E}[\hat\gamma(0)] = \frac{(T - 1)\,\sigma^2}{T}, \\
\frac{\mathbb{E}[\hat\gamma(h)]}{\mathbb{E}[\hat\gamma(0)]} &= -\frac{T - h}{T(T - 1)} .
\end{aligned}
$$
La razón intuitiva es que $\bar Y$ "absorbe" parte de cada observación: si $Y_t$ salió alto, $\bar Y$ sube un poco y las demás desviaciones $Y_s - \bar Y$ bajan.

En general, la esperanza de un cociente no es el cociente de las esperanzas. Pero en el caso normal sí coinciden aquí, por un hecho que volveremos a usar en §2.1.7.

**Lema (dirección y longitud).** Sea $\mathbf{W} \sim \mathcal{N}(\mathbf{0}, \sigma^2 \mathbf{I}_n)$ con $n \ge 2$. La longitud $\lVert\mathbf{W}\rVert$ y la dirección $\mathbf{W}/\lVert\mathbf{W}\rVert$ son independientes.

*Demostración.* La densidad de $\mathbf{W}$ es $g(\lVert\mathbf{w}\rVert)$, con $g(r) = (2\pi\sigma^2)^{-n/2} e^{-r^2/(2\sigma^2)}$: solo depende de la longitud. En coordenadas polares, $\mathbf{w} = r\,\mathbf{u}$ con $r > 0$ y $\mathbf{u}$ en la esfera unitaria, el elemento de volumen es $r^{n-1}\, dr\, dS(\mathbf{u})$. Entonces, para todo $c > 0$ y todo conjunto $A$ de direcciones,
$$
\mathbb{P}\big(\lVert\mathbf{W}\rVert \le c,\ \mathbf{W}/\lVert\mathbf{W}\rVert \in A\big) = \Big(\int_0^c g(r)\, r^{n-1}\, dr\Big)\Big(\int_A dS(\mathbf{u})\Big),
$$
un producto $F(c)\,G(A)$. Para ver que los factores son las dos probabilidades, sean $F_\infty$ el límite de $F(c)$ cuando $c \to \infty$ y $G_{\text{tot}}$ el valor de $G$ en la esfera completa. Con $A$ la esfera completa, $\mathbb{P}(\lVert\mathbf{W}\rVert \le c) = F(c)\,G_{\text{tot}}$; con $c \to \infty$, $\mathbb{P}(\mathbf{W}/\lVert\mathbf{W}\rVert \in A) = F_\infty\,G(A)$; con las dos cosas, $F_\infty\,G_{\text{tot}} = 1$. El producto de las dos probabilidades es entonces $F(c)\,G(A)$, la probabilidad conjunta. $\blacksquare$

**Proposición.** Si $Y_1, \dots, Y_T$ son i.i.d. $\mathcal{N}(\mu, \sigma^2)$ y $T \ge 3$, para $1 \le h < T$
$$
\mathbb{E}[\hat\rho(h)] = -\frac{T - h}{T(T - 1)} \quad \text{exactamente.}
$$

*Demostración.* Sea $B$ una matriz $T \times (T-1)$ cuyas columnas son una base ortonormal de los vectores que suman cero. Entonces $B^\top B = \mathbf{I}_{T-1}$, $B^\top \mathbf{1} = \mathbf{0}$ y $B B^\top$ es la matriz que centra, así que el vector de desviaciones es $\mathbf{d} = B\mathbf{W}$ con $\mathbf{W} = B^\top\mathbf{Y} \sim \mathcal{N}(\mathbf{0}, \sigma^2\mathbf{I}_{T-1})$ (§1.4.4). Sean $N = \sum_{t=1}^{T-h} d_{t+h} d_t$ y $D = \sum_t d_t^2 = \lVert\mathbf{W}\rVert^2$. El cociente $\hat\rho(h) = N/D$ no cambia si se multiplica $\mathbf{W}$ por una constante positiva: es función de su dirección, y por el lema es independiente de $D$. Entonces $\mathbb{E}[N] = \mathbb{E}[\hat\rho(h)\, D] = \mathbb{E}[\hat\rho(h)]\,\mathbb{E}[D]$, y $\mathbb{E}[\hat\rho(h)]$ es el cociente de esperanzas que ya calculamos. $\blacksquare$

**Datos en orden aleatorio.** El mismo número aparece sin suponer ninguna distribución. Si tomamos $T$ datos **fijos**, no todos iguales, y los ordenamos al azar con todas las permutaciones igualmente probables, $D$ no cambia y, para $t \ne s$, el producto $d_t d_s$ tiene como esperanza el promedio sobre todos los pares:
$$
\frac{1}{T(T-1)}\sum_{i \ne j} d_i\, d_j = \frac{1}{T(T-1)}\Big[\Big(\sum_i d_i\Big)^2 - \sum_i d_i^2\Big] = -\frac{D}{T(T-1)} .
$$
Sumando $T - h$ productos y dividiendo entre $D$, $\mathbb{E}[\hat\rho(h)] = -\frac{T-h}{T(T-1)}$. $\blacksquare$

**Con dependencia: ¿cuánto baja $\hat\rho$?** *Heurística:* aproximamos $\mathbb{E}[\hat\rho(h)]$ por el cociente de esperanzas,
$$
\frac{\mathbb{E}[\hat\gamma(h)]}{\mathbb{E}[\hat\gamma(0)]} \approx \frac{T - h}{T} \cdot \frac{\gamma(h) - \operatorname{Var}(\bar Y)}{\gamma(0) - \operatorname{Var}(\bar Y)} .
$$
Con $\phi = 0.8$, $T = 50$ y $h = 1$, $\operatorname{Var}(\bar Y) = 0.164\,\gamma(0)$ y el cociente da $0.98 \cdot \frac{0.8 - 0.164}{1 - 0.164} \approx 0.75$. En la simulación de abajo el promedio es $0.71$: la fórmula explica más de la mitad del sesgo, y el resto viene de que el numerador y el denominador varían juntos.

![Sesgo de la ACF muestral](sesgo_acf.png)

La figura usa 5000 series simuladas de largo $T = 50$. A la izquierda, ruido blanco normal: el promedio de $\hat\rho(h)$ sigue la recta $-(T - h)/(T(T-1))$. A la derecha, el proceso $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$: el promedio de $\hat\rho(1)$ es $0.71$ en lugar de $0.8$, y en rezagos grandes la ACF muestral promedio se vuelve negativa aunque la verdadera sea positiva. La banda (cuantiles 10 % y 90 %) muestra además que la variabilidad de $\hat\rho(h)$ es grande con 50 datos. En series cortas (unos pocos años de datos mensuales) el sesgo no es despreciable.

### 2.1.6 Bandas bajo ruido blanco i.i.d.

Al mirar un correlograma la primera pregunta es: ¿estas barras son distintas de cero o son ruido de muestreo? Necesitamos saber cuánto varía $\hat\rho(h)$ cuando la verdadera $\rho(h)$ es cero.

**Teorema.** Sean $Y_1, Y_2, \dots$ i.i.d. con varianza $0 < \sigma^2 < \infty$ y $H \ge 1$ fijo. Cuando $T \to \infty$,
$$
\sqrt{T}\,\big(\hat\rho(1), \dots, \hat\rho(H)\big) \;\to\; \mathcal{N}(\mathbf{0}, \mathbf{I}_H) \quad \text{en distribución.}
$$

Dos consecuencias:

- Para cada $h$ fijo, $\mathbb{P}\big(|\hat\rho(h)| \le 1.96/\sqrt{T}\big) \to 0.95$. Esas son las **bandas** que dibujan todas las librerías (la franja azul de nuestras figuras). Escribimos $\hat\rho(h) \approx \mathcal{N}(0, 1/T)$ como abreviatura de este límite.
- El límite conjunto es normal con covarianzas cero, así que sus componentes son **independientes** (§1.4.4, propiedad 2). En ese sentido, las barras de rezagos distintos son aproximadamente independientes con $T$ grande. Que las covarianzas sean cero no bastaría por sí solo.

Probamos todo salvo un paso, el teorema central del límite, que citamos. Podemos suponer $\mu = 0$, porque $\hat\rho$ no cambia al restar una constante. Sea $S_h = \frac{1}{T}\sum_{t=1}^{T-h} Y_{t+h} Y_t$.

*Paso 1: media, varianza y covarianzas exactas de $S_h$, con $h \ge 1$.*

- *Media:* $\mathbb{E}[Y_{t+h} Y_t] = \mathbb{E}[Y_{t+h}]\,\mathbb{E}[Y_t] = 0$ por independencia, así que $\mathbb{E}[S_h] = 0$.
- *Varianza:* $\operatorname{Var}(S_h) = \frac{1}{T^2}\sum_{s=1}^{T-h}\sum_{t=1}^{T-h} \mathbb{E}[Y_{s+h} Y_s Y_{t+h} Y_t]$. Si $s < t$, el índice $s$ es el menor de los cuatro y no coincide con ningún otro, así que $Y_s$ es independiente del producto de los otros tres y el término vale $\mathbb{E}[Y_s]\cdot \mathbb{E}[\cdots] = 0$; igual si $t < s$. Solo quedan los $T - h$ términos con $s = t$, cada uno igual a $\mathbb{E}[Y_{t+h}^2]\,\mathbb{E}[Y_t^2] = \sigma^4$:
$$
\operatorname{Var}(S_h) = \frac{(T - h)\,\sigma^4}{T^2}, \qquad \operatorname{Var}\Big(\frac{\sqrt{T}\, S_h}{\sigma^2}\Big) = \frac{T - h}{T} \to 1 .
$$
- *Rezagos distintos:* si $h \ne k$, $\operatorname{Cov}(S_h, S_k) = 0$. En $\mathbb{E}[Y_{s+h} Y_s Y_{t+k} Y_t]$, para que ningún índice quede solo tendrían que coincidir por pares: $s = t$ y $s + h = t + k$, que obliga a $h = k$, o $s = t + k$ y $s + h = t$, que obliga a $h = -k$. Ninguna es posible, así que siempre hay un índice que aparece una sola vez y la esperanza es cero.

*Paso 2: cambiar $\hat\rho(h)$ por $S_h/\sigma^2$ no altera el límite.* Por la identidad de §2.1.5,
$$
\sqrt{T}\,\big(\hat\gamma(h) - S_h\big) = -\frac{T + h}{\sqrt{T}}\,\bar Y^2 + \frac{\bar Y R_h}{\sqrt{T}} .
$$
El primer término tiene esperanza absoluta $\frac{T+h}{\sqrt{T}}\cdot\frac{\sigma^2}{T} \to 0$. Para el segundo, $\operatorname{Var}(R_h) \le (2h)^2\sigma^2$ y, por Cauchy–Schwarz, $\mathbb{E}|\bar Y R_h| \le \sqrt{\sigma^2/T}\cdot 2h\sigma$, que dividido entre $\sqrt{T}$ también tiende a cero. Por Markov, los dos convergen a cero en probabilidad. Además, $\hat\gamma(0) = \frac1T\sum_t Y_t^2 - \bar Y^2 \to \sigma^2$ en probabilidad, por la ley de los grandes números. Como
$$
\sqrt{T}\,\hat\rho(h) = \frac{\sigma^2}{\hat\gamma(0)}\left[\frac{\sqrt{T}\,S_h}{\sigma^2} + \frac{\sqrt{T}\,(\hat\gamma(h) - S_h)}{\sigma^2}\right],
$$
Slutsky dice que $\sqrt{T}\,\hat\rho(h)$ y $\sqrt{T}\,S_h/\sigma^2$ tienen el mismo límite en distribución, y lo mismo vale para el vector.

*Paso 3 (citado): el vector $\sqrt{T}\,(S_1, \dots, S_H)/\sigma^2$ converge en distribución a $\mathcal{N}(\mathbf{0}, \mathbf{I}_H)$.* Los productos $Y_{t+h}Y_t$ no son independientes entre sí ($Y_{t+h}Y_t$ y $Y_{t+2h}Y_{t+h}$ comparten un factor), así que no basta el teorema central del límite para variables i.i.d.; hace falta una versión para dependencia de alcance finito. El teorema completo es un caso particular de la **fórmula de Bartlett** (Brockwell y Davis, 1991, teorema 7.2.2), que da el límite de $\hat\rho$ para una clase amplia de procesos estacionarios construidos con choques i.i.d.

El paso 1 hace plausible que la varianza del límite sea 1, pero no lo prueba: la convergencia en distribución no obliga a que las varianzas converjan. Quien lo garantiza es el paso 3, el citado. La figura muestra la forma del límite.

![Bandas ±1.96/√T con 2000 series de ruido blanco i.i.d.](bandas.png)

La simulación lo confirma con 2000 series de ruido blanco i.i.d. de largo $T = 200$. A la izquierda, el correlograma de una de ellas: todo dentro de la banda salvo una barra ($h = 14$), que se sale apenas. En el centro, el histograma de $\hat\rho(1)$ en las 2000 series contra la densidad $\mathcal{N}(0, 1/T)$. A la derecha, el porcentaje de series con $\hat\rho(h)$ fuera de la banda en cada rezago: alrededor de 5 %, como dice el teorema (un poco menos en rezagos grandes, por el factor $(T - h)/T$ del paso 1).

**Tres advertencias de lectura.**

1. **Comparaciones múltiples.** Cada barra tiene 5 % de probabilidad de salirse por azar. Con 20 rezagos, la probabilidad de que **alguna** se salga tiende a $1 - 0.95^{20} \approx 0.64$ cuando $T \to \infty$, porque las componentes del límite son independientes; en la simulación, con $T = 200$, fue 57 %. Una barra suelta apenas fuera de la banda, en un rezago sin interpretación, no es evidencia de nada. Una barra muy fuera, o varias seguidas, o en un rezago con sentido (12 en datos mensuales), sí. La figura de abajo muestra una serie i.i.d. con dos barras fuera y cuántas se salen en cada una de las 2000 series; §2.1.7 resume todas las barras en una sola prueba.
2. **La banda es para i.i.d., no para cualquier ruido blanco.** Sea $\{Y_t\}$ una diferencia de martingala (§1.6.3) con varianza $\sigma^2$, cuarto momento finito, y $\mathbb{E}[Y_{t+h}^2 Y_t^2]$ que no depende de $t$. En el paso 1, los términos cruzados siguen siendo cero: si $s < t$, el índice mayor $t + h$ aparece una sola vez y, condicionando en el pasado de $t + h$, $\mathbb{E}[Y_{t+h} \mid \mathcal{I}_{t+h-1}] = 0$ los anula. Los diagonales valen $\mathbb{E}[Y_{t+h}^2 Y_t^2] = \sigma^4 + \operatorname{Cov}(Y_{t+h}^2, Y_t^2)$, así que
$$
\operatorname{Var}\Big(\frac{\sqrt{T}\,S_h}{\sigma^2}\Big) = \frac{T - h}{T}\left(1 + \frac{\operatorname{Cov}(Y_{t+h}^2, Y_t^2)}{\sigma^4}\right).
$$
La banda $\pm 1.96/\sqrt{T}$ queda demasiado angosta exactamente cuando los **cuadrados** tienen autocovarianza positiva en el rezago $h$, es decir, con rachas de volatilidad. Entonces se salen más barras de lo esperado. Lo veremos en el tipo de cambio (§2.4.6).
3. **La banda es para cada $\hat\rho(h)$ cuando la verdadera es cero.** No sirve para decir si dos barras distintas de cero son distintas entre sí.

![Barras fuera de la banda en ruido blanco i.i.d.](veinte_barras.png)

### 2.1.7 Una sola prueba para muchas barras: Ljung–Box

La primera advertencia deja un problema: si reviso $H$ barras, ¿cómo decido si **el conjunto** es compatible con el azar? La idea es sumar los cuadrados de todas y comparar el total con lo que daría una serie i.i.d.

**Paso 1: estandarizar y sumar.** La suma de los cuadrados de $H$ normales estándar independientes tiene, por definición, distribución **ji-cuadrada con $H$ grados de libertad**, $\chi^2_H$, que tiene media $H$. Por el teorema de §2.1.6, si la serie es i.i.d. con varianza finita, $\sqrt{T}\,(\hat\rho(1), \dots, \hat\rho(H))$ converge en distribución a un vector de $H$ normales estándar independientes. La suma de cuadrados es una función continua, así que
$$
Q_{BP} = \sum_{h=1}^H \big(\sqrt{T}\,\hat\rho(h)\big)^2 = T\sum_{h=1}^H \hat\rho(h)^2 \;\to\; \chi^2_H
$$
en distribución, con $H$ fijo y $T \to \infty$. Es el estadístico de Box–Pierce.

**Paso 2: una varianza más precisa.** Con $T$ moderado, $1/T$ exagera la varianza de $\hat\rho(h)$, sobre todo en rezagos grandes. En un caso ideal se puede calcular exactamente.

**Proposición.** Si $Y_1, \dots, Y_T$ son i.i.d. $\mathcal{N}(0, \sigma^2)$, con media **conocida** e igual a cero, y $\tilde\rho(h) = \sum_{t=1}^{T-h} Y_{t+h} Y_t \big/ \sum_{t=1}^T Y_t^2$ con $1 \le h < T$, entonces $\mathbb{E}[\tilde\rho(h)] = 0$ y
$$
\operatorname{Var}(\tilde\rho(h)) = \frac{T - h}{T(T + 2)} .
$$

*Demostración.* Sean $N_h$ el numerador y $D$ el denominador.

- *Numerador.* Por el paso 1 de §2.1.6, $\mathbb{E}[N_h] = 0$ y $\mathbb{E}[N_h^2] = (T - h)\,\sigma^4$.
- *Denominador.* $\mathbb{E}[D] = T\sigma^2$ y, como $\mathbb{E}[Y_t^4] = 3\sigma^4$ en la normal, $\operatorname{Var}(Y_t^2) = 3\sigma^4 - \sigma^4 = 2\sigma^4$ y $\operatorname{Var}(D) = 2T\sigma^4$. Entonces $\mathbb{E}[D^2] = 2T\sigma^4 + T^2\sigma^4 = T(T + 2)\,\sigma^4$.
- *Cociente.* $\tilde\rho(h)$ no cambia si multiplicamos $(Y_1, \dots, Y_T)$ por una constante positiva: solo depende de su dirección. Por el lema de §2.1.5, es independiente de $D$, el cuadrado de su longitud. De $N_h = \tilde\rho(h) D$ salen
$$
0 = \mathbb{E}[N_h] = \mathbb{E}[\tilde\rho(h)]\,\mathbb{E}[D], \qquad \mathbb{E}[N_h^2] = \mathbb{E}[\tilde\rho(h)^2]\,\mathbb{E}[D^2],
$$
y despejando, $\mathbb{E}[\tilde\rho(h)] = 0$ y $\mathbb{E}[\tilde\rho(h)^2] = \frac{T-h}{T(T+2)}$. $\blacksquare$

**Paso 3: el estadístico.** Dividiendo cada $\hat\rho(h)^2$ entre esa varianza y sumando, queda el estadístico de **Ljung–Box**:
$$
Q = T(T + 2)\sum_{h=1}^H \frac{\hat\rho(h)^2}{T - h} .
$$
$Q$ usa $\hat\rho(h)$, que resta $\bar y$, y no $\tilde\rho(h)$; la proposición solo motiva los pesos. Lo que justifica la prueba es el límite:

**Proposición.** Si $Y_1, Y_2, \dots$ son i.i.d. con varianza finita y positiva y $H$ es fijo, $Q \to \chi^2_H$ en distribución cuando $T \to \infty$.

*Demostración.* $Q = \sum_{h=1}^H \frac{T+2}{T-h}\big(\sqrt{T}\,\hat\rho(h)\big)^2$. Cada factor $\frac{T+2}{T-h} \to 1$, así que por Slutsky $Q$ tiene el mismo límite que $Q_{BP}$. $\blacksquare$

Los pesos no cambian el límite; mejoran la aproximación con $T$ finito. Valores grandes de $Q$ son evidencia de dependencia. Con $H = 20$, se rechaza "la serie es i.i.d." al 5 % si $Q > 31.41$, el cuantil $0.95$ de $\chi^2_{20}$.

![Distribución de Q y porcentaje de alarmas](ljung_box.png)

A la izquierda, $Q$ en las 2000 series i.i.d. de §2.1.6 contra la densidad $\chi^2_{20}$. A la derecha, el porcentaje de series que da una alarma: con la regla "alguna barra fuera" es 57 %; con $Q$ es 7 %, cerca del 5 % prometido (la aproximación no es perfecta con $T = 200$). Cuando sí hay dependencia, $Y_t = 0.25\,Y_{t-1} + \varepsilon_t$, $Q$ la detecta en 52 % de las series.

**Cómo usarla.**

- Dice **que** hay dependencia lineal, no **en qué rezago**. Para eso hay que mirar las barras.
- $H$ se elige antes de ver los datos. Si la dependencia está en un solo rezago, sumar muchos rezagos irrelevantes la diluye.
- No rechazar no prueba que la serie sea i.i.d.: puede faltar información, o la dependencia puede no ser lineal (§2.4.6).
- También se aplica a los residuos de una regresión de $y_t$ sobre $p$ de sus propios rezagos, para ver si quedó dependencia sin explicar. Los coeficientes se eligieron para que los residuos se parezcan a ruido, así que $Q$ sale menor que con choques verdaderos. **Resultado citado** (Ljung y Box, 1978): si los choques son i.i.d. y los rezagos incluidos son los correctos, la distribución de $Q$ es aproximadamente $\chi^2_{H-p}$, con $T$ grande y $H$ bastante mayor que $p$. La constante no cuenta en $p$. Lo usamos en §2.4.9.

## Tema 2.2 La caminata aleatoria

En la semana 1 usamos el proceso $Y_t = \varepsilon_1 + \dots + \varepsilon_t$ como ejemplo de proceso no estacionario (§1.5.1, §1.6.2). Tiene nombre: es la **caminata aleatoria**, y es probablemente el modelo más importante de series no estacionarias: precios de activos, tipos de cambio e inventarios acumulados se parecen a ella. Ahora la estudiamos con drift y con su ACF.

### 2.2.1 Qué pasa si la serie no es estacionaria

La ACF muestral es una fórmula: siempre devuelve números. El problema es qué estiman. Dos casos simulados con $T = 400$, uno por cada condición de la estacionariedad débil (§1.6.2).

![Dos series no estacionarias y sus ACF muestrales](no_estacionaria.png)

**Cambia la media.** En la primera fila, $Y_t = 0.01\,t + \varepsilon_t$ con $\varepsilon_t$ i.i.d. $\mathcal{N}(0, 1)$. Los choques son independientes, y la covarianza verdadera lo refleja: para $h \ne 0$,
$$
\operatorname{Cov}(Y_{t+h}, Y_t) = \operatorname{Cov}(\varepsilon_{t+h}, \varepsilon_t) = 0,
$$
porque $0.01\,t$ es una constante para cada $t$. Sin embargo, $\hat\rho(1) = 0.58$ y $\hat\rho(20) = 0.48$. La covarianza verdadera mide desviaciones respecto de $\mu_t = 0.01\,t$; la muestral, respecto de un solo $\bar y$. Sea $\bar\mu$ el promedio de las $\mu_t$. Tenemos $Y_t - \bar Y = (\mu_t - \bar\mu) + (\varepsilon_t - \bar\varepsilon)$. Para $h \ge 1$, como $\mathbb{E}[\varepsilon_t\bar\varepsilon] = \sigma^2/T$ y $\mathbb{E}[\bar\varepsilon^2] = \sigma^2/T$, abriendo el producto,
$$
\mathbb{E}[(\varepsilon_{t+h} - \bar\varepsilon)(\varepsilon_t - \bar\varepsilon)] = 0 - \frac{\sigma^2}{T} - \frac{\sigma^2}{T} + \frac{\sigma^2}{T} = -\frac{\sigma^2}{T} .
$$
Los productos de $\mu_t - \bar\mu$, que es constante, por ruido tienen esperanza cero, así que
$$
\mathbb{E}\big[(Y_{t+h} - \bar Y)(Y_t - \bar Y)\big] = (\mu_{t+h} - \bar\mu)(\mu_t - \bar\mu) - \frac{\sigma^2}{T},
$$
que para rezagos cortos es positivo en casi todo $t$: salvo cerca del centro de la muestra, los dos valores están del mismo lado de $\bar\mu$ y lejos de él. La ACF muestral mide la tendencia, no la dependencia. En el panel derecho, la ACF del ruido solo ($\hat\rho(1) = 0.04$) está dentro de la banda. La forma exacta que deja una tendencia está en §2.4.1.

**Cambia la dependencia.** En la segunda fila, $Y_t = \phi\, Y_{t-1} + \varepsilon_t$ con $\phi = 0.8$ en la primera mitad y $\phi = -0.8$ en la segunda. Si la primera mitad arranca en su versión estacionaria (§2.1.2), la media es cero siempre y la varianza es $v = \sigma^2/(1 - 0.8^2)$ en toda la serie, también después del cambio: $\operatorname{Var}(Y_t) = 0.8^2 v + \sigma^2 = v$ con cualquiera de los dos signos. Lo que cambia es la dependencia: $\operatorname{Cov}(Y_{t+h}, Y_t) = 0.8^h v$ si los dos instantes están en la primera mitad y $(-0.8)^h v$ si están en la segunda. El promedio de esas covarianzas sobre $t$, dividido entre $v$, es
$$
\tfrac12\,(0.8)^h + \tfrac12\,(-0.8)^h + O(h/T) = \begin{cases} 0.8^h + O(h/T) & h \text{ par} \\ O(h/T) & h \text{ impar,} \end{cases}
$$
donde el error viene de las $h$ parejas $(t, t+h)$ que cruzan el cambio: $t$ en la primera mitad y $t + h$ en la segunda.

En la simulación, $\hat\rho(1)$ vale $0.85$ en la primera mitad, $-0.74$ en la segunda y $0.22$ en toda la serie; $\hat\rho(2)$ vale $0.71$, $0.54$ y $0.64$. ¿Por qué $0.22$ y no cerca de cero? Porque la autocovarianza muestral de toda la serie suma las de las dos mitades (salvo las $h$ parejas que cruzan el cambio y la pequeña diferencia entre las medias), así que cada mitad pesa según su varianza **muestral** $v_i$:
$$
\hat\rho(h) \approx \frac{v_1\,\hat\rho_1(h) + v_2\,\hat\rho_2(h)}{v_1 + v_2} .
$$
Las dos mitades tienen la misma varianza teórica, pero con 200 datos y dependencia fuerte las muestrales difieren bastante: aquí $v_1 = 3.60$ y $v_2 = 2.32$, y la fórmula da $\frac{3.60 \cdot 0.85 - 2.32 \cdot 0.74}{5.92} \approx 0.23$. Quien lea solo la ACF de toda la serie concluiría que ayer importa poco y antier mucho, y eso no es cierto en ningún momento.

En los dos casos el cálculo es correcto y la conclusión, falsa. Por eso el orden es: primero graficar y volver estacionaria la serie, después leer la ACF. El caso más importante de no estacionariedad tiene nombre propio.

### 2.2.2 Definición

{{< callout type="info" >}}
**Caminata aleatoria.** Sea $\{\varepsilon_t\}$ i.i.d. con media 0 y varianza $\sigma^2$, $\delta \in \mathbb{R}$ y $Y_0 = y_0$ un valor inicial fijo. La caminata aleatoria con **drift** $\delta$ es
$$
Y_t = \delta + Y_{t-1} + \varepsilon_t, \qquad t = 1, 2, \dots
$$
El **drift** $\delta$ es lo que la caminata sube en promedio por paso (baja, si $\delta < 0$). Con $\delta = 0$ es la caminata aleatoria **sin drift**.
{{< /callout >}}

Sustituyendo hacia atrás, $Y_t = \delta + (\delta + Y_{t-2} + \varepsilon_{t-1}) + \varepsilon_t = \dots$, y tras $t$ pasos
$$
Y_t = y_0 + \delta\, t + \sum_{j=1}^{t} \varepsilon_j .
$$
El nivel de hoy es el punto de partida más una tendencia recta $\delta t$ más la **suma de todos los choques pasados**: cada choque se queda para siempre.

![Muchas trayectorias de caminatas con y sin drift](caminatas.png)

### 2.2.3 Media, varianza y autocovarianza

Todo sale de la forma acumulada y de que los $\varepsilon_j$ son no correlacionados con varianza $\sigma^2$.

**Media.** Por linealidad, como $y_0$ y $\delta t$ son constantes y $\mathbb{E}[\varepsilon_j] = 0$,
$$
\mu_t = \mathbb{E}[Y_t] = y_0 + \delta\, t + \sum_{j=1}^t \mathbb{E}[\varepsilon_j] = y_0 + \delta\, t .
$$

**Varianza.** Sumar constantes no cambia la varianza (§1.4.2), y la varianza de una suma de variables no correlacionadas es la suma de varianzas:
$$
\operatorname{Var}(Y_t) = \operatorname{Var}\Big(\sum_{j=1}^t \varepsilon_j\Big) = \sum_{j=1}^t \operatorname{Var}(\varepsilon_j) + 2\sum_{i<j} \underbrace{\operatorname{Cov}(\varepsilon_i, \varepsilon_j)}_{0} = t\,\sigma^2 .
$$

**Autocovarianza.** Para $s \le t$, por bilinealidad (las constantes no aportan),
$$
\gamma(s, t) = \operatorname{Cov}\Big(\sum_{i=1}^s \varepsilon_i, \sum_{j=1}^t \varepsilon_j\Big) = \sum_{i=1}^{s}\sum_{j=1}^{t} \operatorname{Cov}(\varepsilon_i, \varepsilon_j) = \sum_{i=1}^{s} \operatorname{Var}(\varepsilon_i) = s\,\sigma^2,
$$
porque solo sobreviven los pares $i = j$, y hay $s$ de ellos (todos los $i \le s$, que también son $\le t$). En general, $\gamma(s, t) = \sigma^2 \min(s, t)$. Una forma equivalente de verlo: $Y_t = Y_s + \delta(t - s) + \sum_{j=s+1}^t \varepsilon_j$, y los choques posteriores a $s$ no están correlacionados con $Y_s$, así que $\operatorname{Cov}(Y_s, Y_t) = \operatorname{Var}(Y_s) = s\sigma^2$.

**Correlación.** Para $t \ge 1$ y $h \ge 0$,
$$
\operatorname{Corr}(Y_t, Y_{t+h}) = \frac{t\,\sigma^2}{\sqrt{t\,\sigma^2 \cdot (t + h)\,\sigma^2}} = \sqrt{\frac{t}{t + h}} .
$$

![Varianza y correlación de la caminata contra las fórmulas](caminata_momentos.png)

La figura las verifica con 4000 trayectorias sin drift: la varianza entre trayectorias crece en línea recta, $t\sigma^2$, y la correlación entre $Y_t$ y $Y_{t+h}$ depende de $t$, no solo de $h$: con $h = 10$, vale $\sqrt{5/15} \approx 0.58$ en $t = 5$ y $\sqrt{190/200} \approx 0.97$ en $t = 190$.

**El mejor pronóstico.** $(Y_1, \dots, Y_t)$ es función de $\varepsilon_1, \dots, \varepsilon_t$, y los $\varepsilon_j$ son i.i.d.; por lo tanto los choques futuros $\varepsilon_{t+1}, \dots, \varepsilon_{t+h}$ son independientes de lo observado y tienen media cero. Por §1.4.5 y §1.4.6,
$$
\mathbb{E}[Y_{t+h} \mid Y_1, \dots, Y_t] = \mathbb{E}\Big[Y_t + \delta h + \sum_{j=t+1}^{t+h}\varepsilon_j \,\Big|\, Y_1, \dots, Y_t\Big] = Y_t + \delta\, h,
$$
usando "lo conocido sale" para $Y_t$ y la propiedad de independencia para los choques futuros. Su error tiene varianza $\operatorname{Var}\big(\sum_{j=t+1}^{t+h}\varepsilon_j\big) = h\sigma^2$, que crece sin límite con el horizonte (en esta fórmula $h$ es el horizonte, cuántos pasos adelante, no un rezago): el abanico de la figura de trayectorias, visto desde cualquier punto (abajo, 100 futuros posibles desde $t = 100$ con $\delta = 0.2$ y $\sigma = 1$). Sin drift, el mejor pronóstico cuadrático es **el último valor observado**. Dicho con otro nombre: un proceso $\{M_t\}$ con $\mathbb{E}|M_t| < \infty$ y $\mathbb{E}[M_t \mid M_{t-1}, M_{t-2}, \dots] = M_{t-1}$ se llama **martingala**. La cuenta anterior dice que $M_t = Y_t - \delta t$ es una martingala, y sus incrementos $M_t - M_{t-1} = \varepsilon_t$ son una diferencia de martingala (§1.6.3); de ahí viene ese nombre.

![Futuros posibles de una caminata con drift](caminata_pronostico.png)

### 2.2.4 Por qué no es estacionaria

La estacionariedad débil pide media constante y $\gamma(s, t)$ función solo de $|s - t|$ (§1.6.2). La caminata falla en las dos con drift, y en la segunda sin él:

- **Media:** $\mu_t = y_0 + \delta t$ cambia con $t$ si $\delta \ne 0$.
- **Varianza:** $\operatorname{Var}(Y_t) = t\sigma^2$ crece con $t$, haya o no drift. Para un proceso estacionario sería constante, $\gamma(0)$.
- **Autocovarianza:** $\gamma(t, t + h) = t\sigma^2$ depende de $t$ con $h$ fijo: los pares $(Y_5, Y_{15})$ y $(Y_{190}, Y_{200})$ están a la misma distancia y tienen covarianzas $5\sigma^2$ y $190\sigma^2$.

![Distribución de la caminata en tres instantes](caminata_cortes.png)

La figura muestra los histogramas de $Y_{10}$, $Y_{50}$ e $Y_{200}$ en 4000 caminatas: sin drift se ensanchan sin moverse; con drift, además se desplazan.

En particular, **la caminata no tiene ACF** en el sentido de §2.1.2: no existe una función $\rho(h)$ que dependa solo de $h$. Tampoco sirve promediar en el tiempo: en §1.6.5 vimos que, sin drift y con $\sigma = 1$, $\operatorname{Var}(\bar Y) = \frac{(T+1)(2T+1)}{6T}$, que crece como $T/3$ en lugar de ir a cero. (La ergodicidad de §1.6.4 ni siquiera se define aquí, porque pide un proceso estacionario.)

Hay una lectura sencilla del problema: la caminata no tiene un nivel al que regresar. Un proceso estacionario con media $\mu$ oscila alrededor de $\mu$; la caminata se queda donde la dejó el último choque y desde ahí sigue. Por eso la banda de las trayectorias se abre como $\sqrt{t}$.

### 2.2.5 Su ACF muestral decae lento

Aunque la caminata no tenga ACF teórica, **la ACF muestral siempre se puede calcular**: la fórmula de §2.1.4 solo necesita números. La pregunta es qué se ve.

![ACF muestral de caminatas](caminata_acf.png)

A la izquierda, en gris, la ACF muestral de 30 caminatas sin drift de largo $T = 200$, y en rojo el promedio de 300. Para comparar, en azul el promedio de la ACF muestral del proceso estacionario $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$. La del proceso estacionario cae geométricamente y en unos 10 rezagos está dentro de la banda; la de la caminata empieza en $\approx 0.97$ y baja casi en línea recta: el promedio de $\hat\rho(10)$ es $0.69$ y el de $\hat\rho(30)$, $0.27$.

**Una identidad exacta.** Para cualquier serie, con $d_t = y_t - \bar y$, sumamos $2\,d_t d_{t+h} = d_t^2 + d_{t+h}^2 - (y_{t+h} - y_t)^2$ sobre $t = 1, \dots, T - h$. Como $\sum_{t=1}^{T-h} d_t^2$ es el total menos los últimos $h$ términos, y $\sum_{t=1}^{T-h} d_{t+h}^2$ el total menos los primeros $h$, con $D = \sum_{t=1}^T d_t^2$ queda
$$
1 - \hat\rho(h) = \frac{1}{2D}\Big[\underbrace{\sum_{t=1}^{h} d_t^2 + \sum_{t=T-h+1}^{T} d_t^2}_{\text{orillas}} + \underbrace{\sum_{t=1}^{T-h} (y_{t+h} - y_t)^2}_{\text{cambios en } h \text{ pasos}}\Big].
$$
$\hat\rho(h)$ está cerca de 1 cuando los cambios en $h$ pasos son pequeños comparados con la variación total alrededor de $\bar y$. En una caminata, los cambios en $h$ pasos tienen tamaño fijo, pero la variación total crece mucho más rápido que $T$. Eso es lo que hace que la ACF muestral no baje.

**Teorema.** Sea $Y_t = Y_{t-1} + \varepsilon_t$ una caminata sin drift con $\varepsilon_t$ i.i.d. $\mathcal{N}(0, \sigma^2)$, $\sigma^2 > 0$. Para cada $h$ fijo, $\hat\rho(h) \to 1$ en probabilidad cuando $T \to \infty$.

*Demostración.* Sea $N$ lo que está entre corchetes. Vemos que $N$ es de orden $T$ y que $D/T \to \infty$.

*Paso 1: $\mathbb{E}[N] \le 3hT\sigma^2$.* Cada cambio $Y_{t+h} - Y_t$ es una suma de $h$ choques, con varianza $h\sigma^2$; los $T - h$ cambios aportan a lo más $hT\sigma^2$. En las orillas, $d_t = Y_t - \bar Y = \frac1T \sum_{s} (Y_t - Y_s)$ es una combinación $\sum_j w_j \varepsilon_j$ de los choques $\varepsilon_2, \dots, \varepsilon_T$ con $|w_j| \le 1$, así que $\mathbb{E}[d_t^2] \le T\sigma^2$, y son $2h$ términos.

*Paso 2: una cota inferior para $D$.* Sea $m = \lfloor T/2 \rfloor$. Usando $a^2 + b^2 \ge \frac12 (a - b)^2$ y luego Cauchy–Schwarz,
$$
D \ge \sum_{t=1}^m \big(d_t^2 + d_{t+m}^2\big) \ge \frac12 \sum_{t=1}^m (Y_{t+m} - Y_t)^2 \ge \frac{1}{2m}\, S^2,
$$
donde $S = \sum_{t=1}^m (Y_{t+m} - Y_t)$. $S$ es una combinación lineal de choques normales, luego es normal con media cero. El choque $\varepsilon_j$ aparece en $Y_{t+m} - Y_t$ si $t < j \le t + m$; contando, sus coeficientes son $1, 2, \dots, m - 1, m, m - 1, \dots, 1$, y
$$
\operatorname{Var}(S) = \sigma^2 \Big(m^2 + 2\sum_{k=1}^{m-1} k^2\Big) = \sigma^2\, \frac{m(2m^2 + 1)}{3} .
$$
Entonces $S = \sqrt{\operatorname{Var}(S)}\; Z$ con $Z \sim \mathcal{N}(0, 1)$, y $D \ge \sigma^2\,\frac{2m^2 + 1}{6}\, Z^2$.

*Paso 3: $D/T \to \infty$ en probabilidad.* Como $T \le 2m + 1$, para cualquier $K > 0$
$$
\mathbb{P}\Big(\frac{D}{T} \le K\Big) \le \mathbb{P}\Big(Z^2 \le \frac{6K(2m + 1)}{\sigma^2 (2m^2 + 1)}\Big) \to 0,
$$
porque el lado derecho de la desigualdad tiende a cero y $\mathbb{P}(Z = 0) = 0$.

*Paso 4: juntar.* Dado $\eta > 0$, para cualquier $K$, por Markov,
$$
\mathbb{P}\big(1 - \hat\rho(h) > \eta\big) = \mathbb{P}\Big(\frac{N}{T} > 2\eta\,\frac{D}{T}\Big) \le \mathbb{P}\Big(\frac{D}{T} \le K\Big) + \frac{3h\sigma^2}{2\eta K} .
$$
El primer término tiende a cero al crecer $T$, y el segundo es tan pequeño como queramos eligiendo $K$ grande. Como $N \ge 0$, además $\hat\rho(h) \le 1$. $\blacksquare$

(La normalidad solo se usa para la distribución de $S$. Con choques i.i.d. de varianza finita, el resultado sigue valiendo con un teorema central del límite para sumas ponderadas.)

En un proceso estacionario ergódico pasa lo contrario: más datos acercan $\hat\rho(h)$ a una $\rho(h)$ fija, menor que 1. Por eso, a la derecha de la figura, con más datos la ACF muestral promedio de la caminata decae **más lento**: con $T = 1600$ sigue arriba de 0.7 en el rezago 60.

**¿Qué tan lento?** *Heurística:* comparemos las esperanzas del numerador y el denominador. $\mathbb{E}[D] = \sigma^2 (T^2 - 1)/6$ (§1.6.5: $\mathbb{E}\sum_t Y_t^2 = \sigma^2 T(T+1)/2$ menos $T\operatorname{Var}(\bar Y) = \sigma^2 (T+1)(2T+1)/6$). En las orillas, $\mathbb{E}[d_t^2]$ es cercana a $T\sigma^2/3$, así que $\mathbb{E}[N] \approx \frac{2hT\sigma^2}{3} + hT\sigma^2 = \frac{5hT\sigma^2}{3}$ para $h$ pequeño frente a $T$. El cociente sugiere
$$
1 - \hat\rho(h) \;\text{ del orden de }\; 5\,\frac{h}{T} :
$$
una recta en $h$, cuya pendiente se reduce al crecer $T$. Acierta en el orden, no en el valor exacto: con $T = 200$ y $h = 10$ da $0.25$, y el promedio simulado de $1 - \hat\rho(10)$ es $0.31$, porque la esperanza de un cociente no es el cociente de esperanzas.

Una ACF muestral que empieza cerca de 1 y decae lenta y casi linealmente es la huella típica de una serie **sin nivel fijo** (caminata o tendencia, §2.4.1). Es una señal de que la ACF muestral no está estimando nada estable y de que conviene transformar la serie antes de leerla.

### 2.2.6 Diferenciar recupera el ruido

La transformación natural es la **primera diferencia**,
$$
\Delta Y_t = Y_t - Y_{t-1}.
$$
Para la caminata, de la definición,
$$
\Delta Y_t = \delta + \varepsilon_t,
$$
que es i.i.d. con media $\delta$ y varianza $\sigma^2$. Es estacionaria y su ACF es la del ruido blanco: $\rho(0) = 1$ y $\rho(h) = 0$ para $h \ne 0$. El drift $\delta$ pasa a ser la **media** de las diferencias, y se estima con su promedio:
$$
\hat\delta = \frac{1}{T-1}\sum_{t=2}^{T} \Delta y_t = \frac{y_T - y_1}{T - 1},
$$
porque la suma es telescópica. Es la pendiente de la recta que une la primera y la última observación. Como $\hat\delta = \delta + \frac{1}{T-1}\sum_{t=2}^T \varepsilon_t$ y los choques son i.i.d.,
$$
\mathbb{E}[\hat\delta] = \delta, \qquad \operatorname{Var}(\hat\delta) = \frac{\sigma^2}{T - 1} .
$$

![Diferenciar una caminata con drift](diferencias.png)

La figura muestra una caminata con drift $\delta = 0.2$ y $\sigma = 1$: su ACF muestral decae lento; la de sus diferencias está dentro de la banda, y el promedio de las diferencias estima el drift. Diferenciar no pierde información: con $y_1$ y las diferencias se reconstruye la serie, $y_t = y_1 + \sum_{s=2}^t \Delta y_s$.

**Con y sin drift.** Las dos caminatas tienen la misma varianza $t\sigma^2$, la misma autocovarianza y la misma ACF muestral de las diferencias. Lo único que cambia es la media: sin drift las trayectorias se abren alrededor de $y_0$; con drift, alrededor de la recta $y_0 + \delta t$. Pero aun con drift, una trayectoria individual puede pasar mucho tiempo lejos de la recta: la desviación estándar $\sigma\sqrt{t}$ crece, y con $\delta = 0.2$, $\sigma = 1$ hacen falta $t \approx 100$ pasos para que el drift acumulado ($20$) sea el doble de la desviación estándar ($10$). La misma cuenta sale de $\hat\delta$: para que $\delta$ sea al menos dos veces la desviación estándar de su estimador hace falta $T - 1 \ge 4\sigma^2/\delta^2 = 100$. En series cortas, distinguir un drift de la pura suerte de los choques es difícil.

### 2.2.7 Un ejemplo real: el tipo de cambio

El tipo de cambio peso-dólar diario de 2015 a 2019 (1249 días hábiles) se comporta como una caminata. Trabajamos con su logaritmo, porque así las diferencias son cambios relativos: $100(\log y_t - \log y_{t-1}) \approx$ el cambio porcentual del día.

![Tipo de cambio: nivel y diferencias](tipo_cambio.png)

El logaritmo del nivel tiene una ACF muestral que empieza en 0.99 y en el rezago 40 sigue en 0.75: la huella de una serie sin nivel fijo. Sus diferencias diarias tienen una ACF muestral casi toda dentro de la banda: $\hat\rho(1) = 0.06$, $\hat\rho(3) = -0.10$. De 40 rezagos, 4 quedan fuera, cuando por azar esperaríamos unos 2; la sección 2.4.6 explica por qué la banda es aquí un poco optimista. La lectura es la de la caminata: el cambio de mañana es, linealmente, casi impredecible con los cambios pasados, y el mejor pronóstico del nivel es, aproximadamente, el nivel de hoy.

### 2.2.8 Correlación espuria

¿Qué se pierde si uno olvida la estacionariedad y correlaciona dos series directamente? Tomemos dos caminatas sin drift, $X_t$ y $Y_t$, con choques **independientes** entre sí. Por construcción no tienen ninguna relación.

![Correlación espuria entre caminatas independientes](espuria.png)

A la izquierda, un par de largo $T = 200$ con correlación muestral $0.85$ (lo escogimos entre 4000 para que se note). En el centro, sus diferencias: correlación $-0.01$. A la derecha, los 4000 pares: la correlación entre niveles se reparte por casi todo $[-1, 1]$, y la de las diferencias se concentra en cero.

¿No se arregla con más datos? No:

| $T$ | $\lvert\text{corr}\rvert > 0.5$, niveles | Desv. est., niveles | Desv. est., diferencias |
|---|---|---|---|
| 50 | 40 % | 0.49 | 0.145 |
| 200 | 39 % | 0.49 | 0.071 |
| 800 | 40 % | 0.49 | 0.036 |

**Por qué más datos no ayudan.** El enunciado exacto necesita teoría que no hemos visto.

**Teorema (citado).** Sean $X_t$ y $Y_t$ dos caminatas sin drift, con choques i.i.d. de varianza finita y positiva, independientes entre sí. Cuando $T \to \infty$, su correlación muestral converge **en distribución** a una variable aleatoria $\theta$ que no es constante, y no converge a cero (Phillips, 1986).

La distribución de $\theta$ no depende de $T$ ni de las varianzas, y su desviación estándar es cercana a $0.5$ (Ernst, Shepp y Wyner, 2017), como la columna central de la tabla. Con series i.i.d. pasa otra cosa, y eso sí lo podemos probar.

**Proposición.** Si $(X_t)$ y $(Y_t)$ son i.i.d., independientes entre sí, con varianzas finitas y positivas, su correlación muestral $r_T$ cumple $\sqrt{T}\, r_T \to \mathcal{N}(0, 1)$ en distribución. En particular $r_T \to 0$ en probabilidad, con tamaño $1/\sqrt{T}$.

*Demostración.* Podemos suponer medias $0$ y varianzas $1$, porque $r_T$ no cambia. Entonces
$$
\sqrt{T}\, r_T = \frac{\frac{1}{\sqrt{T}}\sum_t X_t Y_t - \sqrt{T}\,\bar X \bar Y}{\hat\sigma_X\, \hat\sigma_Y} .
$$
Los productos $X_t Y_t$ son i.i.d. con media $0$ y varianza $\mathbb{E}[X_t^2]\,\mathbb{E}[Y_t^2] = 1$, así que el primer término converge a $\mathcal{N}(0, 1)$ por el teorema central del límite para variables i.i.d. El segundo cumple $\mathbb{E}\big[(\sqrt{T}\bar X\bar Y)^2\big] = T \cdot \frac1T \cdot \frac1T \to 0$. Las desviaciones muestrales convergen a 1 en probabilidad por la ley de los grandes números. Slutsky termina. $\blacksquare$

La última columna de la tabla es $1/\sqrt{T}$: $0.141$, $0.071$ y $0.035$.

**De dónde sale la diferencia.** *Heurística:* comparemos el tamaño típico del numerador y del denominador. Para que las cuentas sean cortas usamos la versión sin restar medias, $C_T = \sum_t X_t Y_t \big/ \sqrt{\sum_t X_t^2 \sum_t Y_t^2}$, con $X_0 = Y_0 = 0$ y $\sigma = 1$ (la tabla y el teorema usan la versión que sí las resta).

*Numerador.* Tiene media cero, porque $\mathbb{E}[X_t Y_t] = \mathbb{E}[X_t]\mathbb{E}[Y_t] = 0$. Su segundo momento, por la independencia entre las dos caminatas y $\gamma(s, t) = \min(s, t)$ (§2.2.3), se cuenta como en §1.6.5: hay $2(T - k) + 1$ pares con $\min(s, t) = k$, y
$$
\begin{aligned}
\mathbb{E}\Big[\Big(\sum_{t=1}^T X_t Y_t\Big)^2\Big] &= \sum_{s=1}^T\sum_{t=1}^T \mathbb{E}[X_s X_t]\,\mathbb{E}[Y_s Y_t] \\
&= \sum_{s=1}^T\sum_{t=1}^T \min(s, t)^2 \\
&= \sum_{k=1}^T k^2\big(2(T - k) + 1\big) \\
&= (2T + 1)\,\frac{T(T+1)(2T+1)}{6} - 2\,\frac{T^2(T+1)^2}{4} \\
&= \frac{T(T+1)(T^2 + T + 1)}{6} .
\end{aligned}
$$
El tamaño típico del numerador, la raíz de esta cantidad, crece como $T^2/\sqrt{6}$.

*Denominador.* $\mathbb{E}\big[\sum_t X_t^2\big] = \sum_{t=1}^T t = T(T+1)/2$, y lo mismo para $Y$: crece como $T^2/2$.

*Cociente.* Los dos crecen como $T^2$, así que $T$ se cancela. En las series i.i.d. el numerador es de tamaño $\sqrt{T}$ y el denominador de tamaño $T$. Comparar tamaños no demuestra la convergencia (para eso está el teorema), pero explica las dos escalas.

**La intuición.** Una caminata pasa mucho tiempo lejos de su promedio. En 200 datos tiene unos cuantos tramos largos de subida o bajada, y dos series con pocos tramos coinciden, o se oponen, con facilidad. Hay 200 filas, pero muy poca información independiente.

**La regla.** Antes de correlacionar dos series, o de leer la ACF de una, revisa que sean estacionarias; si parecen caminatas, correlaciona sus diferencias. Una relación real entre los choques sobrevive a la diferencia; una espuria desaparece.

### 2.2.9 ¿Tendencia o caminata con drift?

Dos procesos que suben en promedio $\delta$ por paso:

- **Tendencia más ruido:** $Y_t = a + \delta\, t + \varepsilon_t$.
- **Caminata con drift:** $Y_t = \delta + Y_{t-1} + \varepsilon_t$.

Tienen una media con la misma forma, una recta de pendiente $\delta$, y en una sola realización pueden verse iguales. La diferencia está en qué pasa con un choque.

![Respuesta a un choque y ACF de las diferencias](tendencia_o_drift.png)

**Los choques.** Sumemos una cantidad $c$ al choque del instante $s$. En la tendencia más ruido, $\varepsilon_s$ solo aparece en $Y_s$: el efecto sobre $Y_{s+h}$ es $0$ para $h \ge 1$. En la caminata, $Y_{s+h} = y_0 + \delta(s + h) + \sum_{j \le s+h}\varepsilon_j$ contiene a $\varepsilon_s$ para todo $h \ge 0$: el efecto es $c$, para siempre. En la figura, $c = 15$ en $t = 100$.

**Los pronósticos.** De ahí salen dos formas distintas de incertidumbre. Con parámetros conocidos, el error a $h$ pasos es $\varepsilon_{t+h}$ en la tendencia, con varianza $\sigma^2$ a cualquier horizonte, y $\sum_{j=t+1}^{t+h}\varepsilon_j$ en la caminata, con varianza $h\sigma^2$ (§2.2.3). Confundirlas lleva a intervalos demasiado angostos o demasiado anchos.

**Una pista en las diferencias.** La ACF muestral del nivel no las distingue bien: decae lento en ambas (§2.2.5 y §2.4.1). Las diferencias sí. En la caminata, $\Delta Y_t = \delta + \varepsilon_t$ y $\rho(h) = 0$ para $h \ge 1$. En la tendencia más ruido,
$$
\Delta Y_t = a + \delta t + \varepsilon_t - \big(a + \delta(t - 1) + \varepsilon_{t-1}\big) = \delta + \varepsilon_t - \varepsilon_{t-1}.
$$
Por bilinealidad,
$$
\begin{aligned}
\gamma(0) &= \operatorname{Var}(\varepsilon_t) + \operatorname{Var}(\varepsilon_{t-1}) = 2\sigma^2, \\
\gamma(1) &= \operatorname{Cov}(\varepsilon_{t+1} - \varepsilon_t,\ \varepsilon_t - \varepsilon_{t-1}) = -\operatorname{Var}(\varepsilon_t) = -\sigma^2,
\end{aligned}
$$
y $\gamma(h) = 0$ para $h \ge 2$, porque ya no comparten ningún choque. Así,
$$
\rho(1) = -\frac12, \qquad \rho(h) = 0 \ \text{ para } h \ge 2 .
$$
En la simulación, la autocorrelación en el rezago 1 de las diferencias es $-0.54$ para la tendencia y $0.02$ para la caminata.

**Qué hacer con cada una.** Si es una caminata, diferenciar. Si es una tendencia más ruido, basta restar la recta; diferenciar también quita la tendencia, pero **agrega** una dependencia que no estaba, ese $-\frac12$. Un rezago 1 muy negativo después de diferenciar es señal de que la diferencia sobraba.

La pista es clara porque el ruido es i.i.d. Si las desviaciones de la recta tienen dependencia fuerte, por ejemplo $U_t = 0.95\,U_{t-1} + \varepsilon_t$, regresan a la recta tan despacio que en una serie corta se confunden con una caminata. Distinguirlas ahí es difícil y a veces los datos no alcanzan.

## Tema 2.3 Autocorrelación parcial

### 2.3.1 Correlación directa e indirecta

En el proceso $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$, $\rho(2) = 0.64$: $Y_t$ y $Y_{t-2}$ están correlacionados. Pero en la definición del proceso $Y_{t-2}$ no aparece: solo influye en $Y_t$ a través de $Y_{t-1}$. La ACF mide la correlación **total**, que mezcla lo directo con lo que pasa por los rezagos intermedios. La autocorrelación parcial quita la parte indirecta.

![Dependencia directa y heredada](directa_indirecta.png)

![Idea de la PACF: correlacionar residuos](pacf_idea.png)

La segunda figura lo hace con 3000 datos simulados. A la izquierda, $(y_{t-2}, y_t)$ tienen correlación $0.62$. En el centro, quitamos de $y_t$ lo que explica linealmente $y_{t-1}$: la proyección $L(Y_t \mid 1, Y_{t-1})$ de §1.4.8. Hacemos lo mismo con $y_{t-2}$. A la derecha, los dos residuos ya no están correlacionados ($-0.04$): toda la correlación entre $Y_t$ y $Y_{t-2}$ pasaba por $Y_{t-1}$.

### 2.3.2 Definición

{{< callout type="info" >}}
**Autocorrelación parcial (PACF).** Sea $\{Y_t\}$ débilmente estacionario, con $\boldsymbol{\Gamma}_k = [\gamma(i-j)]_{i,j=1}^k$ invertible para todo $k$. Para $k = 1$, $\alpha(1) = \rho(1)$. Para $k \ge 2$, sea $\mathbf{Z} = (Y_{t-1}, \dots, Y_{t-k+1})$ el vector de rezagos **intermedios** y
$$
V = Y_t - L(Y_t \mid 1, \mathbf{Z}), \qquad U = Y_{t-k} - L(Y_{t-k} \mid 1, \mathbf{Z}).
$$
La autocorrelación parcial de orden $k$ es
$$
\alpha(k) = \operatorname{Corr}(V, U).
$$
{{< /callout >}}

En palabras: la correlación entre $Y_t$ y $Y_{t-k}$ después de quitarles a ambos su proyección lineal sobre los rezagos intermedios. Por estacionariedad, $\alpha(k)$ no depende de $t$: las proyecciones y los residuos solo dependen de las medias y covarianzas del vector $(Y_t, \dots, Y_{t-k})$, que son las mismas para todo $t$.

Como es una correlación, $|\alpha(k)| \le 1$ para todo $k$.

**¿Por qué pedir que $\boldsymbol{\Gamma}_k$ sea invertible?** La proyección sobre $\mathbf{Z}$ necesita $\operatorname{Var}(\mathbf{Z}) = \boldsymbol{\Gamma}_{k-1}$ invertible (§1.4.8), y la correlación necesita que $V$ y $U$ no sean constantes. Por ejemplo, si $Y_t = Z$ para todo $t$, ayer determina hoy por completo, los residuos son cero y $\alpha(2)$ no existe. El siguiente lema cubre todos los procesos de la semana.

**Lema ($\boldsymbol{\Gamma}_k$ es invertible).** Sea $\{Y_t\}$ débilmente estacionario con $\gamma(0) > 0$. Cualquiera de estas condiciones implica que $\boldsymbol{\Gamma}_k$ es definida positiva, y por lo tanto invertible, para todo $k$:

- (a) $Y_t = \sum_{j=1}^p \phi_j Y_{t-j} + \varepsilon_t$, con $\varepsilon_t$ de varianza $\sigma^2 > 0$ y no correlacionado con los valores pasados de $Y$;
- (b) $\gamma(h) \to 0$ cuando $h \to \infty$.

*Demostración de (a).* Sea $\mathbf{a} \ne \mathbf{0}$ y $m$ el mayor índice con $a_m \ne 0$. Entonces $\sum_{i \le k} a_i Y_i = a_m \varepsilon_m + W$, donde $W$ es una combinación lineal de valores anteriores a $m$, no correlacionada con $\varepsilon_m$. Luego $\mathbf{a}^\top \boldsymbol{\Gamma}_k\, \mathbf{a} = a_m^2\sigma^2 + \operatorname{Var}(W) > 0$.

*Demostración de (b).* Podemos suponer media cero. Supongamos que alguna matriz es singular y sea $\boldsymbol{\Gamma}_{r+1}$ la más chica; $r \ge 1$ porque $\boldsymbol{\Gamma}_1 = \gamma(0) > 0$.

1. Hay un $\mathbf{a} \ne \mathbf{0}$ con $\operatorname{Var}(a_1 Y_1 + \dots + a_{r+1} Y_{r+1}) = 0$, y $a_{r+1} \ne 0$, porque si fuera cero $\boldsymbol{\Gamma}_r$ sería singular. Despejando, con probabilidad 1, $Y_{r+1}$ es combinación lineal de $Y_1, \dots, Y_r$. Esa varianza solo depende de $\boldsymbol{\Gamma}_{r+1}$, así que la misma relación vale desplazada: cada $Y_n$ es combinación lineal de los $r$ valores anteriores.
2. Por inducción, para todo $n > r$ hay un vector $\mathbf{b}_n$ con $Y_n = \sum_{j=1}^r b_{n,j} Y_j$.
3. Sea $\lambda > 0$ el menor eigenvalor de $\boldsymbol{\Gamma}_r$, que es semidefinida positiva e invertible. Entonces $\gamma(0) = \operatorname{Var}(Y_n) = \mathbf{b}_n^\top \boldsymbol{\Gamma}_r \mathbf{b}_n \ge \lambda \lVert\mathbf{b}_n\rVert^2$: los vectores $\mathbf{b}_n$ están acotados.
4. Pero también $\gamma(0) = \operatorname{Cov}(Y_n, Y_n) = \sum_{j=1}^r b_{n,j}\,\gamma(n - j) \le \lVert\mathbf{b}_n\rVert \big(\sum_{j=1}^r \gamma(n-j)^2\big)^{1/2} \to 0$ cuando $n \to \infty$. Contradice $\gamma(0) > 0$. $\blacksquare$

(La parte (b) es la proposición 5.1.1 de Brockwell y Davis, 1991.)

**De dónde viene el nombre.** Si el proceso es gaussiano, $L(\cdot \mid 1, \mathbf{Z})$ es la esperanza condicional (§1.4.8), y por el paso 3 de §1.4.4 la matriz de covarianzas de la distribución **condicional** de $(Y_t, Y_{t-k})$ dado $\mathbf{Z}$ es la de los residuos $(V, U)$. Entonces $\alpha(k)$ es la correlación entre $Y_t$ y $Y_{t-k}$ en esa distribución condicional. Sin normalidad, $\alpha(k)$ sigue siendo una medida de dependencia **lineal**, con las mismas limitaciones que la correlación (§1.4.7).

### 2.3.3 La PACF es el último coeficiente de una proyección

La definición pide dos proyecciones por cada $k$. Hay una forma equivalente, más cómoda para calcular: proyectar $Y_t$ sobre **todos** los rezagos $Y_{t-1}, \dots, Y_{t-k}$ y quedarse con el coeficiente del último.

**Teorema.** Sea $\{Y_t\}$ débilmente estacionario con $\boldsymbol{\Gamma}_{k+1}$ invertible, y sea $L(Y_t \mid 1, Y_{t-1}, \dots, Y_{t-k}) = \beta_0 + \phi_{k1} Y_{t-1} + \dots + \phi_{kk} Y_{t-k}$. Entonces $\alpha(k) = \phi_{kk}$.

*Sobre la notación.* En $\phi_{kj}$ el primer índice dice cuántos rezagos usa la proyección y el segundo a cuál pertenece el coeficiente. No confundir con $\phi$ o $\phi_1, \phi_2, \dots$ con un solo índice, que son los coeficientes de la **ecuación** que define a un proceso. En general son distintos: al agregar un rezago, todos los $\phi_{kj}$ pueden cambiar.

![Coeficientes al proyectar sobre uno y sobre dos rezagos](pacf_ultimo.png)

La figura usa la serie simulada de §2.3.1. Con un rezago, el coeficiente es $0.80$. Al agregar $Y_{t-2}$, el de $Y_{t-1}$ cambia a $0.83$ y el nuevo, $\phi_{22}$, vale $-0.04$: lo mismo que la correlación de residuos que calculamos allí.

*Sobre la hipótesis.* $\boldsymbol{\Gamma}_{k+1}$ siempre es semidefinida positiva (§2.1.3): sus eigenvalores son $\ge 0$. Ser invertible es que ninguno sea cero, así que aquí **invertible equivale a definida positiva**. Y si $\boldsymbol{\Gamma}_{k+1}$ es definida positiva, también lo son $\boldsymbol{\Gamma}_k$ y $\boldsymbol{\Gamma}_{k-1}$ (basta usar vectores con ceros al final), así que las proyecciones existen y son únicas. Además $U$ y $V$ son combinaciones lineales no nulas de $(Y_t, \dots, Y_{t-k})$, y por eso $\operatorname{Var}(U) > 0$ y $\operatorname{Var}(V) > 0$.

*Demostración.* Escribimos $X = Y_{t-k}$ y usamos $V$, $U$ y $\mathbf{Z}$ de la definición (si $k = 1$, $\mathbf{Z}$ es vacío y las proyecciones sobre $1$ son las medias).

*Paso 1: separar la proyección.* Sea $b = \operatorname{Cov}(Y_t, U)/\operatorname{Var}(U)$. Afirmamos que
$$
L(Y_t \mid 1, \mathbf{Z}, X) = L(Y_t \mid 1, \mathbf{Z}) + b\, U.
$$
El lado derecho es una función lineal de $(1, \mathbf{Z}, X)$, porque $U = X - L(X \mid 1, \mathbf{Z})$. Por §1.4.8, basta ver que su error $e = Y_t - L(Y_t \mid 1, \mathbf{Z}) - b\,U = V - b\,U$ cumple las condiciones de primer orden: media cero y no correlación con $\mathbf{Z}$ y con $X$, que tienen solución única.

- $\mathbb{E}[V] = 0$ y $\mathbb{E}[U] = 0$, por ser errores de proyección; luego $\mathbb{E}[e] = 0$.
- $V$ y $U$ no están correlacionados con $\mathbf{Z}$ (ortogonalidad de §1.4.8); luego $e$ tampoco.
- Con $U$: $\operatorname{Cov}(e, U) = \operatorname{Cov}(V, U) - b \operatorname{Var}(U)$. Como $L(Y_t \mid 1, \mathbf{Z})$ es una función lineal de $\mathbf{Z}$ y $U$ no está correlacionado con $\mathbf{Z}$, $\operatorname{Cov}(V, U) = \operatorname{Cov}(Y_t, U)$, y por la definición de $b$, $\operatorname{Cov}(e, U) = 0$.
- Con $X$: $X = U + L(X \mid 1, \mathbf{Z})$ es $U$ más una función lineal de $\mathbf{Z}$, y $e$ no está correlacionado con ninguno de los dos.

*Paso 2: leer el coeficiente de $X$.* En $L(Y_t \mid 1, \mathbf{Z}) + b\,(X - L(X \mid 1, \mathbf{Z}))$, la única aparición de $X$ es $b\,X$; el resto depende solo de $(1, \mathbf{Z})$. Por unicidad de la proyección, $\phi_{kk} = b$.

*Paso 3: $b$ es la correlación.* Ya vimos que $\operatorname{Cov}(Y_t, U) = \operatorname{Cov}(V, U)$, así que
$$
\phi_{kk} = b = \frac{\operatorname{Cov}(V, U)}{\operatorname{Var}(U)}, \qquad \alpha(k) = \frac{\operatorname{Cov}(V, U)}{\sqrt{\operatorname{Var}(V)\operatorname{Var}(U)}} .
$$
Falta ver que $\operatorname{Var}(V) = \operatorname{Var}(U)$. Si $k = 1$, las dos son $\gamma(0)$. Si $k \ge 2$, primero la varianza de un error de proyección en general. Con $\boldsymbol\beta = \operatorname{Var}(\mathbf{Z})^{-1}\operatorname{Cov}(\mathbf{Z}, Y)$, por bilinealidad,
$$
\begin{aligned}
\operatorname{Var}(Y - \mathbf{Z}^\top\boldsymbol\beta) &= \operatorname{Var}(Y) - 2\boldsymbol\beta^\top\operatorname{Cov}(\mathbf{Z}, Y) + \boldsymbol\beta^\top\operatorname{Var}(\mathbf{Z})\boldsymbol\beta \\
&= \operatorname{Var}(Y) - \operatorname{Cov}(\mathbf{Z}, Y)^\top\operatorname{Var}(\mathbf{Z})^{-1}\operatorname{Cov}(\mathbf{Z}, Y) .
\end{aligned}
$$
Aquí $\operatorname{Var}(\mathbf{Z}) = \boldsymbol{\Gamma}_{k-1}$. Las covarianzas de $\mathbf{Z} = (Y_{t-1}, \dots, Y_{t-k+1})$ con $Y_t$ forman el vector $\mathbf{c} = (\gamma(1), \dots, \gamma(k-1))^\top$; con $Y_{t-k}$ son las mismas en orden inverso, $(\gamma(k-1), \dots, \gamma(1))^\top = J\mathbf{c}$, donde $J$ es la matriz que invierte el orden de las coordenadas ($J^\top = J$, $J^2 = \mathbf{I}$).

*Simetría en el tiempo.* La entrada $(i, j)$ de $J\boldsymbol{\Gamma}_{k-1}J$ es $\gamma\big((k - i) - (k - j)\big) = \gamma(j - i) = \gamma(i - j)$. Es decir, $J\boldsymbol{\Gamma}_{k-1}J = \boldsymbol{\Gamma}_{k-1}$, e invirtiendo ambos lados, $J\boldsymbol{\Gamma}_{k-1}^{-1}J = \boldsymbol{\Gamma}_{k-1}^{-1}$. Por lo tanto,
$$
\begin{aligned}
\operatorname{Var}(U) &= \gamma(0) - (J\mathbf{c})^\top \boldsymbol{\Gamma}_{k-1}^{-1} J\mathbf{c} = \gamma(0) - \mathbf{c}^\top \big(J\boldsymbol{\Gamma}_{k-1}^{-1}J\big)\mathbf{c} \\
&= \gamma(0) - \mathbf{c}^\top\boldsymbol{\Gamma}_{k-1}^{-1}\mathbf{c} = \operatorname{Var}(V),
\end{aligned}
$$
y $\alpha(k) = \phi_{kk}$. $\blacksquare$

La simetría dice algo más, que usaremos en §2.3.6: los coeficientes de proyectar $Y_{t-k}$ sobre los valores que le **siguen**, $\boldsymbol{\Gamma}_{k-1}^{-1}J\mathbf{c} = J\boldsymbol{\Gamma}_{k-1}^{-1}\mathbf{c}$, son los de proyectar $Y_t$ sobre los que le **preceden**, en orden inverso. A igual distancia, igual coeficiente.

El paso 1 es útil por sí mismo: dice que agregar una variable a una proyección equivale a sumar la proyección sobre **la parte nueva** de esa variable, la que no estaba ya explicada por las demás.

![Pendiente entre residuos](pacf_pendiente.png)

La figura lo comprueba con 5000 datos de $Y_t = 0.5\,Y_{t-1} + 0.3\,Y_{t-2} + \varepsilon_t$ y $k = 2$: la pendiente entre los residuos, el coeficiente de $y_{t-2}$ en la regresión con los dos rezagos y la correlación de los residuos dan $0.294$, cerca del verdadero $0.3$.

### 2.3.4 Cómo se calcula

**Con las autocovarianzas.** Con media cero (centrar no cambia covarianzas), la fórmula de §1.4.8 con $\mathbf{Z} = (Y_{t-1}, \dots, Y_{t-k})^\top$ da $\boldsymbol{\phi}_k = \operatorname{Var}(\mathbf{Z})^{-1}\operatorname{Cov}(\mathbf{Z}, Y_t)$. Por estacionariedad, $\operatorname{Var}(\mathbf{Z})$ tiene entradas $\operatorname{Cov}(Y_{t-i}, Y_{t-j}) = \gamma(i - j)$ y $\operatorname{Cov}(Y_{t-i}, Y_t) = \gamma(i)$:

$$
\underbrace{\begin{pmatrix} \gamma(0) & \gamma(1) & \cdots & \gamma(k-1) \\ \gamma(1) & \gamma(0) & \cdots & \gamma(k-2) \\ \vdots & & \ddots & \vdots \\ \gamma(k-1) & \gamma(k-2) & \cdots & \gamma(0) \end{pmatrix}}_{\boldsymbol{\Gamma}_k}
\begin{pmatrix} \phi_{k1} \\ \phi_{k2} \\ \vdots \\ \phi_{kk} \end{pmatrix} =
\underbrace{\begin{pmatrix} \gamma(1) \\ \gamma(2) \\ \vdots \\ \gamma(k) \end{pmatrix}}_{\boldsymbol{\gamma}_k},
$$
y $\alpha(k)$ es la última entrada de $\boldsymbol{\Gamma}_k^{-1}\boldsymbol{\gamma}_k$. Dividiendo todo entre $\gamma(0)$ se puede usar $\rho$ en lugar de $\gamma$. La matriz es la de Toeplitz de §2.1.3, invertible por la hipótesis del teorema de §2.3.3 (que en los procesos de la semana se cumple por el lema de §2.3.2). Para obtener $\alpha(1), \dots, \alpha(K)$ se resuelven $K$ sistemas, uno por cada $k$.

*$k = 1$:* $\gamma(0)\,\phi_{11} = \gamma(1)$, así que $\alpha(1) = \rho(1)$, como en la definición.

*$k = 2$:* dividiendo entre $\gamma(0)$, el sistema es $\phi_{21} + \rho(1)\phi_{22} = \rho(1)$ y $\rho(1)\phi_{21} + \phi_{22} = \rho(2)$. Despejando $\phi_{21} = \rho(1)(1 - \phi_{22})$ de la primera y sustituyendo en la segunda, $\rho(1)^2(1 - \phi_{22}) + \phi_{22} = \rho(2)$, de donde
$$
\alpha(2) = \frac{\rho(2) - \rho(1)^2}{1 - \rho(1)^2}.
$$
El denominador no es cero, porque $\boldsymbol{\Gamma}_2$ invertible equivale a $|\rho(1)| < 1$. Se lee bien: $\rho(1)^2$ es la correlación entre $Y_t$ y $Y_{t-2}$ que se esperaría si todo pasara por $Y_{t-1}$ en dos pasos iguales; $\alpha(2)$ mide el exceso de $\rho(2)$ sobre eso, reescalado. En la figura, cada recta cruza el cero justo en $\rho(2) = \rho(1)^2$; a la izquierda de ese punto, $\alpha(2)$ es negativa.

![alpha(2) en función de rho(2)](pacf_k2.png)

**Con datos.** La PACF muestral $\hat\alpha(k)$ sustituye $\rho$ por $\hat\rho$ en el sistema. Como $\hat{\boldsymbol{\Gamma}}_k$ es definida positiva si la serie no es constante (§2.1.4), el sistema siempre tiene solución única. La alternativa es seguir la definición al pie de la letra: hacer las dos regresiones por mínimos cuadrados con los datos ($y_t$ y $y_{t-k}$ sobre una constante y los rezagos intermedios) y correlacionar los residuos. Las dos dan casi lo mismo; difieren solo en cómo tratan los bordes de la muestra.

![Dos cálculos de la PACF de las manchas solares](pacf_calculo.png)

En las manchas solares (2820 meses) la diferencia máxima entre los dos cálculos en los primeros 30 rezagos es $0.003$. Las librerías usan por omisión alguna versión del primero, con una recursión que evita resolver cada sistema desde cero.

**Bandas.** Son las mismas de la ACF.

**Proposición.** Si $Y_1, Y_2, \dots$ son i.i.d. con varianza finita y positiva, para cada $k$ fijo $\sqrt{T}\,\hat\alpha(k) \to \mathcal{N}(0, 1)$ en distribución.

*Demostración.* Sean $\hat{\mathbf{r}} = (\hat\rho(1), \dots, \hat\rho(k))^\top$ y $\hat{\mathbf{R}} = [\hat\rho(i - j)]_{i,j=1}^k$, así que $\hat\alpha(k)$ es la última entrada de $\hat{\boldsymbol\phi} = \hat{\mathbf{R}}^{-1}\hat{\mathbf{r}}$. Entonces
$$
\sqrt{T}\,\hat{\boldsymbol\phi} - \sqrt{T}\,\hat{\mathbf{r}} = \hat{\mathbf{R}}^{-1}\big(\mathbf{I} - \hat{\mathbf{R}}\big)\,\sqrt{T}\,\hat{\mathbf{r}} .
$$
Por el teorema de §2.1.6, $\sqrt{T}\,\hat{\mathbf{r}}$ converge en distribución a $\mathcal{N}(\mathbf{0}, \mathbf{I}_k)$. En particular $\hat\rho(h) \to 0$ en probabilidad para $h = 1, \dots, k$, de modo que $\hat{\mathbf{R}} \to \mathbf{I}$ y, como invertir es una función continua cerca de $\mathbf{I}$, $\hat{\mathbf{R}}^{-1}(\mathbf{I} - \hat{\mathbf{R}}) \to \mathbf{0}$ en probabilidad. Por Slutsky, el lado derecho tiende a cero en probabilidad, y $\sqrt{T}\,\hat{\boldsymbol\phi}$ tiene el mismo límite que $\sqrt{T}\,\hat{\mathbf{r}}$. $\blacksquare$

Por lo tanto, $\mathbb{P}(|\hat\alpha(k)| \le 1.96/\sqrt{T}) \to 0.95$. La primera fila de la figura de §2.3.5 lo muestra en una simulación.

### 2.3.5 Ejemplos

**Ruido blanco.** Todas las covarianzas con el pasado son cero, así que $\boldsymbol{\gamma}_k = \mathbf{0}$, $\boldsymbol{\phi}_k = \mathbf{0}$ y $\alpha(k) = 0$ para todo $k \ge 1$.

**Cada valor depende del anterior**, $Y_t = \phi Y_{t-1} + \varepsilon_t$ con $|\phi| < 1$. Aquí $\phi$ es el coeficiente de la ecuación, y $\boldsymbol{\Gamma}_k$ es invertible si $\sigma^2 > 0$ (§2.3.2, parte (a)). Ya sabemos que $\alpha(1) = \rho(1) = \phi$. Para $k \ge 2$, el candidato $\phi\, Y_{t-1}$ (coeficientes $(\phi, 0, \dots, 0)$) cumple las condiciones de primer orden de la proyección sobre $Y_{t-1}, \dots, Y_{t-k}$: su error es $Y_t - \phi Y_{t-1} = \varepsilon_t$, con media cero y no correlacionado con todos los valores pasados. Por unicidad, $L(Y_t \mid 1, Y_{t-1}, \dots, Y_{t-k}) = \phi\, Y_{t-1}$ y
$$
\alpha(1) = \phi, \qquad \alpha(k) = 0 \ \text{ para } k \ge 2.
$$
La ACF, $\phi^h$, nunca llega a cero; la PACF se apaga después del primer rezago. Lo que la ACF ve en rezagos lejanos es correlación indirecta, transmitida paso a paso por los intermedios.

**Choque actual más parte del anterior**, $Y_t = \varepsilon_t + \theta\,\varepsilon_{t-1}$ con $\varepsilon_t$ ruido blanco. Por bilinealidad,
$$
\begin{aligned}
\gamma(0) &= (1 + \theta^2)\sigma^2, \\
\gamma(1) &= \operatorname{Cov}(\varepsilon_t + \theta\varepsilon_{t-1}, \varepsilon_{t-1} + \theta\varepsilon_{t-2}) = \theta\sigma^2, \\
\gamma(h) &= 0 \ \text{ si } |h| \ge 2,
\end{aligned}
$$
porque para $|h| \ge 2$ los dos valores no comparten ningún choque. Entonces $\rho(1) = \theta/(1 + \theta^2)$ y $\rho(h) = 0$ para $h \ge 2$: aquí es la ACF la que se apaga.

*La relación con §2.1.3.* Esta es justo la forma de ACF que estudiamos allí. De $(1 - |\theta|)^2 \ge 0$ sale $2|\theta| \le 1 + \theta^2$, así que $|\rho(1)| \le \frac12$, con igualdad si $\theta = \pm 1$. Y todo $r$ con $0 < |r| \le \frac12$ se alcanza: $\theta/(1 + \theta^2) = r$ equivale a $r\theta^2 - \theta + r = 0$, que tiene raíces reales porque $1 - 4r^2 \ge 0$. Con eso queda probada la suficiencia que §2.1.3 dejó pendiente.

La PACF, en cambio, no se apaga nunca.

**Proposición.** Si $\theta \ne 0$ y $\sigma^2 > 0$, para todo $k \ge 1$
$$
\alpha(k) = \frac{(-1)^{k+1}\rho(1)^k}{\det \mathbf{R}_k} \ne 0, \qquad \mathbf{R}_k = [\rho(i-j)]_{i,j=1}^k ,
$$
y si $|\theta| \ne 1$, $\ \alpha(k) = -\dfrac{(-\theta)^k (1 - \theta^2)}{1 - \theta^{2(k+1)}}$.

*Demostración.* Escribimos $r = \rho(1)$. $\mathbf{R}_k$ tiene unos en la diagonal, $r$ en las dos diagonales vecinas y ceros en lo demás.

*Paso 1: regla de Cramer.* $\alpha(k)$ es la última entrada de la solución de $\mathbf{R}_k \boldsymbol\phi = (r, 0, \dots, 0)^\top$, que es $\det \mathbf{M}/\det\mathbf{R}_k$, donde $\mathbf{M}$ es $\mathbf{R}_k$ con la última columna cambiada por $(r, 0, \dots, 0)^\top$. Desarrollando $\det\mathbf{M}$ por esa columna solo queda la entrada $(1, k)$, con signo $(-1)^{1+k}$. Su menor se forma con las filas $2, \dots, k$ y las columnas $1, \dots, k - 1$ de $\mathbf{R}_k$: es triangular superior con $r$ en toda la diagonal, y su determinante es $r^{k-1}$. Luego $\det\mathbf{M} = (-1)^{k+1} r^k$.

*Paso 2: el determinante.* Como $\gamma(h) = 0$ para $|h| \ge 2$, el lema de §2.3.2 (parte (b)) dice que $\mathbf{R}_k$ es definida positiva y $\det\mathbf{R}_k > 0$. Con eso $\alpha(k) \ne 0$. Para la forma cerrada, sea $\Delta_k = \det\mathbf{R}_k$, con $\Delta_0 = \Delta_1 = 1$. Desarrollando por la última fila, $\Delta_k = \Delta_{k-1} - r^2 \Delta_{k-2}$. La solución es
$$
\Delta_k = \frac{1 - \theta^{2(k+1)}}{(1 - \theta^2)(1 + \theta^2)^k} .
$$
Da $1$ en $k = 0$ y en $k = 1$; y si vale para $k - 1$ y $k - 2$, multiplicando la recursión por $(1 - \theta^2)(1 + \theta^2)^k$ y usando $r^2(1 + \theta^2)^2 = \theta^2$,
$$
(1 + \theta^2)(1 - \theta^{2k}) - \theta^2 (1 - \theta^{2(k-1)}) = 1 - \theta^{2k+2} .
$$
Sustituyendo $r^k = \theta^k/(1 + \theta^2)^k$ y $\Delta_k$ en la primera fórmula sale la segunda. $\blacksquare$

Con $\theta = 0.8$: $\alpha(1) = 0.8/1.64 \approx 0.49$, $\alpha(2) \approx -0.31$, $\alpha(3) \approx 0.22$, $\alpha(4) \approx -0.17$: signos alternados y un tamaño que se encoge como $0.8^k$. Con $k = 2$ se recupera la fórmula de §2.3.4, $\alpha(2) = -\rho(1)^2/(1 - \rho(1)^2)$.

La intuición, para $|\theta| < 1$: el choque $\varepsilon_{t-1}$ que comparten $Y_t$ y $Y_{t-1}$ no se observa, y para recuperarlo hace falta todo el pasado. Despejando $n$ veces, $\varepsilon_{t-1} = Y_{t-1} - \theta Y_{t-2} + \theta^2 Y_{t-3} - \dots + (-\theta)^{n-1} Y_{t-n} + (-\theta)^n \varepsilon_{t-1-n}$, y el resto tiene varianza $\theta^{2n}\sigma^2 \to 0$. Cada rezago agrega un poco de información directa.

![ACF y PACF lado a lado en tres procesos simulados](acf_pacf_simulados.png)

La figura muestra los tres procesos con $T = 300$, sus ACF y PACF muestrales (barras) y las teóricas (marcas negras). La moraleja: **la ACF y la PACF son resúmenes distintos de la misma información** (de hecho, la PACF se calcula a partir de la ACF), y cada una hace visible algo que la otra esconde.

**La caminata aleatoria.** No es estacionaria, así que su PACF teórica no está definida, pero la muestral siempre se puede calcular. Sin drift y con choques normales, el teorema de §2.2.5 da $\hat\alpha(1) = \hat\rho(1) \to 1$ en probabilidad. Para los demás rezagos solo damos una *heurística*: la proyección de $Y_t$ sobre $Y_{t-1}, \dots, Y_{t-k}$, calculada con las covarianzas de esos instantes, es $Y_{t-1}$ (más el drift), porque su error $\varepsilon_t$ no está correlacionado con el pasado; los rezagos 2 en adelante no agregan nada. En la figura, $\hat\alpha(1) \approx 1$ y lo demás queda dentro o cerca de la banda.

![ACF y PACF muestrales de una caminata](caminata_pacf.png)

### 2.3.6 ¿Y si importan los rezagos 1, 2 y 365?

Una pregunta natural con datos diarios: si la serie depende de los dos días anteriores y también del mismo día del año pasado, ¿hay que incluir todos los rezagos hasta el 365? **No: basta con los que importan.** Lo vemos con un proceso estacionario de media cero,
$$
Y_t = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + \phi_{365} Y_{t-365} + \varepsilon_t,
$$
con $\phi_1 = 0.5$, $\phi_2 = 0.2$ y $\phi_{365} = 0.25$, donde $\varepsilon_t$ es ruido blanco con varianza $\sigma^2 > 0$ y no está correlacionado con el pasado de $Y$.

*¿Existe?* **Teorema (citado; Brockwell y Davis, 1991, sec. 3.1).** Si $\{\varepsilon_t\}_{t\in\mathbb{Z}}$ es ruido blanco y $\sum_{j=1}^p |\phi_j| < 1$, la ecuación $Y_t = \sum_{j=1}^p \phi_j Y_{t-j} + \varepsilon_t$ tiene una única solución débilmente estacionaria, y en ella $\varepsilon_t$ no está correlacionado con $Y_{t-1}, Y_{t-2}, \dots$ Aquí la suma es $0.95$. Es consecuencia de su teorema 3.1.1, que pide que el polinomio $1 - \sum_{j=1}^p \phi_j z^j$ no se anule en ningún número complejo con $|z| \le 1$: ahí $\big|\sum_j \phi_j z^j\big| \le \sum_j |\phi_j|\,|z|^j \le \sum_j |\phi_j| < 1$. (La condición es suficiente, no necesaria; con $p = 1$ es la de §2.1.2.) Por la parte (a) del lema de §2.3.2, todas las $\boldsymbol{\Gamma}_k$ son invertibles.

**Los rezagos intermedios tienen coeficiente cero.** Proyectemos $Y_t$ sobre $Y_{t-1}, \dots, Y_{t-k}$ con $k \ge 365$. El candidato $\phi_1 Y_{t-1} + \phi_2 Y_{t-2} + \phi_{365} Y_{t-365}$ es una combinación lineal de esos rezagos y su error es $\varepsilon_t$, con media cero y no correlacionado con ninguno. Cumple las condiciones de primer orden de §1.4.8 y, por unicidad, **es** la proyección. Los coeficientes de los rezagos 3 a 364 son cero, y leyendo el último coeficiente (§2.3.3),
$$
\alpha(365) = \phi_{365} = 0.25, \qquad \alpha(k) = 0 \ \text{ para } k > 365 .
$$

![ACF y PACF teóricas con rezagos 1, 2 y 365](rezago365.png)

La ACF tiene un bulto completo alrededor de 365 ($\rho(365) = 0.56$, $\rho(364) = 0.46$), porque el parecido con hace un año se transmite a los días vecinos. La PACF tiene barras en 1 y 2, casi nada entre 3 y 330 (menos de $0.001$) y un pico de $0.25$ en 365. Pero no es cero justo antes de 365.

**Primera trampa: la barra en $k$ no es el coeficiente del modelo final.** $\alpha(364) = 0.13$, aunque el coeficiente de $Y_{t-364}$ es cero. No hay contradicción: $\alpha(364)$ es el último coeficiente de la proyección sobre **364** rezagos, que todavía no incluye al 365. Calculémoslo. Sea $P$ la proyección sobre $Y_{t-1}, \dots, Y_{t-364}$. Como $P$ es lineal, deja iguales a $Y_{t-1}$ y $Y_{t-2}$ y anula a $\varepsilon_t$,
$$
P(Y_t) = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + \phi_{365}\, P(Y_{t-365}).
$$
Hace falta $P(Y_{t-365})$: proyectar un valor sobre los 364 que le **siguen**. Por la simetría en el tiempo de §2.3.3, a igual distancia sus coeficientes son los mismos que al proyectar un valor sobre los 364 que le preceden. Llamemos $c_j$ al coeficiente de $Y_{t-j}$ en $P(Y_t)$. En $P(Y_{t-365})$, el valor a distancia 1 de $Y_{t-365}$ es $Y_{t-364}$ y tiene coeficiente $c_1$; el valor a distancia 364 es $Y_{t-1}$ y tiene coeficiente $c_{364}$. Los coeficientes de una proyección son únicos, porque $\boldsymbol{\Gamma}_{364}$ es invertible. Igualando los de $Y_{t-364}$ y los de $Y_{t-1}$ en la ecuación de arriba:
$$
c_{364} = \phi_{365}\, c_1, \qquad c_1 = \phi_1 + \phi_{365}\, c_{364}.
$$
Sustituyendo la segunda en la primera, $c_{364} = \phi_{365}\phi_1 + \phi_{365}^2\, c_{364}$, y como $\alpha(364) = c_{364}$,
$$
\alpha(364) = \frac{\phi_1\, \phi_{365}}{1 - \phi_{365}^2} = \frac{0.5 \cdot 0.25}{1 - 0.0625} \approx 0.133 .
$$
El 364 toma parte del efecto del 365, porque es su vecino y se le parece. En cuanto el 365 entra, su coeficiente se vuelve cero. Por la misma razón, $\alpha(1) = 0.77$ y no $0.5$: con un solo rezago, el de ayer carga con el efecto de los demás. **Un grupo de barras que crece hasta un rezago con sentido y se corta de golpe apunta a ese rezago, no a todo el grupo.**

![El rezago 364 y el caso de Melbourne](rezago365_trampas.png)

**Segunda trampa: un pico en la ACF no implica dependencia directa.** En la temperatura de Melbourne, $\hat\rho(365) = 0.48$, pero $\hat\alpha(365) = -0.02$, dentro de la banda $\pm 0.03$. El parecido con hace un año existe, pero los rezagos anteriores ya dicen en qué época del año estamos, y el dato de hace exactamente 365 días no agrega información lineal. Compáralo con el proceso simulado, donde la ACF también es alta en 365 pero la PACF tiene un pico claro.

**¿Y por qué no incluir los 365, por si acaso?** Porque hay que estimarlos. Supongamos que estimamos por mínimos cuadrados $p$ coeficientes con $n$ observaciones, $\hat{\boldsymbol\beta} = (\mathbf{X}^\top\mathbf{X})^{-1}\mathbf{X}^\top\mathbf{y}$, y que los verdaderos son $\boldsymbol\beta$ (muchos de ellos cero). Para un dato nuevo con regresores $\mathbf{x}$, el error de pronóstico es
$$
y - \mathbf{x}^\top\hat{\boldsymbol\beta} = \varepsilon - \mathbf{x}^\top(\hat{\boldsymbol\beta} - \boldsymbol\beta).
$$
Primero un caso ideal, donde la cuenta es exacta.

**Proposición (regresores normales independientes).** Sean $y_i = \mathbf{x}_i^\top\boldsymbol\beta + \varepsilon_i$, $i = 1, \dots, n$, con $\mathbf{x}_i$ i.i.d. $\mathcal{N}(\mathbf{0}, \boldsymbol\Sigma)$ de dimensión $p$, $\boldsymbol\Sigma$ invertible, y $\varepsilon_i$ i.i.d. con media $0$ y varianza $\sigma^2$, independientes de los regresores. Sea $(\mathbf{x}, y)$ un dato nuevo del mismo modelo, independiente de los anteriores. Si $n > p + 1$,
$$
\mathbb{E}\big[(y - \mathbf{x}^\top\hat{\boldsymbol\beta})^2\big] = \sigma^2\Big(1 + \frac{p}{n - p - 1}\Big).
$$

*Demostración.*

1. *Separar.* $\varepsilon$ es independiente de $\mathbf{x}$ y de $\hat{\boldsymbol\beta}$ y tiene media cero, así que el error cuadrático medio es $\sigma^2 + \mathbb{E}\big[(\mathbf{x}^\top(\hat{\boldsymbol\beta} - \boldsymbol\beta))^2\big]$.
2. *Fijar los regresores.* $\hat{\boldsymbol\beta} - \boldsymbol\beta = (\mathbf{X}^\top\mathbf{X})^{-1}\mathbf{X}^\top\boldsymbol\varepsilon$ tiene, dado $\mathbf{X}$, media cero y covarianza $\sigma^2(\mathbf{X}^\top\mathbf{X})^{-1}$. Como $\mathbb{E}[\mathbf{x}\mathbf{x}^\top] = \boldsymbol\Sigma$ y $\mathbf{b}^\top\boldsymbol\Sigma\,\mathbf{b} = \operatorname{tr}(\boldsymbol\Sigma\,\mathbf{b}\mathbf{b}^\top)$, el segundo término es $\sigma^2\,\mathbb{E}\big[\operatorname{tr}\big(\boldsymbol\Sigma(\mathbf{X}^\top\mathbf{X})^{-1}\big)\big]$.
3. *Reducir a $\boldsymbol\Sigma = \mathbf{I}$.* Escribiendo $\mathbf{x}_i = \boldsymbol\Sigma^{1/2}\mathbf{z}_i$ con $\mathbf{z}_i \sim \mathcal{N}(\mathbf{0}, \mathbf{I}_p)$, $\operatorname{tr}\big(\boldsymbol\Sigma(\mathbf{X}^\top\mathbf{X})^{-1}\big) = \operatorname{tr}\big((\mathbf{Z}^\top\mathbf{Z})^{-1}\big)$. Las $p$ entradas diagonales tienen la misma distribución, porque las columnas de $\mathbf{Z}$ son intercambiables. Basta la primera.
4. *Una entrada diagonal.* Por la inversa por bloques, la entrada $(1,1)$ de $(\mathbf{Z}^\top\mathbf{Z})^{-1}$ es $1/\text{SCR}$, donde SCR es la suma de cuadrados de los residuos al proyectar la primera columna sobre las otras $p - 1$. Fijas estas, es la longitud al cuadrado de un vector $\mathcal{N}(\mathbf{0}, \mathbf{I}_n)$ proyectado en un subespacio de dimensión $\nu = n - p + 1$: una $\chi^2_\nu$. Con su densidad, proporcional a $x^{\nu/2 - 1}e^{-x/2}$,
$$
\mathbb{E}\Big[\frac{1}{\chi^2_\nu}\Big] = \frac{2^{\nu/2 - 1}\,\Gamma(\nu/2 - 1)}{2^{\nu/2}\,\Gamma(\nu/2)} = \frac{1}{\nu - 2} = \frac{1}{n - p - 1} \qquad (\nu > 2),
$$
donde aquí $\Gamma$ es la función gamma. Sumando las $p$ entradas, $\frac{p}{n - p - 1}$. $\blacksquare$

**Cada coeficiente cuesta cerca de $\sigma^2/n$, sirva o no:** con $p$ fijo y $n \to \infty$, $n \cdot \frac{p}{n-p-1} \to p$, y el error es $\sigma^2(1 + p/n)$ salvo términos de orden $1/n^2$.

**¿Y con rezagos?** Los renglones de $\mathbf{X}$ son ventanas de la misma serie, que no son independientes, así que la proposición es una referencia, no un teorema para este caso. Lo que se sabe es asintótico. **Teorema (citado; Hayashi, 2000, proposición 2.1 y sec. 2.6, que trata el caso de varianza condicional constante).** Sean $\mathbf{x}_t$ los regresores, con $(y_t, \mathbf{x}_t)$ estrictamente estacionario y ergódico (es decir, los promedios temporales de cualquier función con media finita convergen a su esperanza) y $\boldsymbol\Sigma = \mathbb{E}[\mathbf{x}_t\mathbf{x}_t^\top]$ invertible. Si $\mathbf{x}_t\varepsilon_t$ es una diferencia de martingala con segundos momentos finitos y $\mathbb{E}[\varepsilon_t^2 \mid \mathbf{x}_t] = \sigma^2$, entonces, con $p$ fijo, $\sqrt{n}\,(\hat{\boldsymbol\beta} - \boldsymbol\beta) \to \mathcal{N}(\mathbf{0}, \sigma^2\boldsymbol\Sigma^{-1})$ en distribución. Si se sustituye $\operatorname{Var}(\hat{\boldsymbol\beta})$ por $\frac{\sigma^2}{n}\boldsymbol\Sigma^{-1}$ en el paso 2 (*heurística*: convergencia en distribución no implica convergencia de varianzas), sale otra vez $\sigma^2\operatorname{tr}(\boldsymbol\Sigma\boldsymbol\Sigma^{-1})/n = \sigma^2 p/n$.

Con 10 años de datos diarios quedan $n = 3650 - 365 = 3285$ observaciones útiles. La aproximación $p/n$ da $365/3285 \approx 0.11$ y la fórmula del caso ideal, $\frac{365}{3285 - 366} \approx 0.125$. (La constante agrega apenas cerca de $1/n$.)

![Error en datos nuevos según los rezagos usados](costo_rezagos.png)

La simulación (20 series; 10 años para estimar y otros 10 para evaluar; $\sigma^2 = 1$) da un error de $1.005$ con los rezagos 1, 2 y 365, y de $1.133$ con los 365: **13 % más**. Se parece al 12.5 % del caso ideal; el 11 % de $p/n$ se queda corto porque $p$ no es pequeño frente a $n$. Omitir el 365 cuesta $1.150$: incluir todo por si acaso es casi tan caro como no haber visto el rezago importante. En cambio, agregar los rezagos 3 a 30 cuesta poco, $1.013$. El problema no es tener algún rezago de más, sino cientos.

**En la práctica.** Los candidatos son dos grupos: los primeros rezagos, hasta donde la PACF se apague, y los del calendario (7 y 365 en datos diarios, 12 en mensuales) con un vecino o dos si la PACF lo pide. Si revisas 365 barras, espera unas $0.05 \cdot 365 \approx 18$ fuera de la banda por azar; una barra en el rezago 213 no es un hallazgo.

## Tema 2.4 Leer la ACF y la PACF

Con las herramientas completas, practicamos con series simuladas, donde sabemos la respuesta, y luego con reales. Una advertencia para todo el tema: la ACF y la PACF muestrales **siempre se pueden calcular**, pero solo estiman $\rho$ y $\alpha$ cuando la serie es estacionaria. Con tendencia o estacionalidad, lo que se ve son huellas de esas estructuras, y conviene reconocerlas.

### 2.4.1 Tendencia

Consideremos una recta pura $y_t = a + b\,t$, $b \ne 0$, $t = 1, \dots, T$, sin ruido. Su ACF muestral no depende de $a$ ni de $b$ (centrar quita $a$, y $b$ se cancela en el cociente), así que tomamos $y_t = t$, con $\bar y = (T + 1)/2$. La llamamos $\lambda_T(h)$. Fijemos $c \in [0, 1)$ y $h = \lfloor cT \rfloor$. Dividiendo numerador y denominador entre $T^3$, son sumas de Riemann en la variable $x = t/T - 1/2$, y cuando $T \to \infty$
$$
\lambda_T(h) = \frac{\sum_{t=1}^{T-h}(t - \bar y)(t + h - \bar y)}{\sum_{t=1}^{T}(t - \bar y)^2} \;\longrightarrow\; \frac{\int_{-1/2}^{1/2 - c} x\,(x + c)\, dx}{\int_{-1/2}^{1/2} x^2\, dx},
$$
con error $O(1/T)$, porque los integrandos son polinomios.
El denominador vale $1/12$. Para el numerador, una primitiva de $x^2 + c\,x$ es $x^3/3 + c\,x^2/2$:
$$
\begin{aligned}
\int_{-1/2}^{1/2 - c} (x^2 + c\,x)\, dx &= \frac{(1/2 - c)^3 + 1/8}{3} + \frac{c}{2}\Big((1/2 - c)^2 - \frac14\Big) \\
&= \frac{1}{3}\Big(\frac14 - \frac{3c}{4} + \frac{3c^2}{2} - c^3\Big) + \frac{c}{2}\big(c^2 - c\big) \\
&= \frac{1}{12} - \frac{c}{4} + \frac{c^2}{2} - \frac{c^3}{3} - \frac{c^2}{2} + \frac{c^3}{2} = \frac{1}{12} - \frac{c}{4} + \frac{c^3}{6},
\end{aligned}
$$
usando $(1/2 - c)^3 = 1/8 - 3c/4 + 3c^2/2 - c^3$. Multiplicando por 12 y escribiendo $c = h/T$,
$$
\lambda_T(h) = 1 - 3\,\frac{h}{T} + 2\Big(\frac{h}{T}\Big)^3 + O\Big(\frac1T\Big).
$$
Una tendencia produce una ACF muestral que empieza en 1 y baja **casi en línea recta**, con pendiente $3/T$: en el rezago $T/10$ todavía vale $0.70$. No dice nada sobre dependencia entre choques; es solo que los valores de la primera parte de la muestra están todos de un lado de $\bar y$ y los de la segunda parte, del otro.

Con ruido hay que decir qué tan lejos queda la ACF muestral de esa curva. Sea $w = \frac{1}{T}\sum_{t=1}^T (bt - b\bar t)^2 = b^2 (T^2 - 1)/12$ la varianza muestral de la recta.

**Proposición.** Sea $y_t = a + b\,t + \varepsilon_t$ con $\varepsilon_t$ i.i.d., media $0$, varianza $\sigma^2 > 0$ y $\mathbb{E}[\varepsilon_t^4] < \infty$. Para $1 \le h < T$, con una constante en el error que no depende de $h$ ni de $b$,
$$
\hat\rho(h) = \frac{w}{w + \sigma^2}\;\lambda_T(h) + O_p\Big(\frac{1}{\sqrt{T}}\Big).
$$

*Demostración.* Sea $m_t = b(t - \bar t)$, con $\sum_t m_t = 0$ y $\sum_t m_t^2 = Tw$. Como $y_t - \bar y = m_t + (\varepsilon_t - \bar\varepsilon)$, el producto en el numerador se abre en cuatro sumas:

- *Recta por recta:* $Tw\,\lambda_T(h)$.
- *Recta por ruido (dos sumas):* tienen la forma $\sum_t c_t(\varepsilon_t - \bar\varepsilon)$, donde los $c_t$ son valores de $m$ y ceros. Es igual a $\sum_t (c_t - \bar c)\varepsilon_t$, con media cero y varianza $\sigma^2\sum_t(c_t - \bar c)^2 \le \sigma^2 T w$. Divididas entre $T(w + \sigma^2)$ tienen desviación estándar a lo más $\frac{\sigma\sqrt{w}}{(w + \sigma^2)\sqrt{T}} \le \frac{1}{2\sqrt{T}}$, porque $2\sigma\sqrt{w} \le w + \sigma^2$.
- *Ruido por ruido:* es $T$ veces la autocovarianza muestral de $\varepsilon$. Por el paso 1 de §2.1.6, $\operatorname{Var}(T S_h) = (T-h)\sigma^4 \le T\sigma^4$ para todo $h$, así que $T S_h = O_p(\sqrt{T})$. Restar la media agrega $-(T+h)\,\bar\varepsilon^2 + \bar\varepsilon R_h$ (la identidad de §2.1.5, con $R_h$ la suma de los primeros $h$ y los últimos $h$ choques). Como $h < T$ y, igual que en el paso 2 de §2.1.6, $\operatorname{Var}(R_h) \le (2h)^2\sigma^2$, las cotas no dependen de $h$:
$$
\mathbb{E}\big|(T+h)\,\bar\varepsilon^2\big| = \frac{(T+h)\,\sigma^2}{T} \le 2\sigma^2, \qquad \mathbb{E}\big|\bar\varepsilon R_h\big| \le \frac{\sigma}{\sqrt{T}}\cdot 2h\sigma \le 2\sigma^2\sqrt{T} .
$$
  Por Markov, la suma completa es $O_p(\sqrt{T})$. Dividida entre $T(w + \sigma^2) \ge T\sigma^2$ es $O_p(1/\sqrt{T})$.

En el denominador pasa lo mismo con $h = 0$: $Tw$, un término cruzado del mismo tamaño y $\sum_t(\varepsilon_t - \bar\varepsilon)^2 = T\sigma^2 + O_p(\sqrt{T})$, donde se usa el cuarto momento, porque $\operatorname{Var}(\sum_t \varepsilon_t^2) \le T\,\mathbb{E}[\varepsilon_t^4]$. Dividiendo ambos entre $T(w + \sigma^2)$, el numerador es $\frac{w}{w+\sigma^2}\lambda_T(h) + O_p(1/\sqrt{T})$ y el denominador $1 + O_p(1/\sqrt{T})$.

Falta dividir. Sean $a = \frac{w}{w+\sigma^2}\lambda_T(h)$ y $X$, $Y$ los dos errores, ambos $O_p(1/\sqrt{T})$. Entonces
$$
\frac{a + X}{1 + Y} - a = \frac{X - a\,Y}{1 + Y} = O_p\Big(\frac{1}{\sqrt{T}}\Big),
$$
porque $|a| \le 1$ (por Cauchy–Schwarz, $|\lambda_T(h)| \le 1$) y $1/(1 + Y) = O_p(1)$, ya que $Y \to 0$ en probabilidad. $\blacksquare$

En la práctica se lee así:
$$
\hat\rho(h) \approx \frac{w}{w + \sigma^2}\Big(1 - 3\,\frac{h}{T} + 2\Big(\frac{h}{T}\Big)^3\Big), \qquad \text{con error de tamaño } 1/\sqrt{T}.
$$
Como $w$ crece con $T^2$, para una pendiente fija el factor tiende a 1: con suficientes datos, cualquier tendencia acaba por dominar la ACF muestral.

El factor es la fracción de la variación de la muestra que se debe a la tendencia.

![Patrones de tendencia y estacionalidad en series simuladas](patrones.png)

En la primera fila, $y_t = 0.05\,t + \varepsilon_t$ con $T = 144$: $w = 0.0025 \cdot 20735/12 \approx 4.32$, el factor es $4.32/5.32 \approx 0.81$ y la línea punteada sigue a la ACF muestral. La PACF muestral tiene un primer valor grande y unos pocos más: dice "el valor de ayer explica casi todo", que en una tendencia es cierto (ayer y hoy están en el mismo punto de la recta).

Tendencia y caminata aleatoria (§2.2.5) dejan **la misma huella** en la ACF muestral: empieza cerca de 1 y decae lento, casi en línea recta. La ACF del nivel no las distingue; §2.2.9 muestra una pista en la ACF de las diferencias.

### 2.4.2 Estacionalidad

Consideremos $y_t = A\cos(\omega t) + \varepsilon_t$ con $A \ne 0$ y $\omega = 2\pi/m$: un patrón que se repite cada $m$ periodos más ruido. **No es estacionario:** su media $\mu_t = A\cos(\omega t)$ cambia con $t$. Igual que con la tendencia, la ACF muestral no estima una $\rho(h)$, sino que muestra la huella de $\mu_t$.

**Lema.** Si $\omega$ no es múltiplo de $\pi$, para todo $n$ y todo $\psi$, $\ \Big|\sum_{t=1}^n \cos(2\omega t + \psi)\Big| \le \dfrac{1}{|\sin\omega|}$.

*Demostración.* Es la parte real de $e^{i\psi}\sum_{t=1}^n e^{2i\omega t}$, una suma geométrica con razón $e^{2i\omega} \ne 1$. Su módulo es $\Big|\frac{e^{2i\omega n} - 1}{e^{2i\omega} - 1}\Big| = \Big|\frac{\sin(n\omega)}{\sin\omega}\Big| \le \frac{1}{|\sin\omega|}$, porque $|e^{2ix} - 1| = 2|\sin x|$. $\blacksquare$

La condición pide $m > 2$. El periodo $m$ no tiene que ser entero: si no lo es, el máximo de la ACF cae entre los dos rezagos enteros vecinos.

**Proposición.** Sean $m > 2$ y $\varepsilon_t$ i.i.d. con media $0$, varianza $\sigma^2$ y $\mathbb{E}[\varepsilon_t^4] < \infty$. Para $1 \le h < T$, con una constante en el error que no depende de $h$,
$$
\hat\rho(h) = \frac{T - h}{T}\cdot\frac{A^2/2}{A^2/2 + \sigma^2}\, \cos\Big(\frac{2\pi h}{m}\Big) + O_p\Big(\frac{1}{\sqrt{T}}\Big).
$$

*Demostración.* Con la identidad $\cos a \cos b = \frac12[\cos(a - b) + \cos(a + b)]$,
$$
\sum_{t=1}^{T-h}\cos(\omega t)\cos(\omega(t + h)) = \frac{T - h}{2} \cos(\omega h) + \frac12 \sum_{t=1}^{T-h}\cos(2\omega t + \omega h),
$$
y por el lema la última suma está acotada por una constante. El lema, con $\omega/2$ en lugar de $\omega$, también acota $\sum_t \cos(\omega t)$, así que $\bar y = O(1/T) + \bar\varepsilon = O_p(1/\sqrt{T})$ y centrar cambia $\hat\gamma(h)$ en $O_p(1/T)$. Las sumas de coseno por ruido tienen media cero y varianza a lo más $T A^2\sigma^2$, y la de ruido por ruido es $O_p(\sqrt{T})$, como en §2.4.1. Entonces $\hat\gamma(h) = \frac{T-h}{T}\cdot\frac{A^2}{2}\cos(\omega h) + O_p(1/\sqrt{T})$ y, con $h = 0$, $\hat\gamma(0) = \frac{A^2}{2} + \sigma^2 + O_p(1/\sqrt{T})$. Dividiendo ambas entre $\frac{A^2}{2} + \sigma^2$, el cociente tiene la forma $(a + X)/(1 + Y)$ de §2.4.1, con $a = \frac{T-h}{T}\cdot\frac{A^2/2}{A^2/2+\sigma^2}\cos(\omega h)$ y $|a| \le 1$, y la misma cuenta da el resultado. $\blacksquare$

*El caso $m = 2$* es distinto porque $\cos(\pi t) = (-1)^t$ y $\cos^2(\pi t) = 1$, no $\frac12$ en promedio: la misma cuenta da $\hat\rho(h) \approx \frac{T-h}{T}\cdot\frac{A^2}{A^2 + \sigma^2}(-1)^h$.

La ACF muestral de una serie estacional **oscila con el mismo periodo $m$**: es positiva en $h = m, 2m, \dots$ (comparamos enero con enero), negativa en $h = m/2, 3m/2, \dots$ (enero con julio). En la segunda fila de la figura, $A = 2$, $\sigma = 1$, el factor es $2/3$ y la curva punteada, dibujada sin el factor $(T-h)/T$, sigue a las barras y queda un poco por fuera en los rezagos grandes. La PACF muestral tiene valores grandes en los primeros rezagos y después poco: una vez que se conocen los últimos meses, se sabe en qué parte del ciclo estamos.

**Tendencia y estacionalidad juntas** (tercera fila): la ACF muestral es la combinación de las dos huellas, un decaimiento lento con jorobas en los múltiplos de 12. Es lo que veremos en datos reales.

### 2.4.3 Pasajeros aéreos

![ACF y PACF de los pasajeros y de su diferencia](pasajeros_acf.png)

Los 144 meses de pasajeros aéreos tienen tendencia y estacionalidad. Su ACF muestral es la de la tercera fila de la figura anterior: empieza en $0.95$, baja lento y tiene jorobas en 12 ($0.76$) y 24 ($0.53$). La tendencia domina y esconde casi todo lo demás.

La primera diferencia $y_t - y_{t-1}$ quita la tendencia (una recta $a + bt$ se convierte en la constante $b$; la sección 2.2.6 hizo lo mismo con el drift de la caminata). Lo que queda es la estacionalidad, ahora muy visible: $\hat\rho(12) = 0.83$, $\hat\rho(24) = 0.70$, $\hat\rho(36) \approx 0.58$, picos que decaen despacio porque el patrón anual se repite casi igual cada año. En la PACF de la diferencia destaca el rezago 12. Dos cosas que la diferencia **no** arregla: la amplitud del patrón crece con el nivel (§1.1.2), así que la serie diferenciada se abre con el tiempo y no es estacionaria en varianza; y la estacionalidad sigue ahí. Tratarlas es tema de semanas posteriores.

### 2.4.4 Temperatura en Melbourne y manchas solares

![ACF y PACF de la temperatura mínima en Melbourne](melbourne_acf.png)

En la temperatura de Melbourne la estacionalidad es diaria con periodo $m \approx 365$: la ACF muestral es casi un coseno con mínimo cerca de $h = 182$ y máximos en $365$ ($0.48$), $730$ y $1095$, como predice §2.4.2. La amplitud baja con $h$ por el factor $(T - h)/T$ y por la variabilidad entre años. La PACF de los primeros 30 días es grande en el rezago 1 ($0.77$) y tiene varios valores positivos pequeños pero fuera de la banda (la banda es angosta: $T = 3650$). Con muchos datos, hasta dependencias pequeñas son "significativas"; la pregunta práctica es si son grandes.

![ACF y PACF de las manchas solares](manchas_acf.png)

Las manchas solares tienen ciclos **sin periodo fijo** (§1.1.1). Su ACF muestral oscila con un mínimo de $-0.37$ en 63 meses y un máximo de $0.55$ en 125 meses, unos 10.5 años: la duración típica del ciclo. Pero la oscilación se **amortigua** mucho más rápido que en Melbourne, porque los ciclos duran entre 8 y 17 años y al compararlos a 22 o 33 años se desfasan. Un periodo fijo de calendario da oscilaciones que persisten; un ciclo irregular, oscilaciones amortiguadas. La PACF tiene $\hat\alpha(1) = 0.92$ y varios rezagos más fuera de la banda: la dependencia directa no se limita al mes anterior.

### 2.4.5 Dependencia débil: nacimientos diarios

![ACF y PACF de los nacimientos diarios](nacimientos_acf.png)

Los nacimientos diarios de niñas en California en 1959 (365 días, unos 42 por día) parecen ruido alrededor de un nivel, pero no lo son del todo, y el correlograma muestra tres huellas débiles a la vez:

- **Corto plazo:** $\hat\rho(1) = 0.22$, $\hat\rho(2) = 0.15$, $\hat\rho(3) = 0.11$, fuera de la banda $\pm 0.10$. La PACF es $0.22$, $0.11$, $0.06$: casi toda es dependencia directa con el día anterior.
- **Un nivel que se mueve:** a partir de septiembre la serie sube un poco. Una tendencia pequeña basta para que muchas barras de la ACF queden positivas y tarden en entrar a la banda (§2.4.1).
- **Un patrón semanal:** la ACF se sale de la banda en 7, 21 y 28 días (en 14 vale $0.08$ y queda dentro), y la PACF en 7 y 21. Es una estacionalidad con $m = 7$ (§2.4.2), débil frente al ruido diario: el día de la semana importa un poco.

Es un caso más típico que los anteriores: varias dependencias pequeñas y reales, ninguna dominante, que un pronóstico puede aprovechar solo en parte.

### 2.4.6 Sin correlación no es lo mismo que nada que predecir

Volvamos a las diferencias del logaritmo del tipo de cambio de §2.2.7, $r_t$. Su ACF está casi toda dentro de la banda, pero la de sus **cuadrados** $r_t^2$ no: $\hat\rho_{r^2}(1) = 0.22$, $\hat\rho_{r^2}(2) = 0.15$, $\hat\rho_{r^2}(3) = 0.11$.

![ACF de las diferencias y de sus cuadrados](tipo_cambio_cuadrados.png)

Es el ejemplo central de §1.6.3 en datos reales: el signo del cambio de mañana es (linealmente) impredecible, pero su **tamaño** no: después de días agitados vienen días agitados. Las diferencias se parecen a una diferencia de martingala, no a una sucesión i.i.d. Cuidado con la palabra: "diferencia" a secas es la operación $\Delta Y_t = Y_t - Y_{t-1}$; "diferencia de martingala" es el nombre de un tipo de proceso. Coinciden en un caso: los incrementos de una martingala, como la caminata sin drift, son una diferencia de martingala (§2.2.3). Dos consecuencias:

- La ACF solo ve dependencia lineal en la media. Para buscar dependencia en la dispersión, mira la ACF de $r_t^2$ o de $|r_t|$.
- Las bandas $\pm 1.96/\sqrt{T}$ suponen i.i.d. Los cuadrados tienen autocorrelación positiva, que es justo la condición de la advertencia 2 de §2.1.6 para que la banda quede angosta, así que es normal que se salgan algunas barras más de lo esperado, como las 4 de 40 que vimos.

### 2.4.7 Una guía de lectura

| Lo que ves en la ACF muestral | Lectura probable | Qué hacer |
|---|---|---|
| Empieza cerca de 1 y decae lento, casi en línea recta | Tendencia o caminata: la serie no tiene nivel fijo | Diferenciar (o quitar la tendencia) y volver a mirar |
| Oscila con periodo fijo $m$, picos en $m, 2m, \dots$ | Estacionalidad de calendario | Mirar los rezagos estacionales; la serie no es estacionaria |
| Oscilación que se amortigua | Ciclo sin periodo fijo, como las manchas solares (§2.4.4) | — |
| Unos pocos rezagos grandes y luego dentro de la banda | Dependencia de corto plazo | Comparar con la PACF: ¿directa o transmitida? |
| Todo dentro de la banda | Sin dependencia lineal | Revisar la ACF de los cuadrados (§2.4.6); aceptar que una barra de cada 20 se sale por azar |

Y tres hábitos: grafica la serie antes que el correlograma; no leas rezagos mayores que $T/4$; y recuerda que una barra aislada justo en el borde de la banda casi nunca significa algo.

### 2.4.8 Adivina el proceso

La actividad de clase: cinco series de largo 200 y sus correlogramas en otro orden. Intenta emparejarlos antes de seguir.

![Cinco series y cinco pares de correlogramas en desorden](adivina.png)

Conviene empezar por las huellas más claras.

- **C con 1: ruido blanco.** La serie no tiene rachas ni patrón, y todo queda dentro o en el borde de la banda en las dos funciones.
- **E con 2: $Y_t = -0.7\,Y_{t-1} + \varepsilon_t$.** La serie zigzaguea. Su ACF es $(-0.7)^h$, que alterna de signo mientras se apaga (§2.1.2), y la PACF tiene una sola barra, negativa.
- **D con 5: estacionalidad de periodo 12 más ruido.** La ACF oscila con picos en 12 y 24 y no se apaga (§2.4.2).
- **B con 3 y A con 4: la pareja difícil.** A es $Y_t = 0.85\,Y_{t-1} + \varepsilon_t$ y B es una caminata sin drift. Las dos tienen rachas largas y una PACF con una barra grande. La diferencia está en la ACF: la de A cae geométricamente y entra a la banda en el rezago 10 (después queda algo negativa, por el azar de una muestra corta y el sesgo de §2.1.5); la de B baja casi en línea recta y sigue arriba de $0.5$ en el rezago 12 (§2.2.5). También se ve en la serie: A siempre regresa a su media; B se aleja y no tiene por qué volver.

![Cada serie con su correlograma](adivina_respuestas.png)

### 2.4.9 Un caso completo: elegir rezagos para los nacimientos

Usemos todo lo anterior con los nacimientos diarios de §2.4.5. La pregunta es la de la semana: ¿qué días pasados ayudan a explicar el de hoy?

**Paso 0: separar.** Vamos a elegir rezagos mirando los datos. Para saber si la elección sirve, hacen falta datos que no hayamos mirado: reservamos los últimos 90 días, con un split temporal como el de la semana 1 (tema 1.2), y **todo** lo que sigue usa solo los primeros 275.

![Nacimientos: serie, ACF y PACF de los primeros 275 días](caso_mirar.png)

**Paso 1: graficar.** El nivel es de unos 40 nacimientos diarios en los primeros 200 días y sube a unos 48 en los últimos 35 del tramo. Es un aumento de cerca de una desviación estándar, al final y sin una tendencia sostenida. Tratamos la serie como aproximadamente estacionaria, sin diferenciar, pero con una reserva: ese aumento infla un poco las barras de la ACF (§2.2.1).

**Paso 2: ¿hay algo que explicar?** Con $H = 20$, $Q = 54.5$, muy por encima de $31.41$: hay dependencia (§2.1.7).

**Paso 3: ¿dónde?** Con la banda $\pm 1.96/\sqrt{275} = \pm 0.12$, en la ACF se salen 1, 2, 7, 8, 21, 27 y 28. En la PACF quedan solo tres: $\hat\alpha(1) = 0.19$, $\hat\alpha(7) = 0.18$ y $\hat\alpha(21) = 0.24$. Los demás heredaban su correlación.

**Paso 4: elegir.** El rezago 1 es ayer y el 7 es el mismo día de la semana: los dos tienen una razón. El 21 es múltiplo de 7, pero si fuera un efecto semanal esperaríamos ver también el 14, que está dentro de la banda. Además, al revisar 28 barras se espera más de una fuera por azar. Lo dejamos en duda y seguimos con 1 y 7. Estimamos los coeficientes por mínimos cuadrados, que es la proyección lineal de §1.4.8 con promedios muestrales en lugar de esperanzas:
$$
\hat y_t = 24.65 + 0.18\, y_{t-1} + 0.23\, y_{t-7}.
$$

**Paso 5: ¿quedó algo?** Si los rezagos bastan, los residuos deben parecer ruido. Su ACF está dentro de la banda salvo el 21 ($0.17$), y el estadístico de Ljung–Box baja a $Q = 13.3$. Como estimamos dos coeficientes de rezagos, lo comparamos con $\chi^2_{20-2}$, cuyo cuantil $0.95$ es $28.87$ (§2.1.7): no hay evidencia de dependencia hasta el rezago 20 (ese $Q$ no incluye al 21).

![ACF de los residuos y error por conjunto de rezagos](caso_elegir.png)

**Paso 6: evaluar en los 90 días reservados.** Todas las opciones se estiman con las mismas filas.

| Rezagos | ECM en los datos de ajuste | ECM en los 90 días nuevos |
|---|---|---|
| Ninguno (la media) | 56.9 | 44.2 |
| 1 | 54.7 | 39.8 |
| 1 y 7 | 51.7 | 40.4 |
| 1 a 7 | 51.1 | 40.0 |
| 1 a 28 | 42.9 | 58.7 |

Tres lecturas:

- **El pasado ayuda, pero poco.** Con 1 y 7 el error baja cerca de 9 % frente a pronosticar la media. Con autocorrelaciones de $0.2$ no se puede esperar mucho más.
- **Agregar de más hace daño.** En los datos de ajuste, el error siempre baja al agregar rezagos, porque la regresión puede poner en cero los que no sirven y nunca empeora. En datos nuevos, usar 28 rezagos es 33 % **peor** que usar la media. Es el costo de §2.3.6, agravado porque aquí solo hay 247 filas para estimar.
- **No hay un ganador entre los pequeños.** 1, "1 y 7" y "1 a 7" difieren en menos de 2 %, demasiado poco para decidir con 90 días. El rezago 7 mejora el ajuste, pero en estos 90 días no mejora el pronóstico. Entre opciones que empatan, preferimos la más simple que podamos explicar.

El método, en una línea: **graficar, volver estacionaria la serie, ver la ACF, ver la PACF, elegir pocos rezagos con una razón y comprobar en datos que no se usaron.**

### 2.4.10 Repaso: ¿qué falla en cada razonamiento?

1. *"La ACF sale alta en 30 rezagos: necesito 30 rezagos."* La ACF incluye la correlación heredada. En $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$ muchos rezagos salen altos y solo importa uno (§2.3.5). Y si decae casi en línea recta, puede que la serie ni siquiera sea estacionaria (§2.2.5).
2. *"Una barra de 20 se salió de la banda: la serie no es ruido."* En ruido blanco i.i.d. pasa en 57 % de las series. Hay que ver qué tan fuera está, si el rezago tiene sentido y qué dice Ljung–Box (§2.1.6, §2.1.7).
3. *"Las ventas de helado y el precio del dólar tienen correlación $0.8$: uno explica al otro."* Dos series sin nivel fijo pueden correlacionarse sin tener relación. Primero, las diferencias (§2.2.8).
4. *"El drift es la diferencia entre hoy y ayer."* La diferencia es $\Delta Y_t = \delta + \varepsilon_t$ y cambia cada día. El drift es su media, $\delta$, una constante (§2.2.6).
5. *"La ACF es alta en 365: la dependencia directa con hace un año es fuerte."* En Melbourne la ACF es $0.48$ y la PACF $-0.02$ (§2.3.6). Lo directo se lee en la PACF.
6. *"La PACF en 364 está fuera de la banda: ese rezago debe entrar."* Puede ser el eco del 365, que todavía no estaba incluido. Al agregar el 365, su coeficiente puede ser cero (§2.3.6).

## Para pensar

Junto a cada pregunta, dónde está la herramienta para comprobar tu razonamiento.

- Si revuelves al azar el orden de los días de Melbourne, ¿cómo se ve la ACF muestral? ¿Y la PACF? ¿Qué rezago se sale de la banda? *(§2.1.5, datos en orden aleatorio, y §2.1.6, advertencia 1.)*
- Una tienda reporta ventas semanales. ¿En qué rezagos esperas picos de la ACF? ¿Y si las ventas fueran diarias? *(§2.4.2: ¿cuántas semanas tiene un año, exactamente?)*
- ¿Puede existir un proceso estacionario con $\rho(1) = 0.9$ y $\rho(2) = 0$? Hazlo por dos caminos y comprueba que coinciden. *(La fórmula de $\alpha(2)$ de §2.3.4 con $|\alpha(k)| \le 1$, y el determinante de la matriz $3 \times 3$ $[\rho(i-j)]$ con §2.1.3.)*
- La caminata aleatoria sin drift tiene media constante. ¿Por qué eso no basta para que sea estacionaria? *(Las condiciones de §1.6.2 contra los momentos de §2.2.3.)*
- En tu trabajo, ¿qué serie esperarías que se pareciera a una caminata aleatoria? ¿Qué significaría eso para pronosticarla? *(§2.2.3, el mejor pronóstico, y §2.2.9 para distinguirla de una tendencia.)*

## Referencias

- Hyndman, R. J. y Athanasopoulos, G. *Forecasting: Principles and Practice*, 3.ª ed. [otexts.com/fpp3](https://otexts.com/fpp3/), secs. 2.8–2.9 (autocorrelación y ruido blanco) y 9.1 (diferencias y caminata aleatoria).
- Shumway, R. H. y Stoffer, D. S. *Time Series Analysis and Its Applications*, 4.ª ed., Springer, secs. 1.3–1.5 (dependencia, estacionariedad y estimación de la correlación).
- Granger, C. W. J. y Newbold, P. (1974). Spurious regressions in econometrics. *Journal of Econometrics*, 2(2), 111–120 (correlación espuria).
- Ljung, G. M. y Box, G. E. P. (1978). On a measure of lack of fit in time series models. *Biometrika*, 65(2), 297–303.
- Phillips, P. C. B. (1986). Understanding spurious regressions in econometrics. *Journal of Econometrics*, 33(3), 311–340 (límite de la correlación espuria).
- Ernst, P. A., Shepp, L. A. y Wyner, A. J. (2017). Yule's "nonsense correlation" solved! *The Annals of Statistics*, 45(4), 1789–1809.
- Brockwell, P. J. y Davis, R. A. (2016). *Introduction to Time Series and Forecasting*, 3.ª ed., Springer, secs. 1.4 y 2.1 (ACF), 2.4 (ACF muestral y bandas) y 3.2.3 (función parcial).
- Brockwell, P. J. y Davis, R. A. (1991). *Time Series: Theory and Methods*, 2.ª ed., Springer. Es la fuente de casi todos los teoremas citados.
- Hayashi, F. (2000). *Econometrics*, Princeton University Press, cap. 2 (mínimos cuadrados con series de tiempo).

## Datos y figuras

Las figuras se generan con [`figuras.py`](figuras.py) desde la raíz del repo:

```bash
uv run --with polars --with matplotlib site/content/semanas/02-autocorrelacion/figuras.py
```

El script implementa la ACF muestral (§2.1.4) y la PACF muestral por los dos caminos de §2.3.4, y comprueba que coinciden. Fuentes: pasajeros aéreos, temperatura mínima de Melbourne, manchas solares y nacimientos diarios del repositorio público [jbrownlee/Datasets](https://github.com/jbrownlee/Datasets); tipo de cambio peso-dólar diario de [datasets/exchange-rates](https://github.com/datasets/exchange-rates) (datos de la Reserva Federal). Ambos se descargan de un commit fijo. Las simulaciones usan semilla fija.
