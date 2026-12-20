# Introducción a las series de tiempo

Semana 1 · Series de Tiempo · ITAM

---

## ¿Qué es una serie de tiempo?

- Observaciones ordenadas en el tiempo: $\{y_t\}_{t=1}^{T}$
- Las observaciones **dependen** de su pasado
- Objetivos: describir, explicar y **pronosticar**

---

## Modelo aditivo

$$
y_t = T_t + S_t + \varepsilon_t, \qquad \varepsilon_t \sim \mathcal{N}(0, \sigma^2)
$$

Autocorrelación de orden $k$:

$$
\rho_k = \frac{\operatorname{Cov}(y_t, y_{t-k})}{\operatorname{Var}(y_t)}
$$

---

## Una serie simulada

![Serie simulada con tendencia](serie.png)

---

## Primer vistazo en Python

```python
import pandas as pd

df = pd.read_csv("ventas.csv", parse_dates=["fecha"], index_col="fecha")
df["ventas"].plot(title="Ventas mensuales")
```

---

## Diapositiva larga (prueba de desborde)

- Punto uno: una serie de tiempo es una realización de un proceso estocástico.
- Punto dos: la estacionariedad débil pide media y covarianza constantes.
- Punto tres: el ruido blanco no tiene autocorrelación.
- Punto cuatro: la caminata aleatoria no es estacionaria.
- Punto cinco: diferenciar puede inducir estacionariedad.
- Punto seis: la ACF y la PACF guían la identificación.

$$
\gamma(h) = \operatorname{Cov}(y_t, y_{t+h}) = \mathbb{E}\big[(y_t-\mu)(y_{t+h}-\mu)\big]
$$

```python
import numpy as np

rng = np.random.default_rng(0)
eps = rng.normal(size=500)
y = np.cumsum(eps)              # caminata aleatoria
dy = np.diff(y)                 # primera diferencia
acf = [np.corrcoef(dy[:-k], dy[k:])[0, 1] for k in range(1, 21)]
for k, r in enumerate(acf, start=1):
    print(f"rezago {k:2d}: {r:+.3f}")
print("media:", dy.mean(), "varianza:", dy.var())
```
