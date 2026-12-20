# Descomposición de series

Semana 2 · Series de Tiempo · ITAM

---

## Componentes

- **Tendencia** $T_t$: movimiento de largo plazo
- **Estacionalidad** $S_t$: patrón de periodo fijo
- **Residuo** $\varepsilon_t$: lo que queda

---

## Media móvil centrada

$$
\hat{T}_t = \frac{1}{m} \sum_{j=-k}^{k} y_{t+j}, \qquad m = 2k + 1
$$

---

## Componentes estimados

![Componentes de la serie](componentes.png)

---

## En Python

```python
from statsmodels.tsa.seasonal import seasonal_decompose

res = seasonal_decompose(df["ventas"], model="additive", period=12)
res.plot()
```

---

## Preguntas

¿Cuándo conviene un modelo **multiplicativo**?
