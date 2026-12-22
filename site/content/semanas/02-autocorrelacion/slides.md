# Autocorrelación, caminata aleatoria, ACF y PACF

Semana 2 · Series de Tiempo · ITAM

---

## ¿Qué valores del pasado ayudan a explicar el de hoy?

| Tema | Pregunta | Herramienta |
|---|---|---|
| 2.1 | ¿Cuánto se parece hoy a hace $h$ días? | ACF |
| 2.2 | ¿Y si la serie no es estacionaria? | Caminata aleatoria, diferenciar |
| 2.3 | ¿Qué rezagos importan por sí mismos? | PACF |
| 2.4 | ¿Qué hago frente a una serie nueva? | Leer ambas y elegir rezagos |

Un **rezago** es un valor pasado: $Y_{t-h}$ es el rezago $h$. Cada tema resuelve un problema que deja abierto el anterior.

---

# Tema 2.1

Autocovarianza y autocorrelación

**Sabemos:** en un proceso estacionario, la covarianza solo depende de la distancia (semana 1).

**Falta:** medirla con datos. **¿Cuánto se parece hoy a hace $h$ días?**

---

## Hoy se parece a ayer, y también a hace un año

![Pares (y_{t-h}, y_t) en Melbourne](rezagos.png)

Temperatura mínima en Melbourne. Cada nube junta los pares $(y_{t-h}, y_t)$ de un rezago $h$: muy inclinada a 1 día, redonda a un trimestre, **negativa** a medio año, positiva a un año. Resumamos cada nube con un número: su correlación.

---

## La ACF: una correlación por cada rezago

$$
\gamma(h) = \operatorname{Cov}(Y_{t+h}, Y_t), \qquad \rho(h) = \frac{\gamma(h)}{\gamma(0)} = \operatorname{Corr}(Y_{t+h}, Y_t)
$$

![ACF teórica de dos procesos](acf_teorica.png)

Si cada valor es $\phi$ veces el anterior más un choque nuevo, $\rho(h) = \phi^{|h|}$ (§2.1.2). Escribir $\rho(h)$, sin $t$, **supone estacionariedad**; en el tema 2.2 veremos qué pasa cuando no la hay. Antes, ¿puede cualquier sucesión ser una ACF?

---

## No cualquier sucesión es una ACF

1. $\gamma(0) = \operatorname{Var}(Y_t) \ge 0$
2. Simetría: $\gamma(-h) = \gamma(h)$
3. $|\rho(h)| \le 1$ (Cauchy–Schwarz)
4. **Semidefinida positiva:** $\sum_i \sum_j a_i a_j\, \gamma(t_i - t_j) = \operatorname{Var}\big(\sum_i a_i Y_{t_i}\big) \ge 0$

![Una sucesión que no es ACF](semidefinida.png)

La 4 no sobra: $\rho(1) = 0.8$ y cero en lo demás daría varianzas negativas (§2.1.3). Ya sabemos qué es una ACF; ahora hay que estimarla con una sola serie.

---

## El correlograma estima la ACF con una sola serie

$$
\hat\gamma(h) = \frac{1}{T}\sum_{t=1}^{T-h}(y_{t+h} - \bar y)(y_t - \bar y), \qquad \hat\rho(h) = \frac{\hat\gamma(h)}{\hat\gamma(0)}
$$

![Correlograma de Melbourne](correlograma.png)

Cada barra resume una nube (rojo: las cinco de antes): cerca de $\frac{T-h}{T}$ veces su correlación. Se divide entre $T$, no $T - h$: así $\hat\rho$ también es semidefinida positiva (§2.1.4). Hagamos la cuenta una vez a mano.

---

## A mano: seis datos bastan para calcularla

Serie: $3, 4, 5, 6, 7, 5$. Media $\bar y = 5$; desviaciones $d = (-2, -1, 0, 1, 2, 0)$; $\sum d_t^2 = 10$.

![La serie, los productos a un rezago y el correlograma](acf_mano.png)

$$
\hat\rho(1) = \frac{(-1)(-2) + (0)(-1) + (1)(0) + (2)(1) + (0)(2)}{10} = 0.4
$$

Calcula $\hat\rho(2)$ y $\hat\rho(3)$ (respuesta en §2.1.4). Con seis datos la banda es $\pm 0.80$: ninguna barra se distingue de cero. ¿De dónde sale esa banda?

---

## La banda separa dependencia de azar

![Bandas con 2000 series de ruido blanco i.i.d.](bandas.png)

Si la serie es i.i.d., $\hat\rho(h) \approx \mathcal{N}(0, 1/T)$: con 95 %, $|\hat\rho(h)| \le 1.96/\sqrt{T}$. La varianza $1/T$ sale de un cálculo directo; la normalidad la mostramos con simulación. No vale para cualquier ruido blanco: con rachas de volatilidad queda angosta (§2.1.6). Con la ACF y su banda ya podemos medir cuánto se parece hoy al pasado, un rezago a la vez.

---

## Con veinte barras, alguna se sale por azar

![Barras fuera de la banda en ruido blanco i.i.d.](veinte_barras.png)

Cada barra se sale alrededor de 5 % de las veces. Con 20 rezagos, en 57 % de las series i.i.d. se sale **alguna**. Una barra suelta, en un rezago sin sentido, no es evidencia. Hace falta una sola prueba para las veinte.

---

## Ljung–Box: una sola prueba para todas las barras

$$
Q = T(T + 2)\sum_{h=1}^{H} \frac{\hat\rho(h)^2}{T - h} \;\approx\; \chi^2_H \quad \text{si la serie es i.i.d.}
$$

![Distribución de Q y porcentaje de alarmas](ljung_box.png)

Suma de $H$ normales estándar al cuadrado (§2.1.7). Con $H = 20$ rechaza si $Q > 31.41$: la falsa alarma baja de 57 % a 7 %. El precio: dice que **hay** dependencia, no en qué rezago. Queda un detalle del estimador: su sesgo.

---

## Con series cortas, la ACF muestral se queda corta

![Sesgo de la ACF muestral](sesgo_acf.png)

$$
\mathbb{E}[\hat\gamma(h)] \approx \frac{T - h}{T}\big(\gamma(h) - \operatorname{Var}(\bar Y)\big)
$$

Ruido blanco: centrada en $\approx -1/T$ (cálculo exacto en §2.1.5). Con dependencia fuerte, $\operatorname{Var}(\bar Y)$ es grande y el sesgo también: con $T = 50$, $\hat\rho(1)$ promedia $0.71$ en lugar de $0.8$. Todo esto vale para procesos estacionarios.

---

# Tema 2.2

La caminata aleatoria

**Sabemos:** la ACF mide cuánto se parece hoy a cada rezago.

**Falla:** supone que la serie es estacionaria. **¿Y si no lo es?**

---

## Sin estacionariedad, la ACF muestral engaña

![Dos series no estacionarias y sus ACF muestrales](no_estacionaria.png)

**Arriba** cambia la media: el ruido es independiente, pero la ACF sale cerca de $0.5$ en todos los rezagos, porque mide la tendencia. **Abajo** cambia la dependencia: $\hat\rho(1)$ es $0.85$ en una mitad, $-0.74$ en la otra y $0.22$ en total, que no describe a ninguna (§2.2.1). Veamos el caso no estacionario más importante.

---

## Caminata aleatoria: cada choque se queda para siempre

$$
Y_t = \delta + Y_{t-1} + \varepsilon_t \quad\Longrightarrow\quad Y_t = y_0 + \delta\, t + \sum_{j=1}^t \varepsilon_j
$$

![Muchas trayectorias con y sin drift](caminatas.png)

Es el proceso simulado de la semana 1, ahora con nombre y con **drift** $\delta$: lo que sube en promedio por paso. El drift es una constante, no una operación. ¿Qué tan rápido se abre el abanico?

---

## Su varianza crece y su correlación depende de $t$

$$
\mu_t = y_0 + \delta t, \qquad \operatorname{Var}(Y_t) = t\sigma^2, \qquad \gamma(s, t) = \sigma^2 \min(s, t), \qquad \operatorname{Corr}(Y_t, Y_{t+h}) = \sqrt{\tfrac{t}{t+h}}
$$

![Momentos de la caminata contra las fórmulas](caminata_momentos.png)

Sin drift y con $\sigma = 1$ es el $\operatorname{Var}(Y_t) = t$ de la semana 1 (§2.2.3). La correlación a distancia $h$ depende de **cuándo** miramos, justo lo que la estacionariedad prohíbe.

---

## La caminata no es estacionaria, ni siquiera sin drift

![Distribución de la caminata en tres instantes](caminata_cortes.png)

- Con drift, la media $y_0 + \delta t$ cambia con $t$
- Con o sin drift, la varianza $t\sigma^2$ crece
- $\gamma(t, t + h) = t\sigma^2$ depende de $t$, no solo de $h$

**No existe** una $\rho(h)$ teórica (§2.2.4). Pero la ACF muestral siempre se puede calcular. ¿Qué muestra?

---

## Su ACF muestral decae lento

![ACF muestral de caminatas](caminata_acf.png)

Empieza en $\approx 1$ y baja casi en línea recta; con más datos, baja **más lento**. En un proceso estacionario, más datos la acercan a una $\rho(h)$ fija. Es la huella de una serie sin nivel fijo (§2.2.5). Se quita con una resta.

---

## Diferenciar recupera el ruido

$$
\Delta Y_t = Y_t - Y_{t-1} = \delta + \varepsilon_t
$$

![Diferenciar una caminata con drift](diferencias.png)

**Rezago** $Y_{t-1}$: un valor pasado. **Diferencia** $\Delta Y_t$: una operación. **Drift** $\delta$: la media de las diferencias, $\hat\delta = (y_T - y_1)/(T - 1)$ (§2.2.6). ¿Qué pasa si olvidamos diferenciar?

---

## Dos caminatas independientes parecen relacionadas

![Correlación espuria entre caminatas independientes](espuria.png)

Son independientes por construcción y su correlación es $0.85$. Elegimos un par llamativo, pero no es raro: en 39 % de los pares, $|\text{corr}| > 0.5$, y **más datos no ayudan** (§2.2.8). Al diferenciar, desaparece. Se llama **correlación espuria**. Primero estacionariedad, luego correlaciones.

---

## Desde hoy, el mejor pronóstico es el último valor más el drift

$$
\mathbb{E}[Y_{t+h} \mid Y_1, \dots, Y_t] = Y_t + \delta h, \qquad \operatorname{Var}(\text{error}) = h\sigma^2
$$

![Futuros posibles de una caminata](caminata_pronostico.png)

Sin drift: el último valor. A $h$ pasos (horizonte, ya no rezago) la incertidumbre crece sin límite (§2.2.3). Busquemos una caminata en datos reales.

---

## El peso-dólar se comporta como una caminata

![Tipo de cambio: nivel y diferencias](tipo_cambio.png)

El logaritmo del nivel: ACF de caminata. Sus diferencias (≈ cambio % diario): casi todo dentro de la banda. Mañana se pronostica, aproximadamente, con hoy (§2.2.7). Pero no toda serie que sube es una caminata.

---

## ¿Tendencia o caminata con drift? Depende de si el choque se queda

![Respuesta a un choque y ACF de las diferencias](tendencia_o_drift.png)

Las dos suben $0.2$ por paso y su ACF decae lento. Tendencia + ruido: el choque se olvida y la serie regresa a la recta. Caminata: se queda. Una pista está en las **diferencias**: $\rho(1) = -\tfrac12$ si era tendencia + ruido, $0$ si era caminata (§2.2.9). En ambos casos, primero se quita lo no estacionario.

---

# Tema 2.3

Autocorrelación parcial

**Sabemos:** medir la dependencia, y volver estacionaria una serie antes de medirla.

**Falla:** la ACF mezcla lo directo con lo heredado. **¿Qué rezagos importan por sí mismos?**

---

## Antier influye en hoy solo a través de ayer

![Dependencia directa y heredada](directa_indirecta.png)

En $Y_t = 0.8\,Y_{t-1} + \varepsilon_t$, la ACF dice $\rho(2) = 0.64$, pero $Y_{t-2}$ no aparece en la ecuación. Esa correlación pasa por $Y_{t-1}$. Para ver lo directo hay que quitar lo que ya explica el intermedio.

---

## La PACF quita lo que explican los intermedios

La **autocorrelación parcial** en el rezago $k$, $\alpha(k)$, es la correlación entre $Y_t$ y $Y_{t-k}$ después de quitar lo que explican los rezagos intermedios $\mathbf{Z}$ (§2.3.2):

$$
\alpha(k) = \operatorname{Corr}\Big(Y_t - L(Y_t \mid 1, \mathbf{Z}),\; Y_{t-k} - L(Y_{t-k} \mid 1, \mathbf{Z})\Big), \qquad \mathbf{Z} = (Y_{t-1}, \dots, Y_{t-k+1})
$$

![Correlacionar residuos en tres pasos](pacf_idea.png)

$L$: proyección lineal de la semana 1 (§1.4.8). Sin intermedios, $\alpha(1) = \rho(1)$. Aquí baja de $0.62$ a casi cero (§2.3.1). Dos proyecciones por rezago son incómodas; hay un atajo.

---

## Un atajo: proyectar sobre los dos rezagos a la vez

$$
L(Y_t \mid 1, Y_{t-1}, Y_{t-2}) = \beta_0 + \phi_{21}\, Y_{t-1} + \phi_{22}\, Y_{t-2} \quad\Longrightarrow\quad \alpha(2) = \phi_{22}
$$

![Coeficientes al proyectar sobre uno y sobre dos rezagos](pacf_ultimo.png)

Es la misma serie: el coeficiente de antier da el mismo $-0.04$ que la correlación de residuos. En $\phi_{kj}$, $k$ es cuántos rezagos usa la proyección y $j$, a cuál pertenece el coeficiente. ¿Pasa con cualquier $k$?

---

## La PACF es el último coeficiente de una proyección

**Teorema.** Al proyectar $Y_t$ sobre $1, Y_{t-1}, \dots, Y_{t-k}$, el coeficiente del último rezago es la PACF: $\alpha(k) = \phi_{kk}$ (§2.3.3).

![Dos cálculos de la PACF de las manchas solares](pacf_calculo.png)

Los dos cálculos coinciden y las bandas son las mismas (§2.3.4). Veamos ACF y PACF juntas.

---

## Cada una ve lo que la otra esconde

![Tres procesos simulados](acf_pacf_simulados.png)

Ruido blanco: nada en ninguna. Cada valor depende del anterior: ACF $0.8^h$, PACF solo en $k = 1$. Choque actual más parte del anterior: al revés (§2.3.5). La ACF dice cuánto se parece hoy a cada rezago; la PACF, cuáles agregan algo nuevo.

---

## La PACF en 2 mide el exceso sobre lo heredado

$$
\alpha(2) = \frac{\rho(2) - \rho(1)^2}{1 - \rho(1)^2}
$$

![alpha(2) en función de rho(2)](pacf_k2.png)

$\rho(1)^2$ es lo que se esperaría si todo pasara por $Y_{t-1}$. En $Y_t = \varepsilon_t + 0.8\,\varepsilon_{t-1}$, $\rho(2) = 0$ es **menos** de lo heredado y por eso $\alpha(2) \approx -0.31$ (§2.3.5). Falta ver por qué el atajo da este mismo número.

---

## El atajo funciona porque la pendiente es la correlación

$$
L(Y_t \mid 1, \mathbf{Z}, Y_{t-k}) = L(Y_t \mid 1, \mathbf{Z}) + b\, U, \qquad U = Y_{t-k} - L(Y_{t-k} \mid 1, \mathbf{Z})
$$

![Pendiente entre residuos](pacf_pendiente.png)

$b$ es el coeficiente de $Y_{t-k}$ y también la pendiente entre residuos. Por estacionariedad, los dos residuos tienen la misma varianza, así que pendiente = correlación (§2.3.3). Probémoslo en la caminata.

---

## En la caminata, ayer lo dice casi todo

![ACF y PACF de una caminata](caminata_pacf.png)

ACF lenta; PACF con un solo valor cerca de 1: la proyección sobre el pasado es $Y_{t-1}$ y el error es el choque nuevo. Aquí basta un rezago. ¿Y si importa uno muy lejano?

---

## Si importan 1, 2 y 365, usa 1, 2 y 365

$$
Y_t = 0.5\, Y_{t-1} + 0.2\, Y_{t-2} + 0.25\, Y_{t-365} + \varepsilon_t
$$

![ACF y PACF teóricas con rezagos 1, 2 y 365](rezago365.png)

No hay que agregar los rezagos 3 a 364: su coeficiente es **cero** al proyectar sobre los 365. La PACF vale exactamente $0.25$ en 365 y cero después (§2.3.6). Pero mira las barras justo antes de 365.

---

## Dos trampas al leer un rezago lejano

![El rezago 364 y el caso de Melbourne](rezago365_trampas.png)

**Izquierda:** $\alpha(364) = 0.13$, aunque su coeficiente es cero. Al calcularla, 365 todavía no está incluido y su vecino toma parte de su efecto. **Derecha:** en Melbourne la ACF en 365 es $0.48$, pero la PACF es $-0.02$: los rezagos intermedios ya dicen en qué época del año estamos (§2.3.6). ¿Y si, por si acaso, incluimos todos?

---

## Estimar rezagos de más cuesta casi tanto como omitir uno

![Error en datos nuevos según los rezagos usados](costo_rezagos.png)

Con 10 años de datos diarios, usar los 365 rezagos sube el error 13 % frente a usar los tres correctos. Cada coeficiente inútil agrega ruido: el error crece cerca de $p/n$ (§2.3.6). Candidatos razonables: los primeros rezagos y los del calendario.

---

# Tema 2.4

Leer la ACF y la PACF

**Sabemos:** la ACF mide el parecido total; la PACF, lo que aporta cada rezago.

**Falta:** los datos reales mezclan todo. **¿Qué hago frente a una serie nueva?**

---

## Tendencia y estacionalidad dejan huellas reconocibles

![Patrones simulados](patrones.png)

Tendencia: $\hat\rho(h) \approx 1 - 3h/T$, casi recta. Estacionalidad de periodo $m$: $\hat\rho(h) \approx c \cos(2\pi h/m)$. Ambas: decaimiento lento con jorobas en $m, 2m, \dots$ (§2.4.1–2.4.2). Busquémoslas en una serie real.

---

## En los pasajeros, la tendencia esconde la estacionalidad

![ACF y PACF de los pasajeros y de su diferencia](pasajeros_acf.png)

Nivel: la tendencia domina. La primera diferencia la quita y deja ver la estacionalidad: $\hat\rho(12) = 0.83$, $\hat\rho(24) = 0.70$. Pero la diferencia se abre con el tiempo: las oscilaciones crecen junto con el nivel (§2.4.3). Juntemos las huellas en una guía.

---

## Una guía de lectura

| ACF muestral | Lectura probable |
|---|---|
| Empieza cerca de 1, decae lento y casi recto | Tendencia o caminata: diferenciar y volver a mirar |
| Oscila con periodo fijo $m$ | Estacionalidad de calendario |
| Oscilación que se amortigua | Ciclo sin periodo fijo, como las manchas solares de la semana 1 |
| Pocos rezagos grandes, luego nada | Dependencia de corto plazo: ver la PACF |
| Todo dentro de la banda | Sin dependencia lineal |

Grafica la serie primero y no leas rezagos mayores que $T/4$. Pongámosla a prueba.

---

## Actividad: ¿qué correlograma es de cada serie?

![Cinco series y cinco pares de correlogramas en desorden](adivina.png)

En equipos, 10 minutos: empareja A–E con 1–5 y di **qué huella** te convenció.

---

## Respuestas: cada huella tiene su proceso

![Cada serie con su correlograma](adivina_respuestas.png)

**A–4** cada valor depende del anterior. **B–3** caminata. **C–1** ruido blanco. **D–5** periodo 12. **E–2** depende del anterior con signo negativo. A y B son la pareja difícil (§2.4.8). Ahora, una serie real de principio a fin.

---

## Caso, paso 1: separar, graficar y mirar

![Nacimientos: serie, ACF y PACF de los primeros 275 días](caso_mirar.png)

Reservamos los últimos 90 días (split temporal, semana 1) y elegimos solo con los primeros 275. Hay dependencia, aunque débil: ninguna barra pasa de $0.25$. En la ACF se salen 7 barras de 28, cuando por azar esperaríamos 1 o 2. En la PACF quedan tres: 1, 7 y 21.

---

## Caso, paso 2: elegir pocos rezagos, con una razón

| Rezago | $\hat\alpha(k)$ | ¿Tiene sentido? | Decisión |
|---|---|---|---|
| 1 | $0.19$ | Ayer | Entra |
| 7 | $0.18$ | Mismo día de la semana | Entra |
| 21 | $0.24$ | Tres semanas; 14 no aparece | En duda |
| Los demás, hasta 28 | dentro de la banda | — | Fuera |

$$
\hat y_t = 24.65 + 0.18\, y_{t-1} + 0.23\, y_{t-7}
$$

Coeficientes por mínimos cuadrados: la proyección lineal de la semana 1, con datos. La banda es $\pm 0.12$. La PACF propone; el calendario ayuda a decidir (§2.4.9). Falta comprobar que alcanza.

---

## Caso, paso 3: revisar lo que queda y evaluar

![ACF de los residuos y error por conjunto de rezagos](caso_elegir.png)

En los residuos solo sobresale el 21. En los 90 días nuevos, unos pocos rezagos bajan el error cerca de 9 % frente a la media; con 28 rezagos el ajuste se ve mejor, pero el pronóstico es **33 % peor** que la media (§2.4.9). Ese es el método: graficar, volver estacionaria, ACF, PACF, elegir pocos y comprobar.

---

## Melbourne: un periodo fijo persiste

![ACF y PACF de Melbourne](melbourne_acf.png)

Estacionalidad anual: la ACF es casi un coseno con picos en 365, 730 y 1095 días. Con 3650 observaciones la banda es angosta y hasta dependencias pequeñas se salen: la pregunta práctica es si son grandes (§2.4.4). Un ciclo sin periodo fijo se ve distinto.

---

## Manchas solares: un ciclo irregular se amortigua

![ACF y PACF de las manchas solares](manchas_acf.png)

Máximo de $0.55$ a los 125 meses (≈ 10.5 años), pero la oscilación **se amortigua**: los ciclos duran de 8 a 17 años y se desfasan (§2.4.4). Hasta aquí la ACF siempre vio algo; hay series donde casi no ve nada.

---

## Sin correlación todavía puede haber algo que predecir

![ACF de las diferencias y de sus cuadrados](tipo_cambio_cuadrados.png)

Las diferencias del tipo de cambio casi no tienen autocorrelación, sus **cuadrados** sí: tras días agitados vienen días agitados. Se parecen a la "diferencia de martingala" de la semana 1, que es un tipo de proceso, no la operación $Y_t - Y_{t-1}$; la banda supone i.i.d. y aquí es optimista (§2.4.6). Repasemos con algunos razonamientos equivocados.

---

## Repaso: ¿qué falla en cada razonamiento?

1. "La ACF sale alta en 30 rezagos: necesito 30 rezagos."
2. "Una barra de 20 se salió de la banda: la serie no es ruido."
3. "Las ventas de helado y el precio del dólar tienen correlación $0.8$: uno explica al otro."
4. "El drift es la diferencia entre hoy y ayer."
5. "La ACF es alta en 365: la dependencia directa con hace un año es fuerte."
6. "La PACF en 364 está fuera de la banda: ese rezago debe entrar."

En parejas: elige dos, di qué falla y con qué figura de hoy lo mostrarías (discusión en §2.4.10).

---

## Para pensar

- Si revuelves al azar los días de Melbourne, ¿cómo se ven la ACF y la PACF?
- Ventas semanales de una tienda: ¿en qué rezagos esperas picos? ¿Y si fueran diarias?
- ¿Existe un proceso estacionario con $\rho(1) = 0.9$ y $\rho(2) = 0$?
- La caminata sin drift tiene media constante. ¿Por qué no basta para ser estacionaria?

**¿Qué valores del pasado ayudan a explicar el de hoy?** Ya tenemos cómo buscarlos.
