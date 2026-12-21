---
title: "2. Autocorrelación"
weight: 2
outputs: [html, slides]
---

[Abrir la presentación →](slides.html)

**Al terminar:** calculas e interpretas la función de autocorrelación (ACF) y la de autocorrelación parcial (PACF) de una serie; demuestras sus propiedades; sabes de dónde salen las bandas $\pm 1.96/\sqrt{T}$ y qué sesgo tiene la ACF muestral; derivas los momentos de la caminata aleatoria y explicas por qué no es estacionaria y qué hace la primera diferencia; y reconoces en un correlograma los patrones de tendencia, estacionalidad y dependencia de corto plazo.

Estas notas acompañan a la presentación y desarrollan cada resultado paso a paso: las diapositivas muestran el enunciado y la figura; aquí está la derivación completa. Usamos sin repetir lo de la semana 1: momentos de un proceso (§1.5), estacionariedad débil (§1.6.2), ruido blanco y diferencias de martingala (§1.6.3), la varianza de una suma (§1.4.2), la matriz de covarianzas semidefinida positiva (§1.4.3) y la proyección lineal (§1.4.8).

## Tema 2.1 Autocovarianza y autocorrelación

En la semana 1 definimos la función de autocovarianza $\gamma(s, t) = \operatorname{Cov}(Y_s, Y_t)$ de cualquier proceso, y vimos que bajo estacionariedad débil solo depende de la distancia $h = |s - t|$. Esta semana la estudiamos como objeto principal: es el resumen de la dependencia temporal que usaremos para todo lo que sigue.

### 2.1.1 Mirar la dependencia: pares rezagados

Antes de las fórmulas, una forma de ver la dependencia. Para un rezago $h$ formamos los pares $(y_{t-h}, y_t)$, $t = h + 1, \dots, T$, y los dibujamos como nube. Si la serie fuera i.i.d., todas las nubes serían redondas; si hay dependencia, la nube se inclina.

![Pares (y_{t-h}, y_t) en la temperatura de Melbourne](rezagos.png)

En la temperatura mínima diaria de Melbourne (3650 días, 1981–1990), la nube de $h = 1$ está muy inclinada (correlación $0.77$): un día frío suele seguir a otro día frío. A una semana sigue inclinada ($0.58$), a un trimestre es redonda ($-0.01$), a medio año se inclina al revés ($-0.51$: seis meses después de un día frío suele hacer calor) y a un año vuelve a ser positiva ($0.53$). Cada nube se resume en un número, su correlación; la ACF es la colección de esos números para todos los rezagos.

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

1. **No depende de $t$.** Es exactamente lo que pide la estacionariedad débil (§1.6.2): $\operatorname{Cov}(Y_s, Y_t)$ depende solo de $s - t$. Sin estacionariedad, $\operatorname{Cov}(Y_{t+h}, Y_t)$ es una función de dos argumentos y "la ACF" no está definida; volveremos a esto con la caminata aleatoria.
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
donde $\varepsilon_t$ no está correlacionado con los valores pasados $Y_{t-1}, Y_{t-2}, \dots$ (el choque de hoy es nuevo). Es el proceso que usamos en la semana 1 para ilustrar la ergodicidad. Supongamos que es débilmente estacionario con media cero (lo es cuando $|\phi| < 1$; aquí lo tomamos como supuesto). Para $h \ge 1$, por bilinealidad,
$$
\gamma(h) = \operatorname{Cov}(Y_t, Y_{t-h}) = \operatorname{Cov}(\phi Y_{t-1} + \varepsilon_t, Y_{t-h}) = \phi\, \operatorname{Cov}(Y_{t-1}, Y_{t-h}) + \underbrace{\operatorname{Cov}(\varepsilon_t, Y_{t-h})}_{0} = \phi\, \gamma(h-1).
$$
Repitiendo, $\gamma(h) = \phi^h \gamma(0)$. Para $\gamma(0)$, la varianza de una suma de dos términos no correlacionados da $\gamma(0) = \phi^2 \gamma(0) + \sigma^2$, de donde $\gamma(0) = \sigma^2/(1 - \phi^2)$, que es positiva solo si $|\phi| < 1$. Por la simetría que probamos abajo, $\gamma(-h) = \gamma(h)$; en resumen,
$$
\rho(h) = \phi^{|h|}.
$$
Con $\phi = 0.8$ la ACF decae geométricamente; con $\phi = -0.8$ alterna de signo: cada valor tiende a estar del lado opuesto de la media que el anterior, y la realización zigzaguea.

![ACF teórica de dos procesos donde cada valor depende del anterior](acf_teorica.png)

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
3. Por Cauchy–Schwarz (§1.4.2), $|\operatorname{Cov}(Y_{t+h}, Y_t)| \le \sqrt{\operatorname{Var}(Y_{t+h})\operatorname{Var}(Y_t)} = \sqrt{\gamma(0)\gamma(0)} = \gamma(0)$. Dividiendo entre $\gamma(0)$ (si $\gamma(0) = 0$ el proceso es constante y no hay nada que probar), $|\rho(h)| \le 1$.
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
Esto es negativo en cuanto $r > \frac{n}{2(n-1)}$, y $\frac{n}{2(n-1)} \to \frac12$. Así que, con esta forma, solo $|r| \le 1/2$ es posible (para $r < 0$ se usa $a_t = 1$). Una "ACF" con $\rho(1) = 0.8$ y nada más es imposible aunque cumpla $|\rho| \le 1$.

![Varianzas negativas: una sucesión que no es ACF](semidefinida.png)

En la figura, a la izquierda la varianza por unidad, $1 - 2\frac{n-1}{n} r$: con $r = 0.8$ se vuelve negativa desde $n = 3$; con $r = 0.5$ se acerca a cero sin cruzarlo. A la derecha, los eigenvalores de la matriz $12 \times 12$ $[\rho(i-j)]$: con $r = 0.8$ hay eigenvalores negativos, que es otra forma de decir que existe un $\mathbf{a}$ con $\mathbf{a}^\top \boldsymbol{\Gamma}\, \mathbf{a} < 0$.

El recíproco también es cierto, aunque no lo demostramos: **toda función $\gamma$ simétrica y semidefinida positiva es la autocovarianza de algún proceso estacionario** (de hecho, de uno gaussiano, por la construcción de §1.4.4 y las distribuciones finito-dimensionales de §1.3.2). Simetría y semidefinición positiva caracterizan exactamente a las autocovarianzas.

### 2.1.4 La ACF muestral

Con una sola realización $y_1, \dots, y_T$ estimamos $\gamma$ y $\rho$ con promedios temporales, que es lo que justifica la ergodicidad (§1.6.4). Con $\bar y = \frac{1}{T}\sum_{t=1}^T y_t$,

$$
\hat\gamma(h) = \frac{1}{T} \sum_{t=1}^{T-h} (y_{t+h} - \bar y)(y_t - \bar y), \qquad \hat\rho(h) = \frac{\hat\gamma(h)}{\hat\gamma(0)}, \qquad 0 \le h < T,
$$

y $\hat\gamma(-h) = \hat\gamma(h)$. La gráfica de $\hat\rho(h)$ contra $h$ se llama **correlograma**.

![El correlograma de Melbourne junta todas las nubes](correlograma.png)

Cada barra del correlograma es la correlación de una nube de pares rezagados de §2.1.1 (los puntos rojos son las cinco nubes que dibujamos). En Melbourne, la ACF muestral dibuja una onda con periodo de un año; la sección 2.4 explica por qué.

**¿Por qué dividir entre $T$ y no entre $T - h$?** La suma tiene $T - h$ términos, así que dividir entre $T - h$ parecería más natural. Dividimos entre $T$ porque así **la ACF muestral hereda la propiedad 4**: para todo $n$, la matriz $\hat{\boldsymbol{\Gamma}}_n = [\hat\gamma(i - j)]_{i,j=1}^n$ es semidefinida positiva.

*Demostración.* Sea $d_t = y_t - \bar y$ para $t = 1, \dots, T$ y $d_t = 0$ fuera de ese rango. Entonces, para cualquier $h$, $\hat\gamma(h) = \frac{1}{T}\sum_{t \in \mathbb{Z}} d_{t+h}\, d_t$, porque los términos agregados son cero. Para $\mathbf{a} \in \mathbb{R}^n$,
$$
\begin{aligned}
\sum_{i=1}^n \sum_{j=1}^n a_i a_j\, \hat\gamma(i - j) &= \frac{1}{T} \sum_{t \in \mathbb{Z}} \sum_{i=1}^n \sum_{j=1}^n a_i a_j\, d_{t+i}\, d_{t+j} \\
&= \frac{1}{T} \sum_{t \in \mathbb{Z}} \Big(\sum_{i=1}^n a_i\, d_{t+i}\Big)^2 \;\ge\; 0,
\end{aligned}
$$
donde en la primera igualdad reindexamos $\hat\gamma(i - j) = \frac1T \sum_s d_{s + i - j} d_s = \frac1T \sum_t d_{t+i} d_{t+j}$ (con $s = t + j$). $\blacksquare$

Con divisor $T - h$ el argumento falla (cada rezago se divide entre un número distinto) y en la práctica pueden salir matrices con eigenvalores negativos o incluso $|\hat\rho(h)| > 1$ en rezagos grandes, donde se promedian pocos términos. Además, el divisor $T$ encoge los rezagos grandes hacia cero, que es donde $\hat\gamma(h)$ es menos confiable. Por eso todas las librerías usan $T$. La regla práctica: no mires rezagos mayores que $T/4$.

### 2.1.5 El sesgo de la ACF muestral

$\hat\rho(h)$ es un estimador sesgado de $\rho(h)$ por dos razones: el divisor $T$ (hay solo $T - h$ términos) y el uso de $\bar y$ en lugar de $\mu$. Ambas empujan hacia abajo.

**Caso ruido blanco: un cálculo exacto.** Sean $Y_1, \dots, Y_T$ no correlacionados con media $\mu$ y varianza $\sigma^2$. Para $h \ge 1$ calculamos $\operatorname{Cov}(Y_{t+h} - \bar Y,\, Y_t - \bar Y)$ con bilinealidad. Como $\operatorname{Cov}(Y_s, \bar Y) = \frac{1}{T}\sum_u \operatorname{Cov}(Y_s, Y_u) = \sigma^2/T$ y $\operatorname{Var}(\bar Y) = \sigma^2/T$,
$$
\operatorname{Cov}(Y_{t+h} - \bar Y, Y_t - \bar Y) = \underbrace{\operatorname{Cov}(Y_{t+h}, Y_t)}_{0} - \frac{\sigma^2}{T} - \frac{\sigma^2}{T} + \frac{\sigma^2}{T} = -\frac{\sigma^2}{T}.
$$
Como $\mathbb{E}[Y_s - \bar Y] = 0$, esta covarianza es también $\mathbb{E}[(Y_{t+h} - \bar Y)(Y_t - \bar Y)]$, y sumando los $T - h$ términos,
$$
\mathbb{E}[\hat\gamma(h)] = -\frac{(T - h)\,\sigma^2}{T^2}.
$$
Para $h = 0$, el mismo cálculo con $\operatorname{Cov}(Y_t, Y_t) = \sigma^2$ da $\mathbb{E}[(Y_t - \bar Y)^2] = \sigma^2 - 2\sigma^2/T + \sigma^2/T = \sigma^2 (T-1)/T$, y $\mathbb{E}[\hat\gamma(0)] = \sigma^2 (T - 1)/T$. El cociente de las esperanzas es
$$
\frac{\mathbb{E}[\hat\gamma(h)]}{\mathbb{E}[\hat\gamma(0)]} = -\frac{T - h}{T(T - 1)} \approx -\frac{1}{T}.
$$
No es exactamente $\mathbb{E}[\hat\rho(h)]$ (la esperanza de un cociente no es el cociente de esperanzas), pero es una aproximación muy buena: la ACF muestral de un ruido blanco está centrada ligeramente por debajo de cero, en $\approx -1/T$. La razón es que $\bar Y$ "absorbe" parte de cada observación: si $Y_t$ salió alto, $\bar Y$ sube un poco y las demás desviaciones $Y_s - \bar Y$ bajan.

**Caso con dependencia: una aproximación.** Sin pérdida de generalidad $\mu = 0$. Expandiendo el producto,
$$
\sum_{t=1}^{T-h}(Y_{t+h} - \bar Y)(Y_t - \bar Y) = \sum_{t=1}^{T-h} Y_{t+h} Y_t - \bar Y \sum_{t=1}^{T-h} (Y_t + Y_{t+h}) + (T - h)\bar Y^2 .
$$
Si $h$ es pequeño frente a $T$, cada una de las sumas $\sum_{t=1}^{T-h} Y_t$ y $\sum_{t=1}^{T-h} Y_{t+h}$ es aproximadamente $(T - h)\bar Y$, así que el término de en medio es $\approx -2(T - h)\bar Y^2$. Tomando esperanzas y usando $\mathbb{E}[\bar Y^2] = \operatorname{Var}(\bar Y)$,
$$
\mathbb{E}[\hat\gamma(h)] \approx \frac{T - h}{T}\Big(\gamma(h) - \operatorname{Var}(\bar Y)\Big).
$$
Con ruido blanco, $\operatorname{Var}(\bar Y) = \sigma^2/T$ y recuperamos el resultado exacto. Con dependencia positiva, $\operatorname{Var}(\bar Y)$ es mucho mayor que $\gamma(0)/T$ (§1.6.5: con $\gamma(h) = 0.8^{h}$ y $T = 100$, casi nueve veces mayor), así que el sesgo es más grande justo cuando la dependencia es fuerte.

![Sesgo de la ACF muestral](sesgo_acf.png)

La figura confirma ambos casos con 5000 series simuladas de largo $T = 50$. A la izquierda, ruido blanco: el promedio de $\hat\rho(h)$ sigue la recta $-(T - h)/(T(T-1))$. A la derecha, el proceso $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$: el promedio de $\hat\rho(1)$ es $0.71$ en lugar de $0.8$, y en rezagos grandes la ACF muestral promedio se vuelve negativa aunque la verdadera sea positiva. La banda (cuantiles 10 % y 90 %) muestra además que la variabilidad de $\hat\rho(h)$ es grande con 50 datos. El sesgo es de orden $1/T$ y desaparece con series largas, pero en series cortas (unos pocos años de datos mensuales) no es despreciable.

### 2.1.6 Bandas bajo ruido blanco

Al mirar un correlograma la primera pregunta es: ¿estas barras son distintas de cero o son ruido de muestreo? Necesitamos saber cuánto varía $\hat\rho(h)$ cuando la verdadera $\rho(h)$ es cero.

**Resultado.** Si $Y_1, \dots, Y_T$ son i.i.d. con varianza finita, para cada $h \ge 1$ fijo y $T$ grande,
$$
\hat\rho(h) \;\approx\; \mathcal{N}\Big(0, \frac{1}{T}\Big),
$$
y $\hat\rho(h)$, $\hat\rho(k)$ son aproximadamente independientes para $h \ne k$. En consecuencia, con probabilidad aproximada de 95 %,
$$
|\hat\rho(h)| \le \frac{1.96}{\sqrt{T}}.
$$
Esas son las **bandas** que dibujan todas las librerías (la franja azul de nuestras figuras).

No demostramos la normalidad, que es un teorema central del límite para sumas de variables dependientes (el resultado de Bartlett). Pero la varianza $1/T$ sí sale de un cálculo directo. Para simplificar, supongamos media conocida $\mu = 0$ y usemos $S_h = \frac{1}{T}\sum_{t=1}^{T-h} Y_{t+h} Y_t$ en lugar de $\hat\gamma(h)$ (la diferencia es el término de $\bar Y$ de §2.1.5, de orden $1/T$). Con $h \ge 1$:

- *Media:* $\mathbb{E}[Y_{t+h} Y_t] = \mathbb{E}[Y_{t+h}]\,\mathbb{E}[Y_t] = 0$ por independencia, así que $\mathbb{E}[S_h] = 0$.
- *Varianza:* $\operatorname{Var}(S_h) = \frac{1}{T^2}\sum_{s=1}^{T-h}\sum_{t=1}^{T-h} \mathbb{E}[Y_{s+h} Y_s Y_{t+h} Y_t]$. Si $s \ne t$, digamos $s < t$, el índice $s$ es el menor de los cuatro y no coincide con ningún otro ($s \ne t$, $s < t < t + h$, $s < s + h$), así que $Y_s$ es independiente del producto de los otros tres y el término vale $\mathbb{E}[Y_s]\cdot \mathbb{E}[\cdots] = 0$. Solo quedan los $T - h$ términos con $s = t$, cada uno igual a $\mathbb{E}[Y_{t+h}^2]\,\mathbb{E}[Y_t^2] = \sigma^4$:
$$
\operatorname{Var}(S_h) = \frac{(T - h)\,\sigma^4}{T^2}.
$$
- *Normalización:* $\hat\gamma(0) \approx \sigma^2$ cuando $T$ es grande (ley de los grandes números para $\frac1T\sum Y_t^2$). Entonces $\hat\rho(h) \approx S_h/\sigma^2$, con varianza $\approx (T - h)/T^2 \approx 1/T$.
- *Rezagos distintos:* el mismo argumento muestra que $\operatorname{Cov}(S_h, S_k) = 0$ para $h \ne k$: en $\mathbb{E}[Y_{s+h} Y_s Y_{t+k} Y_t]$ siempre hay un índice que aparece una sola vez.

![Bandas ±1.96/√T con 2000 series de ruido blanco](bandas.png)

La simulación lo confirma con 2000 series de ruido blanco de largo $T = 200$. A la izquierda, el correlograma de una de ellas: todo dentro de la banda. En el centro, el histograma de $\hat\rho(1)$ en las 2000 series contra la densidad $\mathcal{N}(0, 1/T)$. A la derecha, el porcentaje de series con $\hat\rho(h)$ fuera de la banda en cada rezago: alrededor de 5 %, como debe ser (un poco menos en rezagos grandes, por el factor $(T - h)/T$).

**Tres advertencias de lectura.**

1. **Comparaciones múltiples.** Cada barra tiene 5 % de probabilidad de salirse por azar. Con 20 rezagos, si fueran independientes, la probabilidad de que **alguna** se salga es $1 - 0.95^{20} \approx 0.64$; en la simulación fue 57 %. Una barra suelta apenas fuera de la banda, en un rezago sin interpretación, no es evidencia de nada. Una barra muy fuera, o varias seguidas, o en un rezago con sentido (12 en datos mensuales), sí.
2. **La banda es para i.i.d., no para cualquier ruido blanco.** Si $\{Y_t\}$ es una diferencia de martingala (§1.6.3), el cálculo de la varianza sigue funcionando para los términos cruzados: si $s < t$, el índice mayor $t + h$ aparece una sola vez y $\mathbb{E}[Y_{t+h} \mid \text{pasado}] = 0$ los anula. Pero los términos diagonales valen $\mathbb{E}[Y_{t+h}^2 Y_t^2]$, que con rachas de volatilidad (valores grandes seguidos de valores grandes) es mayor que $\sigma^4$. La banda $\pm 1.96/\sqrt{T}$ queda entonces demasiado angosta y se salen más barras de lo esperado. Lo veremos en el tipo de cambio (§2.4.6).
3. **La banda es para cada $\hat\rho(h)$ cuando la verdadera es cero.** No sirve para decir si dos barras distintas de cero son distintas entre sí.

## Tema 2.2 La caminata aleatoria

En la semana 1 usamos el proceso $Y_t = \varepsilon_1 + \dots + \varepsilon_t$ como ejemplo de proceso no estacionario (§1.5.1, §1.6.2). Tiene nombre: es la **caminata aleatoria**, y es probablemente el modelo más importante de series no estacionarias: precios de activos, tipos de cambio e inventarios acumulados se parecen a ella. Ahora la estudiamos con una deriva y con su ACF.

### 2.2.1 Definición

{{< callout type="info" >}}
**Caminata aleatoria.** Sea $\{\varepsilon_t\}$ i.i.d. con media 0 y varianza $\sigma^2$, $\delta \in \mathbb{R}$ y $Y_0 = y_0$ un valor inicial fijo. La caminata aleatoria con **deriva** $\delta$ es
$$
Y_t = \delta + Y_{t-1} + \varepsilon_t, \qquad t = 1, 2, \dots
$$
Con $\delta = 0$ es la caminata aleatoria **sin deriva**.
{{< /callout >}}

Sustituyendo hacia atrás, $Y_t = \delta + (\delta + Y_{t-2} + \varepsilon_{t-1}) + \varepsilon_t = \dots$, y tras $t$ pasos
$$
Y_t = y_0 + \delta\, t + \sum_{j=1}^{t} \varepsilon_j .
$$
El nivel de hoy es el punto de partida más una tendencia recta $\delta t$ más la **suma de todos los choques pasados**: cada choque se queda para siempre.

![Muchas trayectorias de caminatas con y sin deriva](caminatas.png)

### 2.2.2 Media, varianza y autocovarianza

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

La figura las verifica con 4000 trayectorias sin deriva: la varianza entre trayectorias crece en línea recta, $t\sigma^2$, y la correlación entre $Y_t$ y $Y_{t+h}$ depende de $t$, no solo de $h$: con $h = 10$, vale $\sqrt{5/15} \approx 0.58$ en $t = 5$ y $\sqrt{190/200} \approx 0.97$ en $t = 190$.

**El mejor pronóstico.** Como los choques futuros son independientes del pasado y tienen media cero, por §1.4.5 y §1.4.6,
$$
\mathbb{E}[Y_{t+h} \mid Y_1, \dots, Y_t] = \mathbb{E}\Big[Y_t + \delta h + \sum_{j=t+1}^{t+h}\varepsilon_j \,\Big|\, Y_1, \dots, Y_t\Big] = Y_t + \delta\, h,
$$
usando "lo conocido sale" para $Y_t$ y la propiedad de independencia para los choques futuros. Su error tiene varianza $\operatorname{Var}\big(\sum_{j=t+1}^{t+h}\varepsilon_j\big) = h\sigma^2$, que crece sin límite con el horizonte: el abanico de la figura de trayectorias, visto desde cualquier punto. Sin deriva, el mejor pronóstico cuadrático es **el último valor observado**. Equivalentemente, $Y_t - \delta t$ es una martingala: sus incrementos $\varepsilon_t$ son diferencias de martingala (§1.6.3).

### 2.2.3 Por qué no es estacionaria

La estacionariedad débil pide media constante y $\gamma(s, t)$ función solo de $|s - t|$ (§1.6.2). La caminata falla en las dos con deriva, y en la segunda sin ella:

- **Media:** $\mu_t = y_0 + \delta t$ cambia con $t$ si $\delta \ne 0$.
- **Varianza:** $\operatorname{Var}(Y_t) = t\sigma^2$ crece con $t$, haya o no deriva. Para un proceso estacionario sería constante, $\gamma(0)$.
- **Autocovarianza:** $\gamma(t, t + h) = t\sigma^2$ depende de $t$ con $h$ fijo: los pares $(Y_5, Y_{15})$ y $(Y_{190}, Y_{200})$ están a la misma distancia y tienen covarianzas $5\sigma^2$ y $190\sigma^2$.

En particular, **la caminata no tiene ACF** en el sentido de §2.1.2: no existe una función $\rho(h)$ que dependa solo de $h$. Tampoco es ergódica para nada útil: en §1.6.5 vimos que la varianza de la media muestral de una caminata crece como $T/3$.

Hay una lectura sencilla del problema: la caminata no tiene un nivel al que regresar. Un proceso estacionario con media $\mu$ oscila alrededor de $\mu$; la caminata se queda donde la dejó el último choque y desde ahí sigue. Por eso la banda de las trayectorias se abre como $\sqrt{t}$.

### 2.2.4 Su ACF muestral decae lento

Aunque la caminata no tenga ACF teórica, **la ACF muestral siempre se puede calcular**: la fórmula de §2.1.4 solo necesita números. La pregunta es qué se ve.

![ACF muestral de caminatas](caminata_acf.png)

A la izquierda, en gris, la ACF muestral de 30 caminatas sin deriva de largo $T = 200$, y en rojo el promedio de 300. Para comparar, en azul el promedio de la ACF muestral del proceso estacionario $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$. La del proceso estacionario cae geométricamente y en unos 10 rezagos está dentro de la banda; la de la caminata empieza en $\approx 0.97$ y baja casi en línea recta: el promedio de $\hat\rho(10)$ es $0.69$ y el de $\hat\rho(30)$, $0.27$.

¿Por qué? Una explicación intuitiva (no es una demostración): $Y_{t+h} = Y_t + (\text{suma de } h \text{ choques})$. Dentro de la muestra, las desviaciones del nivel respecto de $\bar y$ son del orden de toda la excursión de la trayectoria, que crece con $T$, mientras que lo que se agrega en $h$ pasos crece con $h$. Así que $y_{t+h} - \bar y$ y $y_t - \bar y$ se parecen mucho mientras $h$ sea pequeño frente a $T$, y $\hat\rho(h)$ depende sobre todo de $h/T$. Por eso, a la derecha, con más datos la ACF muestral promedio decae **más lento**: con $T = 1600$ sigue arriba de 0.7 en el rezago 60. En un proceso estacionario pasa lo contrario: más datos acercan $\hat\rho(h)$ a una $\rho(h)$ fija.

Una ACF muestral que empieza cerca de 1 y decae lenta y casi linealmente es la huella típica de una serie **sin nivel fijo** (caminata o tendencia, §2.4.1). Es una señal de que la ACF muestral no está estimando nada estable y de que conviene transformar la serie antes de leerla.

### 2.2.5 Diferenciar recupera el ruido

La transformación natural es la **primera diferencia**,
$$
\Delta Y_t = Y_t - Y_{t-1}.
$$
Para la caminata, de la definición,
$$
\Delta Y_t = \delta + \varepsilon_t,
$$
que es i.i.d. con media $\delta$ y varianza $\sigma^2$. Es estacionaria y su ACF es la del ruido blanco: $\rho(0) = 1$ y $\rho(h) = 0$ para $h \ne 0$. La deriva $\delta$ pasa a ser la **media** de las diferencias, y se estima con su promedio:
$$
\frac{1}{T-1}\sum_{t=2}^{T} \Delta y_t = \frac{y_T - y_1}{T - 1},
$$
porque la suma es telescópica. Es la pendiente de la recta que une la primera y la última observación.

![Diferenciar una caminata con deriva](diferencias.png)

La figura muestra una caminata con deriva $\delta = 0.2$ y $\sigma = 1$: su ACF muestral decae lento; la de sus diferencias está dentro de la banda, y el promedio de las diferencias estima la deriva. Diferenciar no pierde información: con $y_1$ y las diferencias se reconstruye la serie, $y_t = y_1 + \sum_{s=2}^t \Delta y_s$.

**Con y sin deriva.** Las dos caminatas tienen la misma varianza $t\sigma^2$, la misma autocovarianza y la misma ACF muestral de las diferencias. Lo único que cambia es la media: sin deriva las trayectorias se abren alrededor de $y_0$; con deriva, alrededor de la recta $y_0 + \delta t$. Pero aun con deriva, una trayectoria individual puede pasar mucho tiempo lejos de la recta: la desviación estándar $\sigma\sqrt{t}$ crece, y con $\delta = 0.2$, $\sigma = 1$ hacen falta $t \approx 100$ pasos para que la deriva acumulada ($20$) sea el doble de la desviación estándar ($10$). En series cortas, distinguir una deriva de la pura suerte de los choques es difícil.

### 2.2.6 Un ejemplo real: el tipo de cambio

El tipo de cambio peso-dólar diario de 2015 a 2019 (1249 días hábiles) se comporta como una caminata. Trabajamos con su logaritmo, porque así las diferencias son cambios relativos: $100(\log y_t - \log y_{t-1}) \approx$ el cambio porcentual del día.

![Tipo de cambio: nivel y diferencias](tipo_cambio.png)

El logaritmo del nivel tiene una ACF muestral que empieza en 0.99 y en el rezago 40 sigue en 0.75: la huella de una serie sin nivel fijo. Sus diferencias diarias tienen una ACF muestral casi toda dentro de la banda: $\hat\rho(1) = 0.06$, $\hat\rho(3) = -0.10$. De 40 rezagos, 4 quedan fuera, cuando por azar esperaríamos unos 2; la sección 2.4.6 explica por qué la banda es aquí un poco optimista. La lectura es la de la caminata: el cambio de mañana es, linealmente, casi impredecible con los cambios pasados, y el mejor pronóstico del nivel es, aproximadamente, el nivel de hoy.

## Tema 2.3 Autocorrelación parcial

### 2.3.1 Correlación directa e indirecta

En el proceso $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$, $\rho(2) = 0.64$: $Y_t$ y $Y_{t-2}$ están correlacionados. Pero en la definición del proceso $Y_{t-2}$ no aparece: solo influye en $Y_t$ a través de $Y_{t-1}$. La ACF mide la correlación **total**, que mezcla lo directo con lo que pasa por los rezagos intermedios. La autocorrelación parcial quita la parte indirecta.

![Idea de la PACF: correlacionar residuos](pacf_idea.png)

La figura lo hace con 3000 datos simulados. A la izquierda, $(y_{t-2}, y_t)$ tienen correlación $0.62$. En el centro, quitamos de $y_t$ lo que explica linealmente $y_{t-1}$: la proyección $L(Y_t \mid 1, Y_{t-1})$ de §1.4.8. Hacemos lo mismo con $y_{t-2}$. A la derecha, los dos residuos ya no están correlacionados ($-0.04$): toda la correlación entre $Y_t$ y $Y_{t-2}$ pasaba por $Y_{t-1}$.

### 2.3.2 Definición

{{< callout type="info" >}}
**Autocorrelación parcial (PACF).** Sea $\{Y_t\}$ débilmente estacionario. Para $k = 1$, $\alpha(1) = \rho(1)$. Para $k \ge 2$, sea $\mathbf{Z} = (Y_{t-1}, \dots, Y_{t-k+1})$ el vector de rezagos **intermedios** y
$$
V = Y_t - L(Y_t \mid 1, \mathbf{Z}), \qquad U = Y_{t-k} - L(Y_{t-k} \mid 1, \mathbf{Z}).
$$
La autocorrelación parcial de orden $k$ es
$$
\alpha(k) = \operatorname{Corr}(V, U).
$$
{{< /callout >}}

En palabras: la correlación entre $Y_t$ y $Y_{t-k}$ después de quitarles a ambos su proyección lineal sobre los rezagos intermedios. Por estacionariedad, $\alpha(k)$ no depende de $t$: las proyecciones y los residuos solo dependen de las medias y covarianzas del vector $(Y_t, \dots, Y_{t-k})$, que son las mismas para todo $t$.

Si el proceso es gaussiano, $L(\cdot \mid 1, \mathbf{Z})$ es la esperanza condicional (§1.4.8) y $\alpha(k)$ es la correlación de la distribución **condicional** de $(Y_t, Y_{t-k})$ dados los intermedios: de ahí el nombre "parcial". Sin normalidad, $\alpha(k)$ sigue siendo una medida de dependencia **lineal**, con las mismas limitaciones que la correlación (§1.4.7).

### 2.3.3 La PACF es el último coeficiente de una proyección

La definición pide dos proyecciones por cada $k$. Hay una forma equivalente, más cómoda para calcular: proyectar $Y_t$ sobre **todos** los rezagos $Y_{t-1}, \dots, Y_{t-k}$ y quedarse con el coeficiente del último.

**Teorema.** Sea $L(Y_t \mid 1, Y_{t-1}, \dots, Y_{t-k}) = \beta_0 + \phi_{k1} Y_{t-1} + \dots + \phi_{kk} Y_{t-k}$. Entonces $\alpha(k) = \phi_{kk}$.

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
Falta ver que $\operatorname{Var}(V) = \operatorname{Var}(U)$. La matriz de covarianzas del vector $(Y_t, Y_{t-1}, \dots, Y_{t-k})$ tiene entradas $\gamma(i - j)$, que solo dependen de $|i - j|$ por simetría. Si invertimos el orden del vector, $(Y_{t-k}, \dots, Y_{t-1}, Y_t)$, la distancia entre las posiciones $i$ y $j$ sigue siendo $|i - j|$, así que la matriz es **la misma**. Es decir, $(Y_t;\ Y_{t-1}, \dots, Y_{t-k+1})$ y $(Y_{t-k};\ Y_{t-k+1}, \dots, Y_{t-1})$ tienen las mismas medias y covarianzas. El error cuadrático de una proyección solo depende de medias y covarianzas (§1.4.8), y los rezagos intermedios son los mismos en los dos casos, en orden inverso, lo que no cambia el conjunto de funciones lineales. Luego $\operatorname{Var}(V) = \operatorname{Var}(U)$ y $\alpha(k) = \phi_{kk}$. $\blacksquare$

El paso 1 es útil por sí mismo: dice que agregar una variable a una proyección equivale a sumar la proyección sobre **la parte nueva** de esa variable, la que no estaba ya explicada por las demás.

### 2.3.4 Cómo se calcula

**Con las autocovarianzas.** Con media cero (centrar no cambia covarianzas), la fórmula de §1.4.8 con $\mathbf{Z} = (Y_{t-1}, \dots, Y_{t-k})^\top$ da $\boldsymbol{\phi}_k = \operatorname{Var}(\mathbf{Z})^{-1}\operatorname{Cov}(\mathbf{Z}, Y_t)$. Por estacionariedad, $\operatorname{Var}(\mathbf{Z})$ tiene entradas $\operatorname{Cov}(Y_{t-i}, Y_{t-j}) = \gamma(i - j)$ y $\operatorname{Cov}(Y_{t-i}, Y_t) = \gamma(i)$:

$$
\underbrace{\begin{pmatrix} \gamma(0) & \gamma(1) & \cdots & \gamma(k-1) \\ \gamma(1) & \gamma(0) & \cdots & \gamma(k-2) \\ \vdots & & \ddots & \vdots \\ \gamma(k-1) & \gamma(k-2) & \cdots & \gamma(0) \end{pmatrix}}_{\boldsymbol{\Gamma}_k}
\begin{pmatrix} \phi_{k1} \\ \phi_{k2} \\ \vdots \\ \phi_{kk} \end{pmatrix} =
\underbrace{\begin{pmatrix} \gamma(1) \\ \gamma(2) \\ \vdots \\ \gamma(k) \end{pmatrix}}_{\boldsymbol{\gamma}_k},
$$
y $\alpha(k)$ es la última entrada de $\boldsymbol{\Gamma}_k^{-1}\boldsymbol{\gamma}_k$. Dividiendo todo entre $\gamma(0)$ se puede usar $\rho$ en lugar de $\gamma$. La matriz es la de Toeplitz de §2.1.3, invertible salvo en casos degenerados. Para obtener $\alpha(1), \dots, \alpha(K)$ se resuelven $K$ sistemas, uno por cada $k$.

*$k = 1$:* $\gamma(0)\,\phi_{11} = \gamma(1)$, así que $\alpha(1) = \rho(1)$, como en la definición.

*$k = 2$:* dividiendo entre $\gamma(0)$, el sistema es $\phi_{21} + \rho(1)\phi_{22} = \rho(1)$ y $\rho(1)\phi_{21} + \phi_{22} = \rho(2)$. Despejando $\phi_{21} = \rho(1)(1 - \phi_{22})$ de la primera y sustituyendo en la segunda, $\rho(1)^2(1 - \phi_{22}) + \phi_{22} = \rho(2)$, de donde
$$
\alpha(2) = \frac{\rho(2) - \rho(1)^2}{1 - \rho(1)^2}.
$$
Se lee bien: $\rho(1)^2$ es la correlación entre $Y_t$ y $Y_{t-2}$ que se esperaría si todo pasara por $Y_{t-1}$ en dos pasos iguales; $\alpha(2)$ mide el exceso de $\rho(2)$ sobre eso, reescalado.

**Con datos.** La PACF muestral $\hat\alpha(k)$ sustituye $\rho$ por $\hat\rho$ en el sistema. Como $\hat{\boldsymbol{\Gamma}}_k$ es semidefinida positiva (§2.1.4; positiva definida si la serie no es constante), el sistema siempre tiene solución. La alternativa es seguir la definición al pie de la letra: hacer las dos regresiones por mínimos cuadrados con los datos ($y_t$ y $y_{t-k}$ sobre una constante y los rezagos intermedios) y correlacionar los residuos. Las dos dan casi lo mismo; difieren solo en cómo tratan los bordes de la muestra.

![Dos cálculos de la PACF de las manchas solares](pacf_calculo.png)

En las manchas solares (2820 meses) la diferencia máxima entre los dos cálculos en los primeros 30 rezagos es $0.003$. Las librerías usan por omisión alguna versión del primero, con una recursión que evita resolver cada sistema desde cero.

**Bandas.** Bajo i.i.d. vale lo mismo que para la ACF: $\hat\alpha(k) \approx \mathcal{N}(0, 1/T)$ para cada $k$, y se usan las mismas bandas $\pm 1.96/\sqrt{T}$. (No lo demostramos; la primera fila de la figura de §2.3.5 lo muestra en una simulación.)

### 2.3.5 Ejemplos

**Ruido blanco.** Todas las covarianzas con el pasado son cero, así que $\boldsymbol{\gamma}_k = \mathbf{0}$, $\boldsymbol{\phi}_k = \mathbf{0}$ y $\alpha(k) = 0$ para todo $k \ge 1$.

**Cada valor depende del anterior**, $Y_t = \phi Y_{t-1} + \varepsilon_t$ con $|\phi| < 1$. Ya sabemos que $\alpha(1) = \rho(1) = \phi$. Para $k \ge 2$, el candidato $\phi\, Y_{t-1}$ (coeficientes $(\phi, 0, \dots, 0)$) cumple las condiciones de primer orden de la proyección sobre $Y_{t-1}, \dots, Y_{t-k}$: su error es $Y_t - \phi Y_{t-1} = \varepsilon_t$, con media cero y no correlacionado con todos los valores pasados. Por unicidad, $L(Y_t \mid 1, Y_{t-1}, \dots, Y_{t-k}) = \phi\, Y_{t-1}$ y
$$
\alpha(1) = \phi, \qquad \alpha(k) = 0 \ \text{ para } k \ge 2.
$$
La ACF, $\phi^h$, nunca llega a cero; la PACF se apaga después del primer rezago. Lo que la ACF ve en rezagos lejanos es correlación indirecta, transmitida paso a paso por los intermedios.

**Choque actual más parte del anterior**, $Y_t = \varepsilon_t + \theta\,\varepsilon_{t-1}$ con $\varepsilon_t$ ruido blanco. Por bilinealidad,
$$
\gamma(0) = (1 + \theta^2)\sigma^2, \qquad \gamma(1) = \operatorname{Cov}(\varepsilon_t + \theta\varepsilon_{t-1}, \varepsilon_{t-1} + \theta\varepsilon_{t-2}) = \theta\sigma^2, \qquad \gamma(h) = 0 \ \text{ si } |h| \ge 2,
$$
porque para $|h| \ge 2$ los dos valores no comparten ningún choque. Entonces $\rho(1) = \theta/(1 + \theta^2)$ y $\rho(h) = 0$ para $h \ge 2$: aquí es la ACF la que se apaga. (Como $|\theta/(1+\theta^2)| \le 1/2$ para todo $\theta$, esta es justo la forma de ACF de §2.1.3, y la cota $1/2$ que encontramos allí es la que se alcanza con $\theta = \pm 1$.) La PACF, en cambio, no se apaga. Con la fórmula de $k = 2$,
$$
\alpha(2) = \frac{0 - \rho(1)^2}{1 - \rho(1)^2} = -\frac{\rho(1)^2}{1 - \rho(1)^2} \ne 0,
$$
y lo mismo pasa en todos los rezagos. Con $\theta = 0.8$: $\rho(1) = 0.8/1.64 \approx 0.49$ y $\alpha(2) \approx -0.24/0.76 \approx -0.31$. La intuición: el choque $\varepsilon_{t-1}$ que comparten $Y_t$ y $Y_{t-1}$ no se observa; para recuperarlo hace falta todo el pasado, porque $\varepsilon_{t-1} = Y_{t-1} - \theta\varepsilon_{t-2} = Y_{t-1} - \theta Y_{t-2} + \theta^2 \varepsilon_{t-3} = \cdots$. Cada rezago agrega un poco de información directa.

![ACF y PACF lado a lado en tres procesos simulados](acf_pacf_simulados.png)

La figura muestra los tres procesos con $T = 300$, sus ACF y PACF muestrales (barras) y las teóricas (marcas negras). La moraleja: **la ACF y la PACF son resúmenes distintos de la misma información** (de hecho, la PACF se calcula a partir de la ACF), y cada una hace visible algo que la otra esconde.

**La caminata aleatoria.** El mismo argumento del proceso que depende del anterior, con $\phi = 1$, sugiere que la proyección de $Y_t$ sobre su pasado es $Y_{t-1}$ (más la deriva): el error es $\varepsilon_t$, no correlacionado con el pasado. La caminata no es estacionaria, así que la PACF teórica no está definida, pero la muestral sale como era de esperar: $\hat\alpha(1) \approx 1$ y lo demás dentro o cerca de la banda.

![ACF y PACF muestrales de una caminata](caminata_pacf.png)

## Tema 2.4 Leer la ACF y la PACF

Con las herramientas completas, practicamos con series simuladas, donde sabemos la respuesta, y luego con reales. Una advertencia para todo el tema: la ACF y la PACF muestrales **siempre se pueden calcular**, pero solo estiman $\rho$ y $\alpha$ cuando la serie es estacionaria. Con tendencia o estacionalidad, lo que se ve son huellas de esas estructuras, y conviene reconocerlas.

### 2.4.1 Tendencia

Consideremos una recta pura $y_t = a + b\,t$, $t = 1, \dots, T$, sin ruido. Su ACF muestral no depende de $a$ ni de $b$ (centrar quita $a$ y $b$ se cancela en el cociente), así que tomamos $y_t = t$, con $\bar y = (T + 1)/2$. Escribiendo $u = t/T$ y $c = h/T$, las sumas son sumas de Riemann; con $x = u - 1/2$,
$$
\hat\rho(h) = \frac{\sum_{t=1}^{T-h}(t - \bar y)(t + h - \bar y)}{\sum_{t=1}^{T}(t - \bar y)^2} \approx \frac{\int_{-1/2}^{1/2 - c} x\,(x + c)\, dx}{\int_{-1/2}^{1/2} x^2\, dx}.
$$
El denominador vale $1/12$. Para el numerador, una primitiva de $x^2 + c\,x$ es $x^3/3 + c\,x^2/2$:
$$
\begin{aligned}
\int_{-1/2}^{1/2 - c} (x^2 + c\,x)\, dx &= \frac{(1/2 - c)^3 + 1/8}{3} + \frac{c}{2}\Big((1/2 - c)^2 - \frac14\Big) \\
&= \frac{1}{3}\Big(\frac14 - \frac{3c}{4} + \frac{3c^2}{2} - c^3\Big) + \frac{c}{2}\big(c^2 - c\big) \\
&= \frac{1}{12} - \frac{c}{4} + \frac{c^2}{2} - \frac{c^3}{3} - \frac{c^2}{2} + \frac{c^3}{2} = \frac{1}{12} - \frac{c}{4} + \frac{c^3}{6},
\end{aligned}
$$
usando $(1/2 - c)^3 = 1/8 - 3c/4 + 3c^2/2 - c^3$. Multiplicando por 12,
$$
\hat\rho(h) \approx 1 - 3\,\frac{h}{T} + 2\Big(\frac{h}{T}\Big)^3 .
$$
Una tendencia produce una ACF muestral que empieza en 1 y baja **casi en línea recta**, con pendiente $3/T$: en el rezago $T/10$ todavía vale $0.70$. No dice nada sobre dependencia entre choques; es solo que los valores de la primera parte de la muestra están todos de un lado de $\bar y$ y los de la segunda parte, del otro.

Con ruido, $y_t = a + b\,t + \varepsilon_t$ con $\varepsilon_t$ ruido blanco de varianza $\sigma^2$, el numerador agrega términos cruzados recta–ruido y ruido–ruido, que tienen media cero para $h \ge 1$ y son pequeños frente a la parte de la recta; el denominador agrega $\approx T\sigma^2$. Como $\sum_{t=1}^T (t - \bar y)^2 = T(T^2 - 1)/12$, la parte de la recta en el denominador es $T s^2$ con $s^2 = b^2 (T^2 - 1)/12$, y
$$
\hat\rho(h) \approx \frac{s^2}{s^2 + \sigma^2}\Big(1 - 3\,\frac{h}{T} + 2\Big(\frac{h}{T}\Big)^3\Big).
$$
El factor es la fracción de la variación de la muestra que se debe a la tendencia.

![Patrones de tendencia y estacionalidad en series simuladas](patrones.png)

En la primera fila, $y_t = 0.05\,t + \varepsilon_t$ con $T = 144$: $s^2 = 0.0025 \cdot 20735/12 \approx 4.32$, el factor es $4.32/5.32 \approx 0.81$ y la línea punteada sigue a la ACF muestral. La PACF muestral tiene un primer valor grande y unos pocos más: dice "el valor de ayer explica casi todo", que en una tendencia es cierto (ayer y hoy están en el mismo punto de la recta).

Tendencia y caminata aleatoria dejan **la misma huella** en la ACF muestral: decaimiento lento y casi lineal. La ACF sola no las distingue; distinguirlas es un problema más difícil, que no tratamos esta semana.

### 2.4.2 Estacionalidad

Consideremos $y_t = A\cos(2\pi t/m) + \varepsilon_t$: un patrón que se repite cada $m$ periodos más ruido blanco. Con la identidad $\cos a \cos b = \frac12[\cos(a - b) + \cos(a + b)]$ y $\omega = 2\pi/m$,
$$
\cos(\omega t)\cos(\omega(t + h)) = \tfrac12 \cos(\omega h) + \tfrac12 \cos(\omega(2t + h)).
$$
Al sumar sobre $t$, el primer término es constante y el segundo oscila y se cancela (su suma sobre un periodo completo es cero), así que $\frac1T \sum_t \cos(\omega t)\cos(\omega(t+h)) \approx \frac12\cos(\omega h)$ para $h$ pequeño frente a $T$. Con $h = 0$ da $\frac12$. Sumando el ruido en el denominador como en la tendencia (la media de $\cos$ es $\approx 0$ y $\bar y \approx 0$),
$$
\hat\rho(h) \approx \frac{A^2/2}{A^2/2 + \sigma^2}\, \cos\Big(\frac{2\pi h}{m}\Big).
$$
La ACF muestral de una serie estacional **oscila con el mismo periodo $m$**: es positiva en $h = m, 2m, \dots$ (comparamos enero con enero), negativa en $h = m/2, 3m/2, \dots$ (enero con julio). En la segunda fila de la figura, $A = 2$, $\sigma = 1$, el factor es $2/3$ y la curva punteada sigue a las barras. La PACF muestral tiene valores grandes en los primeros rezagos y después poco: una vez que se conocen los últimos meses, se sabe en qué parte del ciclo estamos.

**Tendencia y estacionalidad juntas** (tercera fila): la ACF muestral es la combinación de las dos huellas, un decaimiento lento con jorobas en los múltiplos de 12. Es lo que veremos en datos reales.

### 2.4.3 Pasajeros aéreos

![ACF y PACF de los pasajeros y de su diferencia](pasajeros_acf.png)

Los 144 meses de pasajeros aéreos tienen tendencia y estacionalidad. Su ACF muestral es la de la tercera fila de la figura anterior: empieza en $0.95$, baja lento y tiene jorobas en 12 ($0.76$) y 24 ($0.53$). La tendencia domina y esconde casi todo lo demás.

La primera diferencia $y_t - y_{t-1}$ quita la tendencia (una recta $a + bt$ se convierte en la constante $b$; la sección 2.2.5 hizo lo mismo con la deriva de la caminata). Lo que queda es la estacionalidad, ahora muy visible: $\hat\rho(12) = 0.83$, $\hat\rho(24) = 0.70$, $\hat\rho(36) \approx 0.58$, picos que decaen despacio porque el patrón anual se repite casi igual cada año. En la PACF de la diferencia destaca el rezago 12. Dos cosas que la diferencia **no** arregla: la amplitud del patrón crece con el nivel (§1.1.2), así que la serie diferenciada se abre con el tiempo y no es estacionaria en varianza; y la estacionalidad sigue ahí. Tratarlas es tema de semanas posteriores.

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
- **Un patrón semanal:** la ACF tiene picos en 7, 14, 21 y 28 días, y la PACF en 7 y 21. Es una estacionalidad con $m = 7$ (§2.4.2), débil frente al ruido diario: el día de la semana importa un poco.

Es un caso más típico que los anteriores: varias dependencias pequeñas y reales, ninguna dominante, que un pronóstico puede aprovechar solo en parte.

### 2.4.6 Sin correlación no es lo mismo que nada que predecir

Volvamos a las diferencias del logaritmo del tipo de cambio de §2.2.6, $r_t$. Su ACF está casi toda dentro de la banda, pero la de sus **cuadrados** $r_t^2$ no: $\hat\rho_{r^2}(1) = 0.22$, $\hat\rho_{r^2}(2) = 0.15$, $\hat\rho_{r^2}(3) = 0.11$.

![ACF de las diferencias y de sus cuadrados](tipo_cambio_cuadrados.png)

Es el ejemplo central de §1.6.3 en datos reales: el signo del cambio de mañana es (linealmente) impredecible, pero su **tamaño** no: después de días agitados vienen días agitados. Las diferencias se parecen a una diferencia de martingala, no a una sucesión i.i.d. Dos consecuencias:

- La ACF solo ve dependencia lineal en la media. Para buscar dependencia en la dispersión, mira la ACF de $r_t^2$ o de $|r_t|$.
- Las bandas $\pm 1.96/\sqrt{T}$ suponen i.i.d. Con rachas de volatilidad, la varianza de $\hat\rho(h)$ es mayor que $1/T$ (§2.1.6, advertencia 2), así que es normal que se salgan algunas barras más de lo esperado, como las 4 de 40 que vimos.

### 2.4.7 Una guía de lectura

| Lo que ves en la ACF muestral | Lectura probable | Qué hacer |
|---|---|---|
| Empieza cerca de 1 y decae lento, casi en línea recta | Tendencia o caminata: la serie no tiene nivel fijo | Diferenciar (o quitar la tendencia) y volver a mirar |
| Oscila con periodo fijo $m$, picos en $m, 2m, \dots$ | Estacionalidad de calendario | Mirar los rezagos estacionales; la serie no es estacionaria |
| Oscilación que se amortigua | Ciclo sin periodo fijo | — |
| Unos pocos rezagos grandes y luego dentro de la banda | Dependencia de corto plazo | Comparar con la PACF: ¿directa o transmitida? |
| Todo dentro de la banda | Sin dependencia lineal | Revisar la ACF de los cuadrados; aceptar que una barra de cada 20 se sale por azar |

Y tres hábitos: grafica la serie antes que el correlograma; no leas rezagos mayores que $T/4$; y recuerda que una barra aislada justo en el borde de la banda casi nunca significa algo.

## Para pensar

- Si revuelves al azar el orden de los días de Melbourne, ¿cómo se ve la ACF muestral? ¿Y la PACF? ¿Qué rezago se sale de la banda?
- Una tienda reporta ventas semanales. ¿En qué rezagos esperas picos de la ACF? ¿Y si las ventas fueran diarias?
- ¿Puede existir un proceso estacionario con $\rho(1) = 0.9$ y $\rho(2) = 0$? Usa la fórmula de $\alpha(2)$ o la matriz $3 \times 3$ $[\rho(i-j)]$.
- La caminata aleatoria sin deriva tiene media constante. ¿Por qué eso no basta para que sea estacionaria?
- En tu trabajo, ¿qué serie esperarías que se pareciera a una caminata aleatoria? ¿Qué significaría eso para pronosticarla?

## Referencias

- Hyndman, R. J. y Athanasopoulos, G. *Forecasting: Principles and Practice*, 3.ª ed. [otexts.com/fpp3](https://otexts.com/fpp3/), secs. 2.8–2.9 (autocorrelación y ruido blanco) y 9.1 (diferencias y caminata aleatoria).
- Shumway, R. H. y Stoffer, D. S. *Time Series Analysis and Its Applications*, 4.ª ed., Springer, secs. 1.4–1.6.
- Brockwell, P. J. y Davis, R. A. *Introduction to Time Series and Forecasting*, 3.ª ed., Springer, secs. 1.4, 2.1 y 2.5 (propiedades de la ACF, función parcial y bandas).

## Datos y figuras

Las figuras se generan con [`figuras.py`](figuras.py) desde la raíz del repo:

```bash
uv run --with polars --with matplotlib site/content/semanas/02-autocorrelacion/figuras.py
```

El script implementa la ACF muestral (§2.1.4) y la PACF muestral por los dos caminos de §2.3.4, y comprueba que coinciden. Fuentes: pasajeros aéreos, temperatura mínima de Melbourne, manchas solares y nacimientos diarios del repositorio público [jbrownlee/Datasets](https://github.com/jbrownlee/Datasets); tipo de cambio peso-dólar diario de [datasets/exchange-rates](https://github.com/datasets/exchange-rates) (datos de la Reserva Federal). Ambos se descargan de un commit fijo. Las simulaciones usan semilla fija.
