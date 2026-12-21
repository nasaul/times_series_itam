---
title: Temario Primavera 2027
linkTitle: Temario
weight: 1
---

## Objetivo general

Que el estudiante construya, evalúe y use pronósticos de series de tiempo para tomar decisiones bajo incertidumbre, eligiendo con criterio entre modelos clásicos, de machine learning, de deep learning y fundacionales.

## Objetivos específicos

Al terminar el curso, el estudiante será capaz de:

1. **Distinguir series de tiempo de ML tradicional:** dependencia temporal, no estacionariedad y por qué un split aleatorio no sirve. *(Semanas 1–2)*
2. **Evaluar pronósticos correctamente:** baselines, métricas y validación cruzada temporal. *(Semana 3 y todo el curso)*
3. **Ajustar y comparar familias de modelos** (clásicos, ML, deep learning, fundacionales) y producir pronósticos jerárquicos coherentes. *(Semanas 4–7, 9, 11–14)*
4. **Generar y evaluar pronósticos probabilísticos:** cuantiles, intervalos y conformal prediction. *(Semana 8)*
5. **Tomar decisiones con pronósticos:** costos asimétricos y por qué el mejor pronóstico no siempre es la mejor decisión. *(Semanas 10 y 15)*
6. **Leer y criticar literatura reciente** de series de tiempo y explicarla ante el grupo. *(Exposiciones, semanas 2–15)*

## Semanas

Clase 1 (lun), Clase 2 (mié) y Laboratorio (jue), 19:00–20:30. Fechas en [calendario](calendario.md).

| Sem | Fechas | Tema | Bloque |
|---|---|---|---|
| 1 | 11–14 ene | Qué es una serie de tiempo; formato panel (`unique_id`, `ds`, `y`); repaso de probabilidad; estacionariedad, ergodicidad, ruido blanco y diferencias de martingala | Fundamentos |
| 2 | 18–21 ene | Autocorrelación, caminata aleatoria; ACF/PACF | Fundamentos |
| 3 | 25–28 ene | Baselines (naive, naive estacional, drift); métricas; validación cruzada temporal | Fundamentos |
| 4 | 3–4 feb | *(1 clase: lun 1 feriado)* Descomposición STL/MSTL; transformaciones Box-Cox | Fundamentos |
| 5 | 8–11 feb | Suavizamiento exponencial: SES, Holt, Holt-Winters, ETS | Clásicos |
| 6 | 15–18 feb | ARIMA I: AR, MA, diferenciación, identificación | Clásicos |
| 7 | 22–25 feb | ARIMA II: SARIMA, AutoARIMA, variables exógenas | Clásicos |
| 8 | 1–4 mar | Pronóstico probabilístico: cuantiles, pinball, CRPS, cobertura, conformal | Probabilístico |
| 9 | 8–11 mar | ML: lags, ventanas, calendario; modelos globales; `mlforecast` + LightGBM | ML |
| 10 | 17–18 mar | *(1 clase: lun 15 feriado)* Del pronóstico a la decisión I: newsvendor y cuantil óptimo | Negocio |
| — | 22–27 mar | Semana Santa | — |
| 11 | 29 mar–1 abr | Deep learning I: MLP, RNN, N-BEATS, NHITS | Deep learning |
| 12 | 5–8 abr | Deep learning II: Transformers (TFT, PatchTST) | Deep learning |
| 13 | 12–15 abr | Modelos fundacionales: TimesFM, Chronos; zero-shot vs. fine-tuning | Fundacionales |
| 14 | 19–22 abr | Jerárquicos: coherencia, reconciliación BU/TD/MinT | Jerárquicos |
| 15 | 26–29 abr | Decisiones II: demanda intermitente, política de inventario; el mejor forecast ≠ la mejor decisión | Negocio |
| 16 | 3–6 may | *Por definir* (candidato: inferencia causal) | Por definir |
| 17 | 10–12 may | Presentaciones finales (lun 10 y mié 12) | Proyecto |

Temas fuera del temario que pueden entrar como artículos a exponer: anomalías, VAR (y causalidad si no ocupa la semana 16).

## Stack tecnológico

- **Python:** 3.13 (gestionado con `uv`).
- **Manejo de datos:** `polars`.
- **Ecosistema Nixtla:** `utilsforecast`, `statsforecast`, `mlforecast`, `neuralforecast`, `hierarchicalforecast`.
- **Modelos fundacionales:** `timesfm`, `chronos-forecasting`.
