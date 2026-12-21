# Autocorrelación, caminata aleatoria, ACF y PACF

Semana 2 · Series de Tiempo · ITAM

---

## Hoy

1. Tema 2.1 · Autocovarianza y autocorrelación
2. Tema 2.2 · La caminata aleatoria
3. Tema 2.3 · Autocorrelación parcial
4. Tema 2.4 · Leer la ACF y la PACF

La semana pasada: estacionariedad débil, $\gamma(s, t)$ que solo depende de $|s - t|$, ruido blanco y proyección lineal. Hoy convertimos $\gamma$ en la herramienta principal para ver dependencia.

---

# Tema 2.1

Autocovarianza y autocorrelación

---

## Mirar la dependencia: pares rezagados

![Pares (y_{t-h}, y_t) en Melbourne](rezagos.png)

Para cada rezago $h$, la nube de pares $(y_{t-h}, y_t)$. Melbourne: muy inclinada a 1 día, redonda a un trimestre, **negativa** a medio año, positiva a un año. Cada nube se resume con un número, su correlación; la colección de esos números es la ACF.

---

## La función de autocorrelación

$$
\gamma(h) = \operatorname{Cov}(Y_{t+h}, Y_t), \qquad \rho(h) = \frac{\gamma(h)}{\gamma(0)} = \operatorname{Corr}(Y_{t+h}, Y_t)
$$

![ACF teórica de dos procesos](acf_teorica.png)

Solo tiene sentido bajo estacionariedad: no depende de $t$. Si cada valor es $\phi$ veces el anterior más un choque nuevo, $\rho(h) = \phi^{|h|}$ (§2.1.2). ¿Qué propiedades tiene cualquier ACF?

---

## Propiedades

1. $\gamma(0) = \operatorname{Var}(Y_t) \ge 0$
2. Simetría: $\gamma(-h) = \gamma(h)$
3. $|\rho(h)| \le 1$ (Cauchy–Schwarz)
4. **Semidefinida positiva:** $\sum_i \sum_j a_i a_j\, \gamma(t_i - t_j) = \operatorname{Var}\big(\sum_i a_i Y_{t_i}\big) \ge 0$

![Una sucesión que no es ACF](semidefinida.png)

La 4 no sobra: $\rho(1) = 0.8$ y cero en lo demás daría varianzas negativas (§2.1.3). Con datos, ¿cómo se estima?

---

## La ACF muestral: el correlograma

$$
\hat\gamma(h) = \frac{1}{T}\sum_{t=1}^{T-h}(y_{t+h} - \bar y)(y_t - \bar y), \qquad \hat\rho(h) = \frac{\hat\gamma(h)}{\hat\gamma(0)}
$$

![Correlograma de Melbourne](correlograma.png)

Cada barra es una nube de pares rezagados (rojo: las cinco de antes). Se divide entre $T$, no $T - h$: así $\hat\rho$ también es semidefinida positiva (§2.1.4). ¿Qué barras son distintas de cero?

---

## Bandas bajo ruido blanco

![Bandas con 2000 series de ruido blanco](bandas.png)

Si la serie es i.i.d., $\hat\rho(h) \approx \mathcal{N}(0, 1/T)$: con 95 %, $|\hat\rho(h)| \le 1.96/\sqrt{T}$. La varianza $1/T$ sale de un cálculo directo; la normalidad la mostramos con simulación (§2.1.6). Siguiente paso: series que no son estacionarias, o antes dos cuidados al leer las bandas.

---

## Veinte barras, una se sale

![Porcentaje fuera de la banda](bandas.png)

Cada barra se sale 5 % de las veces por azar. Con 20 rezagos, en 57 % de las series de ruido blanco se sale **alguna**. Una barra suelta en el borde, en un rezago sin sentido, no es evidencia. El otro cuidado: el estimador mismo está sesgado.

---

## El sesgo de la ACF muestral

![Sesgo de la ACF muestral](sesgo_acf.png)

$$
\mathbb{E}[\hat\gamma(h)] \approx \frac{T - h}{T}\big(\gamma(h) - \operatorname{Var}(\bar Y)\big)
$$

Ruido blanco: centrada en $\approx -1/T$ (cálculo exacto en §2.1.5). Con dependencia fuerte, $\operatorname{Var}(\bar Y)$ es grande y el sesgo también: con $T = 50$, $\hat\rho(1)$ promedia $0.71$ en lugar de $0.8$. Ya sabemos leer la ACF de un proceso estacionario. ¿Y si no lo es?

---

# Tema 2.2

La caminata aleatoria

---

## Caminata aleatoria

$$
Y_t = \delta + Y_{t-1} + \varepsilon_t \quad\Longrightarrow\quad Y_t = y_0 + \delta\, t + \sum_{j=1}^t \varepsilon_j
$$

![Muchas trayectorias con y sin deriva](caminatas.png)

El proceso de la semana 1, ahora con deriva $\delta$. Cada choque se queda para siempre: el abanico se abre. Calculemos sus momentos.

---

## Media, varianza y autocovarianza

$$
\mu_t = y_0 + \delta t, \qquad \operatorname{Var}(Y_t) = t\sigma^2, \qquad \gamma(s, t) = \sigma^2 \min(s, t), \qquad \operatorname{Corr}(Y_t, Y_{t+h}) = \sqrt{\tfrac{t}{t+h}}
$$

![Momentos de la caminata contra las fórmulas](caminata_momentos.png)

Todo sale de sumar choques no correlacionados (§2.2.2). La correlación a distancia $h$ depende de **cuándo** miramos. ¿Qué dice eso de la estacionariedad?

---

## Por qué no es estacionaria

- Con deriva, la media $y_0 + \delta t$ cambia con $t$
- Con o sin deriva, la varianza $t\sigma^2$ crece
- $\gamma(t, t + h) = t\sigma^2$ depende de $t$, no solo de $h$

![El abanico de trayectorias](caminatas.png)

No tiene un nivel al que regresar: se queda donde la dejó el último choque. **No existe** una $\rho(h)$ teórica. Pero la ACF muestral siempre se puede calcular. ¿Qué muestra?

---

## Su ACF muestral decae lento

![ACF muestral de caminatas](caminata_acf.png)

Empieza en $\approx 1$ y baja casi en línea recta; con más datos, baja **más lento**. En un proceso estacionario pasa lo contrario. Es la huella de una serie sin nivel fijo (§2.2.4). ¿Cómo se quita?

---

## Diferenciar recupera el ruido

$$
\Delta Y_t = Y_t - Y_{t-1} = \delta + \varepsilon_t
$$

![Diferenciar una caminata con deriva](diferencias.png)

Las diferencias son i.i.d.: ACF de ruido blanco, y la deriva es su media, $\hat\delta = (y_T - y_1)/(T - 1)$ (§2.2.5). Siguiente paso: separar lo directo de lo indirecto en la ACF, o antes ver qué pronostica una caminata y una en datos reales.

---

## El mejor pronóstico de una caminata

$$
\mathbb{E}[Y_{t+h} \mid Y_1, \dots, Y_t] = Y_t + \delta h, \qquad \operatorname{Var}(\text{error}) = h\sigma^2
$$

![El abanico desde cualquier punto](caminatas.png)

Sin deriva: el último valor. La incertidumbre crece sin límite con el horizonte. Con $\delta = 0.2$ y $\sigma = 1$ hacen falta unos 100 pasos para que la deriva supere dos desviaciones estándar (§2.2.5). ¿Hay caminatas en datos reales?

---

## Tipo de cambio peso-dólar

![Tipo de cambio: nivel y diferencias](tipo_cambio.png)

El logaritmo del nivel: ACF de caminata. Sus diferencias (≈ cambio % diario): casi todo dentro de la banda. Mañana se pronostica, aproximadamente, con hoy (§2.2.6). Con caminatas y procesos estacionarios a la mano, separemos lo directo de lo indirecto.

---

# Tema 2.3

Autocorrelación parcial

---

## Correlación directa e indirecta

![Correlacionar residuos](pacf_idea.png)

Si $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$, $Y_t$ y $Y_{t-2}$ tienen correlación $0.64$, pero $Y_{t-2}$ solo actúa **a través de** $Y_{t-1}$. Al quitar a ambos lo que explica $y_{t-1}$, la correlación desaparece.

---

## La PACF

$$
\alpha(k) = \operatorname{Corr}\Big(Y_t - L(Y_t \mid 1, \mathbf{Z}),\; Y_{t-k} - L(Y_{t-k} \mid 1, \mathbf{Z})\Big), \qquad \mathbf{Z} = (Y_{t-1}, \dots, Y_{t-k+1})
$$

![Los tres pasos](pacf_idea.png)

$L$ es la proyección lineal de la semana 1 (§1.4.8); $\alpha(1) = \rho(1)$. Es la correlación que queda después de quitar los rezagos intermedios (§2.3.2). Hacer dos proyecciones por rezago es incómodo; hay un atajo.

---

## Un atajo: el último coeficiente

**Teorema.** Si $L(Y_t \mid 1, Y_{t-1}, \dots, Y_{t-k}) = \beta_0 + \phi_{k1} Y_{t-1} + \dots + \phi_{kk} Y_{t-k}$, entonces $\alpha(k) = \phi_{kk}$.

![Dos cálculos de la PACF de las manchas solares](pacf_calculo.png)

Por la fórmula de la proyección, $\boldsymbol{\phi}_k = \boldsymbol{\Gamma}_k^{-1}\boldsymbol{\gamma}_k$, con $\boldsymbol{\Gamma}_k = [\gamma(i - j)]$. Con datos se usa $\hat\rho$: las dos formas coinciden. Las bandas son las mismas, $\pm 1.96/\sqrt{T}$ (§2.3.4).

---

## ACF y PACF lado a lado

![Tres procesos simulados](acf_pacf_simulados.png)

Ruido blanco: nada en ninguna. Cada valor depende del anterior: ACF $0.8^h$, PACF solo en $k = 1$. Choque actual más parte del anterior: al revés. Dos resúmenes de la misma información, cada uno ve lo que el otro esconde (§2.3.5). Siguiente paso: series reales, o antes ver de dónde salen estas formas.

---

## El caso $k = 2$

$$
\alpha(2) = \frac{\rho(2) - \rho(1)^2}{1 - \rho(1)^2}
$$

![Tercera fila: ACF corta, PACF larga](acf_pacf_simulados.png)

$\rho(1)^2$ es lo que se esperaría si todo pasara por $Y_{t-1}$. Con $Y_t = \varepsilon_t + 0.8\,\varepsilon_{t-1}$: $\rho(1) \approx 0.49$, $\rho(2) = 0$ y $\alpha(2) \approx -0.31$. El choque compartido no se observa y hay que reconstruirlo con todo el pasado (§2.3.5).

---

## Por qué funciona el atajo

Con $U = Y_{t-k} - L(Y_{t-k} \mid 1, \mathbf{Z})$, la parte **nueva** de $Y_{t-k}$:

$$
L(Y_t \mid 1, \mathbf{Z}, Y_{t-k}) = L(Y_t \mid 1, \mathbf{Z}) + b\, U, \qquad b = \frac{\operatorname{Cov}(Y_t, U)}{\operatorname{Var}(U)}
$$

![Residuos contra residuos](pacf_idea.png)

$b$ es la pendiente del panel derecho; por estacionariedad los dos residuos tienen la misma varianza, así que la pendiente es la correlación (§2.3.3). ¿Y en la caminata?

---

## La PACF de una caminata

![ACF y PACF de una caminata](caminata_pacf.png)

ACF lenta; PACF con un solo valor cerca de 1: la proyección sobre el pasado es $Y_{t-1}$ y el error es el choque nuevo. Pasemos a leer series reales.

---

# Tema 2.4

Leer la ACF y la PACF

---

## Huellas de tendencia y estacionalidad

![Patrones simulados](patrones.png)

Tendencia: $\hat\rho(h) \approx 1 - 3h/T$, casi recta (igual que una caminata). Estacionalidad de periodo $m$: $\hat\rho(h) \approx c \cos(2\pi h/m)$. Ambas: decaimiento lento con jorobas en $m, 2m, \dots$ Derivaciones en §2.4.1–2.4.2. ¿Se ven en datos reales?

---

## Pasajeros aéreos

![ACF y PACF de los pasajeros y de su diferencia](pasajeros_acf.png)

Nivel: la tendencia domina. La primera diferencia quita la tendencia y deja ver la estacionalidad: $\hat\rho(12) = 0.83$, $\hat\rho(24) = 0.70$. La amplitud que crece con el nivel sigue ahí (§2.4.3). Resumamos las huellas en una guía.

---

## Una guía de lectura

| ACF muestral | Lectura probable |
|---|---|
| Empieza cerca de 1, decae lento y casi recto | Tendencia o caminata: diferenciar y volver a mirar |
| Oscila con periodo fijo $m$ | Estacionalidad de calendario |
| Oscilación que se amortigua | Ciclo sin periodo fijo |
| Pocos rezagos grandes, luego nada | Dependencia de corto plazo: ver la PACF |
| Todo dentro de la banda | Sin dependencia lineal: revisar los cuadrados |

Grafica la serie primero; no leas rezagos mayores que $T/4$. Siguiente paso: preguntas, o practicar con más series reales.

---

## Temperatura en Melbourne

![ACF y PACF de Melbourne](melbourne_acf.png)

Estacionalidad anual: la ACF es casi un coseno con picos en 365, 730 y 1095 días. Con $T = 3650$ la banda es angosta y hasta dependencias pequeñas se salen: la pregunta práctica es si son grandes (§2.4.4). Un ciclo sin periodo fijo se ve distinto.

---

## Manchas solares

![ACF y PACF de las manchas solares](manchas_acf.png)

Máximo de $0.55$ a los 125 meses (≈ 10.5 años), pero la oscilación **se amortigua**: los ciclos duran de 8 a 17 años y se desfasan. Periodo fijo → oscilación que persiste; ciclo irregular → amortiguada (§2.4.4). ¿Y una serie sin estructura evidente?

---

## Nacimientos diarios

![ACF y PACF de los nacimientos](nacimientos_acf.png)

Tres huellas débiles a la vez: corto plazo ($\hat\rho(1) = 0.22$), un nivel que sube en otoño y picos en 7, 14, 21, 28: un patrón semanal (§2.4.5). Lo típico: varias dependencias pequeñas, ninguna dominante. Por último, una serie donde la ACF casi no ve nada.

---

## Sin correlación ≠ nada que predecir

![ACF de las diferencias y de sus cuadrados](tipo_cambio_cuadrados.png)

Las diferencias del tipo de cambio casi no tienen autocorrelación, sus **cuadrados** sí: tras días agitados vienen días agitados. Es la diferencia de martingala de la semana 1 en datos reales; la banda supone i.i.d. y aquí es optimista (§2.4.6).

---

## Para pensar

- Si revuelves al azar los días de Melbourne, ¿cómo se ven la ACF y la PACF?
- Ventas semanales de una tienda: ¿en qué rezagos esperas picos? ¿Y si fueran diarias?
- ¿Existe un proceso estacionario con $\rho(1) = 0.9$ y $\rho(2) = 0$?
- La caminata sin deriva tiene media constante. ¿Por qué no basta para ser estacionaria?
