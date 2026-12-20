---
title: "1. Introducción"
weight: 1
outputs: [html, slides]
---

[Abrir la presentación →](slides.html)

**Al terminar:** distingues una serie de tiempo de una muestra i.i.d. y conoces sus componentes.

## ¿Qué es una serie de tiempo?

Una serie de tiempo es una sucesión de observaciones $\{y_t\}_{t=1}^{T}$ indexadas por el tiempo.
A diferencia de una muestra i.i.d., las observaciones **dependen** de su pasado.

$$
y_t = T_t + S_t + \varepsilon_t, \qquad \varepsilon_t \sim \mathcal{N}(0, \sigma^2)
$$

![Serie simulada con tendencia](serie.png)

## Primer vistazo en Python

```python
import pandas as pd

df = pd.read_csv("ventas.csv", parse_dates=["fecha"], index_col="fecha")
df["ventas"].plot(title="Ventas mensuales")
```

{{< callout type="info" >}}
La autocorrelación $\rho_k = \operatorname{Corr}(y_t, y_{t-k})$ mide esa dependencia.
{{< /callout >}}

## Ejercicio

1. Descarga una serie de tu interés.
2. Grafícala y describe tendencia y estacionalidad.
