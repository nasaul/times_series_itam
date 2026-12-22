---
title: "2. Autocorrelación"
weight: 2
outputs: [html, slides]
---

[Abrir la presentación →](slides.html)

**Al terminar:** calculas e interpretas la función de autocorrelación (ACF) y la de autocorrelación parcial (PACF) de una serie; demuestras sus propiedades; sabes de dónde salen las bandas $\pm 1.96/\sqrt{T}$ y qué sesgo tiene la ACF muestral; derivas los momentos de la caminata aleatoria y explicas por qué no es estacionaria y qué hace la primera diferencia; evitas correlaciones espurias; eliges pocos rezagos con una razón para cada uno; y reconoces en un correlograma los patrones de tendencia, estacionalidad y dependencia de corto plazo.

Estas notas acompañan a la presentación y desarrollan cada resultado paso a paso: las diapositivas muestran el enunciado y la figura; aquí está la derivación completa. Usamos sin repetir lo de la semana 1: momentos de un proceso (§1.5), estacionariedad débil (§1.6.2), ruido blanco y diferencias de martingala (§1.6.3), la varianza de una suma (§1.4.2), la matriz de covarianzas semidefinida positiva (§1.4.3) y la proyección lineal (§1.4.8).

**La pregunta de la semana: ¿qué valores del pasado ayudan a explicar el de hoy?** Cada tema resuelve un problema que deja abierto el anterior:

1. **¿Cuánto se parece hoy a hace $h$ días?** La ACF lo mide, rezago por rezago (tema 2.1). Pero supone que la serie es estacionaria.
2. **¿Y si no lo es?** La ACF muestral engaña; la caminata aleatoria es el caso principal, y diferenciar lo arregla (tema 2.2). Pero aun con series estacionarias, la ACF mezcla lo directo con lo heredado.
3. **¿Qué rezagos importan por sí mismos?** La PACF quita lo que ya explican los intermedios (tema 2.3). Pero las series reales mezclan tendencia, estacionalidad y corto plazo.
4. **¿Qué hago frente a una serie nueva?** Leer ambas funciones y elegir pocos rezagos, con una razón para cada uno (tema 2.4).

Tres palabras que conviene no confundir. Un **rezago** es un valor pasado: $Y_{t-h}$ es el rezago $h$ de $Y_t$. Una **diferencia** es una operación, restar un rezago: $Y_t - Y_{t-h}$. El **drift** es una constante de un proceso particular, la caminata aleatoria: lo que sube en promedio por paso (§2.2.2).

## Tema 2.1 Autocovarianza y autocorrelación

En la semana 1 definimos la función de autocovarianza $\gamma(s, t) = \operatorname{Cov}(Y_s, Y_t)$ de cualquier proceso, y vimos que bajo estacionariedad débil solo depende de la distancia $h = |s - t|$. Esta semana la estudiamos como objeto principal: es el resumen de la dependencia temporal que usaremos para todo lo que sigue.

### 2.1.1 Mirar la dependencia: pares rezagados

Antes de las fórmulas, una forma de ver la dependencia. Para un rezago $h$ formamos los pares $(y_{t-h}, y_t)$, $t = h + 1, \dots, T$, y los dibujamos como nube. Si la serie fuera i.i.d., todas las nubes serían redondas; si hay dependencia, la nube se inclina.

![Pares (y_{t-h}, y_t) en la temperatura de Melbourne](rezagos.png)

En la temperatura mínima diaria de Melbourne (3650 observaciones, 1981–1990), la nube de $h = 1$ está muy inclinada (correlación $0.77$): un día frío suele seguir a otro día frío. A una semana sigue inclinada ($0.58$), a un trimestre es redonda ($-0.01$), a medio año se inclina al revés ($-0.51$: seis meses después de un día frío suele hacer calor) y a un año vuelve a ser positiva ($0.53$). Cada nube se resume en un número, su correlación; la ACF es la colección de esos números para todos los rezagos.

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

Con una sola realización $y_1, \dots, y_T$ estimamos $\gamma$ y $\rho$ con promedios temporales. En §1.6.4 definimos la ergodicidad para la media; aquí necesitamos la misma idea para las covarianzas: que el promedio temporal de los productos $(Y_{t+h} - \mu)(Y_t - \mu)$ se acerque a su esperanza $\gamma(h)$ cuando $T$ crece. Lo tomamos como supuesto. Con $\bar y = \frac{1}{T}\sum_{t=1}^T y_t$,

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

**La cuenta a mano.** Tomemos $T = 6$ datos: $3, 4, 5, 6, 7, 5$.

*Paso 1: centrar.* $\bar y = 30/6 = 5$ y $d_t = y_t - \bar y$ es $(-2, -1, 0, 1, 2, 0)$.

*Paso 2: rezago 0.* $\sum_t d_t^2 = 4 + 1 + 0 + 1 + 4 + 0 = 10$, así que $\hat\gamma(0) = 10/6$. El factor $1/T$ se cancela en $\hat\rho(h)$, y basta dividir entre 10.

*Paso 3: multiplicar la serie por ella misma recorrida $h$ lugares y sumar.*
$$
\begin{aligned}
h = 1:&\quad (-1)(-2) + (0)(-1) + (1)(0) + (2)(1) + (0)(2) = 4 &&\Rightarrow \hat\rho(1) = 0.4 \\
h = 2:&\quad (0)(-2) + (1)(-1) + (2)(0) + (0)(1) = -1 &&\Rightarrow \hat\rho(2) = -0.1 \\
h = 3:&\quad (1)(-2) + (2)(-1) + (0)(0) = -4 &&\Rightarrow \hat\rho(3) = -0.4 \\
h = 4:&\quad (2)(-2) + (0)(-1) = -4 &&\Rightarrow \hat\rho(4) = -0.4 \\
h = 5:&\quad (0)(-2) = 0 &&\Rightarrow \hat\rho(5) = 0
\end{aligned}
$$

![La serie, los productos a un rezago y el correlograma](acf_mano.png)

*Una comprobación.* Las cinco autocorrelaciones suman $0.4 - 0.1 - 0.4 - 0.4 + 0 = -\frac12$. No es casualidad: como $\sum_t d_t = 0$,
$$
0 = \Big(\sum_{t=1}^T d_t\Big)^2 = \sum_{t=1}^T d_t^2 + 2\sum_{h=1}^{T-1}\sum_{t=1}^{T-h} d_{t+h}\, d_t ,
$$
y dividiendo entre $\sum_t d_t^2$ queda $\sum_{h=1}^{T-1}\hat\rho(h) = -\frac12$ para **cualquier** serie no constante. Sirve para revisar la aritmética y deja una lección: el correlograma completo siempre tiene barras negativas, aunque la verdadera ACF sea positiva. Es otra cara del sesgo de §2.1.5.

La banda que veremos en §2.1.6 sería $\pm 1.96/\sqrt{6} \approx \pm 0.80$: con seis datos, ninguna de estas barras se distingue de cero.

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

### 2.1.6 Bandas bajo ruido blanco i.i.d.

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

![Bandas ±1.96/√T con 2000 series de ruido blanco i.i.d.](bandas.png)

La simulación lo confirma con 2000 series de ruido blanco i.i.d. de largo $T = 200$. A la izquierda, el correlograma de una de ellas: todo dentro de la banda salvo una barra ($h = 14$), que se sale apenas. En el centro, el histograma de $\hat\rho(1)$ en las 2000 series contra la densidad $\mathcal{N}(0, 1/T)$. A la derecha, el porcentaje de series con $\hat\rho(h)$ fuera de la banda en cada rezago: alrededor de 5 %, como debe ser (un poco menos en rezagos grandes, por el factor $(T - h)/T$).

**Tres advertencias de lectura.**

1. **Comparaciones múltiples.** Cada barra tiene 5 % de probabilidad de salirse por azar. Con 20 rezagos, si fueran independientes, la probabilidad de que **alguna** se salga es $1 - 0.95^{20} \approx 0.64$; en la simulación fue 57 %. Una barra suelta apenas fuera de la banda, en un rezago sin interpretación, no es evidencia de nada. Una barra muy fuera, o varias seguidas, o en un rezago con sentido (12 en datos mensuales), sí. La figura de abajo muestra una serie i.i.d. con dos barras fuera y cuántas se salen en cada una de las 2000 series; §2.1.7 resume todas las barras en una sola prueba.
2. **La banda es para i.i.d., no para cualquier ruido blanco.** Si $\{Y_t\}$ es una diferencia de martingala (§1.6.3), el cálculo de la varianza sigue funcionando para los términos cruzados: si $s < t$, el índice mayor $t + h$ aparece una sola vez y $\mathbb{E}[Y_{t+h} \mid \text{pasado}] = 0$ los anula. Pero los términos diagonales valen $\mathbb{E}[Y_{t+h}^2 Y_t^2]$, que con rachas de volatilidad (valores grandes seguidos de valores grandes) es mayor que $\sigma^4$. La banda $\pm 1.96/\sqrt{T}$ queda entonces demasiado angosta y se salen más barras de lo esperado. Lo veremos en el tipo de cambio (§2.4.6).
3. **La banda es para cada $\hat\rho(h)$ cuando la verdadera es cero.** No sirve para decir si dos barras distintas de cero son distintas entre sí.

![Barras fuera de la banda en ruido blanco i.i.d.](veinte_barras.png)

### 2.1.7 Una sola prueba para muchas barras: Ljung–Box

La primera advertencia deja un problema: si reviso $H$ barras, ¿cómo decido si **el conjunto** es compatible con el azar? La idea es sumar los cuadrados de todas y comparar el total con lo que daría una serie i.i.d.

**Paso 1: estandarizar y sumar.** Por §2.1.6, si la serie es i.i.d., $\sqrt{T}\,\hat\rho(h) \approx \mathcal{N}(0, 1)$ y los rezagos distintos son aproximadamente independientes. La suma de los cuadrados de $H$ normales estándar independientes tiene, por definición, distribución **ji-cuadrada con $H$ grados de libertad**, $\chi^2_H$, que tiene media $H$. Entonces
$$
\sum_{h=1}^H \big(\sqrt{T}\,\hat\rho(h)\big)^2 = T\sum_{h=1}^H \hat\rho(h)^2 \;\approx\; \chi^2_H .
$$
Esta primera versión es el estadístico de Box–Pierce.

**Paso 2: una varianza más precisa.** Con $T$ moderado, $1/T$ exagera un poco la varianza de $\hat\rho(h)$, sobre todo en rezagos grandes. Si los datos son i.i.d. normales con media conocida $0$, la varianza se puede calcular exactamente. Sean $N_h = \sum_{t=1}^{T-h} Y_{t+h} Y_t$, $D = \sum_{t=1}^T Y_t^2$ y $R_h = N_h/D$.

- *Numerador.* Por el cálculo de §2.1.6, $\mathbb{E}[N_h^2] = (T - h)\,\sigma^4$.
- *Denominador.* $\mathbb{E}[D] = T\sigma^2$ y, como $\mathbb{E}[Y_t^4] = 3\sigma^4$ en la normal, $\operatorname{Var}(Y_t^2) = 3\sigma^4 - \sigma^4 = 2\sigma^4$ y $\operatorname{Var}(D) = 2T\sigma^4$. Entonces $\mathbb{E}[D^2] = 2T\sigma^4 + T^2\sigma^4 = T(T + 2)\,\sigma^4$.
- *Cociente.* $R_h$ no cambia si multiplicamos toda la serie por una constante: solo depende de la **dirección** del vector $(Y_1, \dots, Y_T)$, no de su longitud $\sqrt{D}$. La densidad de $T$ normales i.i.d. con media cero solo depende de la longitud, así que todas las direcciones son igualmente probables sea cual sea la longitud: dirección y longitud son independientes. Luego $R_h$ y $D$ son independientes y
$$
\mathbb{E}[N_h^2] = \mathbb{E}[R_h^2 D^2] = \mathbb{E}[R_h^2]\,\mathbb{E}[D^2] \quad\Longrightarrow\quad \operatorname{Var}(R_h) = \mathbb{E}[R_h^2] = \frac{T - h}{T(T + 2)},
$$
porque $\mathbb{E}[R_h] = 0$ por simetría: cambiar el signo de $Y_t$ en bloques alternados de $h$ instantes no altera la distribución de los datos y cambia el signo de $N_h$.

**Paso 3: el estadístico.** Dividiendo cada $\hat\rho(h)^2$ entre esa varianza y sumando, queda el estadístico de **Ljung–Box**:
$$
Q = T(T + 2)\sum_{h=1}^H \frac{\hat\rho(h)^2}{T - h} \;\approx\; \chi^2_H \quad \text{si la serie es i.i.d.}
$$
Valores grandes de $Q$ son evidencia de dependencia. Con $H = 20$, se rechaza "la serie es i.i.d." al 5 % si $Q > 31.41$, el cuantil $0.95$ de $\chi^2_{20}$.

![Distribución de Q y porcentaje de alarmas](ljung_box.png)

A la izquierda, $Q$ en las 2000 series i.i.d. de §2.1.6 contra la densidad $\chi^2_{20}$. A la derecha, el porcentaje de series que da una alarma: con la regla "alguna barra fuera" es 57 %; con $Q$ es 7 %, cerca del 5 % prometido (la aproximación no es perfecta con $T = 200$). Cuando sí hay dependencia, $Y_t = 0.25\,Y_{t-1} + \varepsilon_t$, $Q$ la detecta en 52 % de las series.

**Cómo usarla.**

- Dice **que** hay dependencia lineal, no **en qué rezago**. Para eso hay que mirar las barras.
- $H$ se elige antes de ver los datos. Si la dependencia está en un solo rezago, sumar muchos rezagos irrelevantes la diluye.
- No rechazar no prueba que la serie sea i.i.d.: puede faltar información, o la dependencia puede no ser lineal (§2.4.6).
- También se aplica a los residuos de una proyección, para ver si quedó dependencia sin explicar. Ahí los grados de libertad se reducen aproximadamente en el número de rezagos estimados.

## Tema 2.2 La caminata aleatoria

En la semana 1 usamos el proceso $Y_t = \varepsilon_1 + \dots + \varepsilon_t$ como ejemplo de proceso no estacionario (§1.5.1, §1.6.2). Tiene nombre: es la **caminata aleatoria**, y es probablemente el modelo más importante de series no estacionarias: precios de activos, tipos de cambio e inventarios acumulados se parecen a ella. Ahora la estudiamos con drift y con su ACF.

### 2.2.1 Qué pasa si la serie no es estacionaria

La ACF muestral es una fórmula: siempre devuelve números. El problema es qué estiman. Dos casos simulados con $T = 400$, uno por cada condición de la estacionariedad débil (§1.6.2).

![Dos series no estacionarias y sus ACF muestrales](no_estacionaria.png)

**Cambia la media.** En la primera fila, $Y_t = 0.01\,t + \varepsilon_t$ con $\varepsilon_t$ i.i.d. $\mathcal{N}(0, 1)$. Los choques son independientes, y la covarianza verdadera lo refleja: para $h \ne 0$,
$$
\operatorname{Cov}(Y_{t+h}, Y_t) = \operatorname{Cov}(\varepsilon_{t+h}, \varepsilon_t) = 0,
$$
porque $0.01\,t$ es una constante para cada $t$. Sin embargo, $\hat\rho(1) = 0.58$ y $\hat\rho(20) = 0.48$. La covarianza verdadera mide desviaciones respecto de $\mu_t = 0.01\,t$; la muestral, respecto de un solo $\bar y$. Escribiendo $Y_t - \bar Y \approx (\mu_t - \bar\mu) + \varepsilon_t$, con $\bar\mu$ el promedio de las $\mu_t$, y tomando la esperanza del producto,
$$
\mathbb{E}\big[(Y_{t+h} - \bar Y)(Y_t - \bar Y)\big] \approx (\mu_{t+h} - \bar\mu)(\mu_t - \bar\mu) + \underbrace{\operatorname{Cov}(\varepsilon_{t+h}, \varepsilon_t)}_{0},
$$
que es positivo para casi todo $t$: los dos valores están del mismo lado de $\bar\mu$. La ACF muestral mide la tendencia, no la dependencia. En el panel derecho, la ACF del ruido solo ($\hat\rho(1) = 0.04$) está dentro de la banda. La forma exacta que deja una tendencia está en §2.4.1.

**Cambia la dependencia.** En la segunda fila, $Y_t = \phi\, Y_{t-1} + \varepsilon_t$ con $\phi = 0.8$ en la primera mitad y $\phi = -0.8$ en la segunda. La media es cero siempre y la varianza $\sigma^2/(1 - \phi^2)$ es la misma en las dos mitades, salvo la transición; lo que cambia es $\gamma$. Como las dos mitades pesan casi igual, la autocovarianza muestral de toda la serie es aproximadamente el promedio de las dos:
$$
\hat\rho(h) \approx \tfrac12\,(0.8)^h + \tfrac12\,(-0.8)^h = \begin{cases} 0.8^h & h \text{ par} \\ 0 & h \text{ impar.} \end{cases}
$$
En la simulación, $\hat\rho(1)$ vale $0.85$ en la primera mitad, $-0.74$ en la segunda y $0.22$ en toda la serie; $\hat\rho(2)$ vale $0.71$, $0.54$ y $0.64$. Quien lea solo la ACF de toda la serie concluiría que ayer importa poco y antier mucho, y eso no es cierto en ningún momento.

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

**El mejor pronóstico.** Como los choques futuros son independientes del pasado y tienen media cero, por §1.4.5 y §1.4.6,
$$
\mathbb{E}[Y_{t+h} \mid Y_1, \dots, Y_t] = \mathbb{E}\Big[Y_t + \delta h + \sum_{j=t+1}^{t+h}\varepsilon_j \,\Big|\, Y_1, \dots, Y_t\Big] = Y_t + \delta\, h,
$$
usando "lo conocido sale" para $Y_t$ y la propiedad de independencia para los choques futuros. Su error tiene varianza $\operatorname{Var}\big(\sum_{j=t+1}^{t+h}\varepsilon_j\big) = h\sigma^2$, que crece sin límite con el horizonte (en esta fórmula $h$ es el horizonte, cuántos pasos adelante, no un rezago): el abanico de la figura de trayectorias, visto desde cualquier punto (abajo, 100 futuros posibles desde $t = 100$ con $\delta = 0.2$ y $\sigma = 1$). Sin drift, el mejor pronóstico cuadrático es **el último valor observado**. Equivalentemente, $Y_t - \delta t$ es una martingala: sus incrementos $\varepsilon_t$ son diferencias de martingala (§1.6.3).

![Futuros posibles de una caminata con drift](caminata_pronostico.png)

### 2.2.4 Por qué no es estacionaria

La estacionariedad débil pide media constante y $\gamma(s, t)$ función solo de $|s - t|$ (§1.6.2). La caminata falla en las dos con drift, y en la segunda sin él:

- **Media:** $\mu_t = y_0 + \delta t$ cambia con $t$ si $\delta \ne 0$.
- **Varianza:** $\operatorname{Var}(Y_t) = t\sigma^2$ crece con $t$, haya o no drift. Para un proceso estacionario sería constante, $\gamma(0)$.
- **Autocovarianza:** $\gamma(t, t + h) = t\sigma^2$ depende de $t$ con $h$ fijo: los pares $(Y_5, Y_{15})$ y $(Y_{190}, Y_{200})$ están a la misma distancia y tienen covarianzas $5\sigma^2$ y $190\sigma^2$.

![Distribución de la caminata en tres instantes](caminata_cortes.png)

La figura muestra los histogramas de $Y_{10}$, $Y_{50}$ e $Y_{200}$ en 4000 caminatas: sin drift se ensanchan sin moverse; con drift, además se desplazan.

En particular, **la caminata no tiene ACF** en el sentido de §2.1.2: no existe una función $\rho(h)$ que dependa solo de $h$. Tampoco es ergódica para nada útil: en §1.6.5 vimos que la varianza de la media muestral de una caminata crece como $T/3$.

Hay una lectura sencilla del problema: la caminata no tiene un nivel al que regresar. Un proceso estacionario con media $\mu$ oscila alrededor de $\mu$; la caminata se queda donde la dejó el último choque y desde ahí sigue. Por eso la banda de las trayectorias se abre como $\sqrt{t}$.

### 2.2.5 Su ACF muestral decae lento

Aunque la caminata no tenga ACF teórica, **la ACF muestral siempre se puede calcular**: la fórmula de §2.1.4 solo necesita números. La pregunta es qué se ve.

![ACF muestral de caminatas](caminata_acf.png)

A la izquierda, en gris, la ACF muestral de 30 caminatas sin drift de largo $T = 200$, y en rojo el promedio de 300. Para comparar, en azul el promedio de la ACF muestral del proceso estacionario $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$. La del proceso estacionario cae geométricamente y en unos 10 rezagos está dentro de la banda; la de la caminata empieza en $\approx 0.97$ y baja casi en línea recta: el promedio de $\hat\rho(10)$ es $0.69$ y el de $\hat\rho(30)$, $0.27$.

¿Por qué? Una explicación intuitiva (no es una demostración): $Y_{t+h} = Y_t + (\text{suma de } h \text{ choques})$. Dentro de la muestra, las desviaciones del nivel respecto de $\bar y$ son del orden de toda la excursión de la trayectoria, que crece con $T$, mientras que lo que se agrega en $h$ pasos crece con $h$. Así que $y_{t+h} - \bar y$ y $y_t - \bar y$ se parecen mucho mientras $h$ sea pequeño frente a $T$, y $\hat\rho(h)$ depende sobre todo de $h/T$. Por eso, a la derecha, con más datos la ACF muestral promedio decae **más lento**: con $T = 1600$ sigue arriba de 0.7 en el rezago 60. En un proceso estacionario pasa lo contrario: más datos acercan $\hat\rho(h)$ a una $\rho(h)$ fija.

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
\frac{1}{T-1}\sum_{t=2}^{T} \Delta y_t = \frac{y_T - y_1}{T - 1},
$$
porque la suma es telescópica. Es la pendiente de la recta que une la primera y la última observación.

![Diferenciar una caminata con drift](diferencias.png)

La figura muestra una caminata con drift $\delta = 0.2$ y $\sigma = 1$: su ACF muestral decae lento; la de sus diferencias está dentro de la banda, y el promedio de las diferencias estima el drift. Diferenciar no pierde información: con $y_1$ y las diferencias se reconstruye la serie, $y_t = y_1 + \sum_{s=2}^t \Delta y_s$.

**Con y sin drift.** Las dos caminatas tienen la misma varianza $t\sigma^2$, la misma autocovarianza y la misma ACF muestral de las diferencias. Lo único que cambia es la media: sin drift las trayectorias se abren alrededor de $y_0$; con drift, alrededor de la recta $y_0 + \delta t$. Pero aun con drift, una trayectoria individual puede pasar mucho tiempo lejos de la recta: la desviación estándar $\sigma\sqrt{t}$ crece, y con $\delta = 0.2$, $\sigma = 1$ hacen falta $t \approx 100$ pasos para que el drift acumulado ($20$) sea el doble de la desviación estándar ($10$). En series cortas, distinguir un drift de la pura suerte de los choques es difícil.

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

**Por qué más datos no ayudan.** Para que las cuentas sean cortas, usemos la versión sin restar medias, $C_T = \sum_t X_t Y_t \big/ \sqrt{\sum_t X_t^2 \sum_t Y_t^2}$, con $X_0 = Y_0 = 0$ y $\sigma = 1$. Comparemos el tamaño típico del numerador y del denominador.

*Numerador.* Tiene media cero, porque $\mathbb{E}[X_t Y_t] = \mathbb{E}[X_t]\mathbb{E}[Y_t] = 0$. Su segundo momento, por la independencia entre las dos caminatas y $\gamma(s, t) = \min(s, t)$ (§2.2.3), es
$$
\mathbb{E}\Big[\Big(\sum_{t=1}^T X_t Y_t\Big)^2\Big] = \sum_{s=1}^T\sum_{t=1}^T \mathbb{E}[X_s X_t]\,\mathbb{E}[Y_s Y_t] = \sum_{s=1}^T\sum_{t=1}^T \min(s, t)^2 .
$$
Aproximando la suma por una integral, y usando que hay dos mitades iguales ($s < t$ y $t < s$),
$$
\sum_{s,t} \min(s, t)^2 \approx 2\int_0^T s^2\,(T - s)\, ds = 2\Big(\frac{T^4}{3} - \frac{T^4}{4}\Big) = \frac{T^4}{6}.
$$
El tamaño típico del numerador es entonces $T^2/\sqrt{6}$.

*Denominador.* $\mathbb{E}\big[\sum_t X_t^2\big] = \sum_{t=1}^T t \approx T^2/2$, y lo mismo para $Y$. Su tamaño típico es $T^2/2$.

*Cociente.* Los dos crecen como $T^2$, así que $T$ se cancela: $C_T$ no se acerca a cero por más datos que haya. Comparemos con dos series i.i.d. independientes: el numerador tiene varianza $\sum_t \mathbb{E}[X_t^2]\mathbb{E}[Y_t^2] = T$, o sea tamaño $\sqrt{T}$, y el denominador es $\approx T$; el cociente es de tamaño $1/\sqrt{T}$ y sí se va a cero. Es lo que muestra la última columna de la tabla. (Comparar tamaños típicos no es una demostración de convergencia, pero explica las dos escalas.)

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

**Una pista en las diferencias.** La ACF muestral del nivel no las distingue: decae lento en ambas. Las diferencias sí. En la caminata, $\Delta Y_t = \delta + \varepsilon_t$ y $\rho(h) = 0$ para $h \ge 1$. En la tendencia más ruido,
$$
\Delta Y_t = a + \delta t + \varepsilon_t - \big(a + \delta(t - 1) + \varepsilon_{t-1}\big) = \delta + \varepsilon_t - \varepsilon_{t-1}.
$$
Por bilinealidad,
$$
\gamma(0) = \operatorname{Var}(\varepsilon_t) + \operatorname{Var}(\varepsilon_{t-1}) = 2\sigma^2, \qquad
\gamma(1) = \operatorname{Cov}(\varepsilon_{t+1} - \varepsilon_t,\ \varepsilon_t - \varepsilon_{t-1}) = -\operatorname{Var}(\varepsilon_t) = -\sigma^2,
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

![Pendiente entre residuos](pacf_pendiente.png)

La figura lo comprueba con 5000 datos de $Y_t = 0.5\,Y_{t-1} + 0.3\,Y_{t-2} + \varepsilon_t$ y $k = 2$: la pendiente entre los residuos, el coeficiente de $y_{t-2}$ en la regresión con los dos rezagos y la correlación de los residuos dan $0.294$, cerca del verdadero $0.3$.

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
Se lee bien: $\rho(1)^2$ es la correlación entre $Y_t$ y $Y_{t-2}$ que se esperaría si todo pasara por $Y_{t-1}$ en dos pasos iguales; $\alpha(2)$ mide el exceso de $\rho(2)$ sobre eso, reescalado. En la figura, cada recta cruza el cero justo en $\rho(2) = \rho(1)^2$; a la izquierda de ese punto, $\alpha(2)$ es negativa.

![alpha(2) en función de rho(2)](pacf_k2.png)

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

**La caminata aleatoria.** El mismo argumento del proceso que depende del anterior, con $\phi = 1$, sugiere que la proyección de $Y_t$ sobre su pasado es $Y_{t-1}$ (más el drift): el error es $\varepsilon_t$, no correlacionado con el pasado. La caminata no es estacionaria, así que la PACF teórica no está definida, pero la muestral sale como era de esperar: $\hat\alpha(1) \approx 1$ y lo demás dentro o cerca de la banda.

![ACF y PACF muestrales de una caminata](caminata_pacf.png)

### 2.3.6 ¿Y si importan los rezagos 1, 2 y 365?

Una pregunta natural con datos diarios: si la serie depende de los dos días anteriores y también del mismo día del año pasado, ¿hay que incluir todos los rezagos hasta el 365? **No: basta con los que importan.** Lo vemos con un proceso estacionario de media cero,
$$
Y_t = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + \phi_{365} Y_{t-365} + \varepsilon_t, \qquad \phi_1 = 0.5,\ \phi_2 = 0.2,\ \phi_{365} = 0.25,
$$
donde $\varepsilon_t$ no está correlacionado con el pasado de $Y$.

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
Hace falta $P(Y_{t-365})$: proyectar un valor sobre los 364 que le **siguen**. Por la simetría en el tiempo de §2.3.3, sus coeficientes son los mismos que al proyectar un valor sobre los 364 que le preceden, leídos por distancia. Llamemos $c_j$ al coeficiente de $Y_{t-j}$ en $P(Y_t)$. En $P(Y_{t-365})$, el valor a distancia 1 de $Y_{t-365}$ es $Y_{t-364}$ y tiene coeficiente $c_1$; el valor a distancia 364 es $Y_{t-1}$ y tiene coeficiente $c_{364}$. Igualando los coeficientes de $Y_{t-364}$ y de $Y_{t-1}$ en la ecuación de arriba:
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

**¿Y por qué no incluir los 365, por si acaso?** Porque hay que estimarlos. Supongamos que estimamos por mínimos cuadrados $p$ coeficientes con $n$ observaciones, y que los verdaderos son $\boldsymbol\beta$ (muchos de ellos cero). Para un dato nuevo con rezagos $\mathbf{x}$, el error de pronóstico es
$$
y - \mathbf{x}^\top\hat{\boldsymbol\beta} = \varepsilon - \mathbf{x}^\top(\hat{\boldsymbol\beta} - \boldsymbol\beta).
$$
El choque nuevo $\varepsilon$ es independiente de $\hat{\boldsymbol\beta}$, que se calculó con datos anteriores, así que las varianzas se suman. Usamos la aproximación $\operatorname{Var}(\hat{\boldsymbol\beta}) \approx \frac{\sigma^2}{n}\boldsymbol\Sigma^{-1}$, con $\boldsymbol\Sigma = \mathbb{E}[\mathbf{x}\mathbf{x}^\top]$, y tratamos a $\mathbf{x}$ como independiente de $\hat{\boldsymbol\beta}$ (es casi cierto si el dato nuevo está lejos de los que se usaron para estimar). Entonces, con la traza,
$$
\mathbb{E}\big[(\mathbf{x}^\top(\hat{\boldsymbol\beta} - \boldsymbol\beta))^2\big]
\approx \operatorname{tr}\Big(\boldsymbol\Sigma \cdot \frac{\sigma^2}{n}\boldsymbol\Sigma^{-1}\Big) = \frac{\sigma^2}{n}\operatorname{tr}(\mathbf{I}_p) = \sigma^2\,\frac{p}{n},
$$
y el error cuadrático medio es
$$
\text{ECM} \approx \sigma^2\Big(1 + \frac{p}{n}\Big).
$$
**Cada coeficiente cuesta $\sigma^2/n$, sirva o no.** Con 10 años de datos diarios quedan $n = 3650 - 365 = 3285$ observaciones útiles; los 365 rezagos y la constante dan $p/n = 366/3285 \approx 0.11$.

![Error en datos nuevos según los rezagos usados](costo_rezagos.png)

La simulación (20 series; 10 años para estimar y otros 10 para evaluar; $\sigma^2 = 1$) da un error de $1.005$ con los rezagos 1, 2 y 365, y de $1.133$ con los 365: **13 % más**. Es algo más que el 11 % de la aproximación, que se queda corta cuando $p$ no es pequeño frente a $n$. Omitir el 365 cuesta $1.150$: incluir todo por si acaso es casi tan caro como no haber visto el rezago importante. En cambio, agregar los rezagos 3 a 30 cuesta poco, $1.013$. El problema no es tener algún rezago de más, sino cientos.

**En la práctica.** Los candidatos son dos grupos: los primeros rezagos, hasta donde la PACF se apague, y los del calendario (7 y 365 en datos diarios, 12 en mensuales) con un vecino o dos si la PACF lo pide. Si revisas 365 barras, espera unas $0.05 \cdot 365 \approx 18$ fuera de la banda por azar; una barra en el rezago 213 no es un hallazgo.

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

Tendencia y caminata aleatoria dejan **la misma huella** en la ACF muestral: decaimiento lento y casi lineal. La ACF del nivel no las distingue; §2.2.9 muestra una pista en la ACF de las diferencias.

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
- **Un patrón semanal:** la ACF tiene picos en 7, 14, 21 y 28 días, y la PACF en 7 y 21. Es una estacionalidad con $m = 7$ (§2.4.2), débil frente al ruido diario: el día de la semana importa un poco.

Es un caso más típico que los anteriores: varias dependencias pequeñas y reales, ninguna dominante, que un pronóstico puede aprovechar solo en parte.

### 2.4.6 Sin correlación no es lo mismo que nada que predecir

Volvamos a las diferencias del logaritmo del tipo de cambio de §2.2.7, $r_t$. Su ACF está casi toda dentro de la banda, pero la de sus **cuadrados** $r_t^2$ no: $\hat\rho_{r^2}(1) = 0.22$, $\hat\rho_{r^2}(2) = 0.15$, $\hat\rho_{r^2}(3) = 0.11$.

![ACF de las diferencias y de sus cuadrados](tipo_cambio_cuadrados.png)

Es el ejemplo central de §1.6.3 en datos reales: el signo del cambio de mañana es (linealmente) impredecible, pero su **tamaño** no: después de días agitados vienen días agitados. Las diferencias se parecen a una diferencia de martingala, no a una sucesión i.i.d. Cuidado con la palabra: "diferencia" a secas es la operación $\Delta Y_t = Y_t - Y_{t-1}$; "diferencia de martingala" es el nombre de un tipo de proceso. Coinciden en un caso: los incrementos de una martingala, como la caminata sin drift, son una diferencia de martingala (§2.2.3). Dos consecuencias:

- La ACF solo ve dependencia lineal en la media. Para buscar dependencia en la dispersión, mira la ACF de $r_t^2$ o de $|r_t|$.
- Las bandas $\pm 1.96/\sqrt{T}$ suponen i.i.d. Con rachas de volatilidad, la varianza de $\hat\rho(h)$ es mayor que $1/T$ (§2.1.6, advertencia 2), así que es normal que se salgan algunas barras más de lo esperado, como las 4 de 40 que vimos.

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

**Paso 5: ¿quedó algo?** Si los rezagos bastan, los residuos deben parecer ruido. Su ACF está dentro de la banda salvo el 21 ($0.17$), y el estadístico de Ljung–Box baja a $Q = 13.3$, sin evidencia de dependencia hasta el rezago 20 (ese $Q$ no incluye al 21).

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

- Si revuelves al azar el orden de los días de Melbourne, ¿cómo se ve la ACF muestral? ¿Y la PACF? ¿Qué rezago se sale de la banda?
- Una tienda reporta ventas semanales. ¿En qué rezagos esperas picos de la ACF? ¿Y si las ventas fueran diarias?
- ¿Puede existir un proceso estacionario con $\rho(1) = 0.9$ y $\rho(2) = 0$? Usa la fórmula de $\alpha(2)$ o la matriz $3 \times 3$ $[\rho(i-j)]$.
- La caminata aleatoria sin drift tiene media constante. ¿Por qué eso no basta para que sea estacionaria?
- En tu trabajo, ¿qué serie esperarías que se pareciera a una caminata aleatoria? ¿Qué significaría eso para pronosticarla?

## Referencias

- Hyndman, R. J. y Athanasopoulos, G. *Forecasting: Principles and Practice*, 3.ª ed. [otexts.com/fpp3](https://otexts.com/fpp3/), secs. 2.8–2.9 (autocorrelación y ruido blanco) y 9.1 (diferencias y caminata aleatoria).
- Shumway, R. H. y Stoffer, D. S. *Time Series Analysis and Its Applications*, 4.ª ed., Springer, secs. 1.4–1.6.
- Granger, C. W. J. y Newbold, P. (1974). Spurious regressions in econometrics. *Journal of Econometrics*, 2(2), 111–120 (correlación espuria).
- Ljung, G. M. y Box, G. E. P. (1978). On a measure of lack of fit in time series models. *Biometrika*, 65(2), 297–303.
- Brockwell, P. J. y Davis, R. A. *Introduction to Time Series and Forecasting*, 3.ª ed., Springer, secs. 1.4, 2.1 y 2.5 (propiedades de la ACF, función parcial y bandas).

## Datos y figuras

Las figuras se generan con [`figuras.py`](figuras.py) desde la raíz del repo:

```bash
uv run --with polars --with matplotlib site/content/semanas/02-autocorrelacion/figuras.py
```

El script implementa la ACF muestral (§2.1.4) y la PACF muestral por los dos caminos de §2.3.4, y comprueba que coinciden. Fuentes: pasajeros aéreos, temperatura mínima de Melbourne, manchas solares y nacimientos diarios del repositorio público [jbrownlee/Datasets](https://github.com/jbrownlee/Datasets); tipo de cambio peso-dólar diario de [datasets/exchange-rates](https://github.com/datasets/exchange-rates) (datos de la Reserva Federal). Ambos se descargan de un commit fijo. Las simulaciones usan semilla fija.
