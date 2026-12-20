---
title: "2. Descomposición"
weight: 2
outputs: [html, slides]
---

[Abrir la presentación →](slides.html)

**Al terminar:** separas una serie en tendencia, estacionalidad y residuo.

## Descomposición clásica

La tendencia se estima con una media móvil centrada de orden $m$:

$$
\hat{T}_t = \frac{1}{m} \sum_{j=-k}^{k} y_{t+j}, \qquad m = 2k + 1
$$

![Componentes de la serie](componentes.png)

## En Python

```python
from statsmodels.tsa.seasonal import seasonal_decompose

res = seasonal_decompose(df["ventas"], model="additive", period=12)
res.plot()
```
