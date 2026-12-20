---
title: Artículos para exponer
linkTitle: Artículos
weight: 4
---

## Cómo funciona

- Cada bloque de dos semanas ofrece **10 artículos** alineados al temario, de clásicos de los 80 a trabajos recientes.
- Cada estudiante elige un artículo del bloque que le toca.
- **Orden de exposición:** por clave única.
- **Exposiciones por laboratorio:** de 3 a 4 alumnos, 10 minutos cada uno, frente a todo el salón.
- Cada expositor entrega su nota del artículo (problema, mecanismo central, 1 limitación) como PR al sitio.

## Bloque 1 · Semanas 2–3 · Estacionariedad, evaluación y competencias

| Año | Artículo | Autores | Revista | Por qué |
|---|---|---|---|---|
| 1982 | [The accuracy of extrapolation (time series) methods: Results of a forecasting competition](https://doi.org/10.1002/for.3980010202) | Makridakis, Andersen, Carbone et al. | Journal of Forecasting | Competencia M1: métodos simples compiten con complejos. |
| 1982 | [Trends and random walks in macroeconomic time series](https://doi.org/10.1016/0304-3932(82)90012-5) | Nelson, Plosser | Journal of Monetary Economics | Muchas series macro son caminatas aleatorias, no tendencias deterministas. |
| 1988 | [Testing for a unit root in time series regression](https://doi.org/10.1093/biomet/75.2.335) | Phillips, Perron | Biometrika | Prueba PP de raíz unitaria, robusta a autocorrelación. |
| 1992 | [Testing the null hypothesis of stationarity against the alternative of a unit root](https://doi.org/10.1016/0304-4076(92)90104-Y) | Kwiatkowski, Phillips, Schmidt, Shin | Journal of Econometrics | KPSS: invierte la hipótesis nula; complementa ADF/PP. |
| 1995 | [Comparing Predictive Accuracy](https://doi.org/10.1080/07350015.1995.10524599) | Diebold, Mariano | Journal of Business & Economic Statistics | Prueba DM: ¿un pronóstico es significativamente mejor que otro? |
| 2000 | [Out-of-sample tests of forecasting accuracy: an analysis and review](https://doi.org/10.1016/S0169-2070(00)00065-0) | Tashman | International Journal of Forecasting | Origen rodante: base de la validación cruzada temporal. |
| 2000 | [The M3-Competition: results, conclusions and implications](https://doi.org/10.1016/S0169-2070(00)00057-1) | Makridakis, Hibon | International Journal of Forecasting | 3003 series; Theta gana; lecciones sobre complejidad. |
| 2006 | [Another look at measures of forecast accuracy](https://doi.org/10.1016/j.ijforecast.2006.03.001) | Hyndman, Koehler | International Journal of Forecasting | Propone MASE y critica MAPE/sMAPE. |
| 2018 | [A note on the validity of cross-validation for evaluating autoregressive time series prediction](https://doi.org/10.1016/j.csda.2017.11.003) | Bergmeir, Hyndman, Koo | Computational Statistics & Data Analysis | Cuándo es válida la validación cruzada K-fold en series. |
| 2023 | [Forecast evaluation for data scientists: common pitfalls and best practices](https://doi.org/10.1007/s10618-022-00894-5) | Hewamalage, Ackermann, Bergmeir | Data Mining and Knowledge Discovery | Errores comunes de evaluación, para perfil de ML. |

## Bloque 2 · Semanas 4–5 · Descomposición y suavizamiento exponencial

| Año | Artículo | Autores | Revista | Por qué |
|---|---|---|---|---|
| 1985 | [Exponential smoothing: The state of the art](https://doi.org/10.1002/for.3980040103) | Gardner | Journal of Forecasting | Revisión clásica de SES, Holt y Holt-Winters. |
| 1985 | [Forecasting Trends in Time Series](https://doi.org/10.1287/mnsc.31.10.1237) | Gardner, McKenzie | Management Science | Introduce la tendencia amortiguada. |
| 1990 | [STL: A Seasonal-Trend Decomposition Procedure Based on Loess](https://www.scb.se/contentassets/ca21efb41fee47d293bbee5bf7be7fb3/stl-a-seasonal-trend-decomposition-procedure-based-on-loess.pdf) | Cleveland, Cleveland, McRae, Terpenning | Journal of Official Statistics | Artículo original de STL. |
| 1993 | [Time-series analysis supported by power transformations](https://doi.org/10.1002/for.3980120104) | Guerrero | Journal of Forecasting | Método de Guerrero para elegir λ de Box-Cox. |
| 1998 | [New Capabilities and Methods of the X-12-ARIMA Seasonal-Adjustment Program](https://doi.org/10.1080/07350015.1998.10524743) | Findley, Monsell, Bell et al. | Journal of Business & Economic Statistics | Ajuste estacional oficial (familia X-11/X-13). |
| 2000 | [The theta model: a decomposition approach to forecasting](https://doi.org/10.1016/S0169-2070(00)00066-2) | Assimakopoulos, Nikolopoulos | International Journal of Forecasting | Método Theta, ganador de la M3. |
| 2002 | [A state space framework for automatic forecasting using exponential smoothing methods](https://doi.org/10.1016/S0169-2070(01)00110-8) | Hyndman, Koehler, Snyder, Grose | International Journal of Forecasting | Marco ETS: verosimilitud, AIC e intervalos. |
| 2006 | [Exponential smoothing: The state of the art—Part II](https://doi.org/10.1016/j.ijforecast.2006.03.005) | Gardner | International Journal of Forecasting | Actualiza la revisión de 1985 con ETS. |
| 2022 | [STR: Seasonal-Trend Decomposition Using Regression](https://doi.org/10.1287/ijds.2021.0004) | Dokumentov, Hyndman | INFORMS Journal on Data Science | Descomposición por regresión con estacionalidad múltiple. |
| 2025 | [MSTL: A Seasonal-Trend Decomposition Algorithm for Time Series with Multiple Seasonal Patterns](https://arxiv.org/abs/2107.13462) | Bandara, Hyndman, Bergmeir | International Journal of Operational Research | STL con estacionalidades múltiples (arXiv 2021). |

## Bloque 3 · Semanas 6–7 · ARIMA, estacionalidad y volatilidad

| Año | Artículo | Autores | Revista | Por qué |
|---|---|---|---|---|
| 1982 | [Recursive estimation of mixed autoregressive-moving average order](https://doi.org/10.1093/biomet/69.1.81) | Hannan, Rissanen | Biometrika | Identificar el orden ARMA con regresiones. |
| 1982 | [Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation](https://doi.org/10.2307/1912773) | Engle | Econometrica | Origen de ARCH: la varianza también se pronostica. |
| 1986 | [Generalized autoregressive conditional heteroskedasticity](https://doi.org/10.1016/0304-4076(86)90063-1) | Bollerslev | Journal of Econometrics | GARCH(1,1), el modelo de volatilidad más usado. |
| 1987 | [Co-Integration and Error Correction: Representation, Estimation, and Testing](https://doi.org/10.2307/1913236) | Engle, Granger | Econometrica | Cointegración y corrección de error. |
| 1988 | [Seasonality and the Order of Integration for Consumption](https://doi.org/10.1111/j.1468-0084.1988.mp50004002.x) | Osborn, Chui, Smith, Birchenhall | Oxford Bulletin of Economics and Statistics | Prueba OCSB: ¿hace falta diferencia estacional? |
| 1989 | [Regression and time series model selection in small samples](https://doi.org/10.1093/biomet/76.2.297) | Hurvich, Tsai | Biometrika | Propone el AICc. |
| 1990 | [Seasonal integration and cointegration](https://doi.org/10.1016/0304-4076(90)90080-D) | Hylleberg, Engle, Granger, Yoo | Journal of Econometrics | Prueba HEGY de raíces unitarias estacionales. |
| 1995 | [Are Seasonal Patterns Constant Over Time? A Test for Seasonal Stability](https://doi.org/10.1080/07350015.1995.10524598) | Canova, Hansen | Journal of Business & Economic Statistics | ¿La estacionalidad es estable o cambia con el tiempo? |
| 2008 | [Automatic Time Series Forecasting: The forecast Package for R](https://doi.org/10.18637/jss.v027.i03) | Hyndman, Khandakar | Journal of Statistical Software | Algoritmo auto.arima paso a paso. |
| 2020 | [State-space ARIMA for supply-chain forecasting](https://doi.org/10.1080/00207543.2019.1600764) | Svetunkov, Boylan | International Journal of Production Research | ARIMA en espacio de estados para cadena de suministro. |

## Bloque 4 · Semanas 8–9 · Pronóstico probabilístico y machine learning

| Año | Artículo | Autores | Revista | Por qué |
|---|---|---|---|---|
| 1998 | [Evaluating Interval Forecasts](https://doi.org/10.2307/2527341) | Christoffersen | International Economic Review | Pruebas de cobertura e independencia de intervalos. |
| 2007 | [Strictly Proper Scoring Rules, Prediction, and Estimation](https://doi.org/10.1198/016214506000001437) | Gneiting, Raftery | Journal of the American Statistical Association | Reglas de puntuación propias, CRPS, pérdida cuantil. |
| 2007 | [Probabilistic Forecasts, Calibration and Sharpness](https://doi.org/10.1111/j.1467-9868.2007.00587.x) | Gneiting, Balabdaoui, Raftery | Journal of the Royal Statistical Society B | Maximizar nitidez sujeto a calibración; PIT. |
| 2012 | [A review and comparison of strategies for multi-step ahead time series forecasting based on the NN5 forecasting competition](https://doi.org/10.1016/j.eswa.2012.01.039) | Ben Taieb, Bontempi, Atiya, Sorjamaa | Expert Systems with Applications | Estrategias multi-paso: recursiva, directa, MIMO. |
| 2018 | [Statistical and Machine Learning forecasting methods: Concerns and ways forward](https://doi.org/10.1371/journal.pone.0194889) | Makridakis, Spiliotis, Assimakopoulos | PLOS ONE | Arranque del debate estadística vs. ML. |
| 2020 | [Criteria for classifying forecasting methods](https://doi.org/10.1016/j.ijforecast.2019.05.008) | Januschowski et al. | International Journal of Forecasting | Global vs. local y otras formas de clasificar métodos. |
| 2021 | [Adaptive Conformal Inference Under Distribution Shift](https://arxiv.org/abs/2106.00170) | Gibbs, Candès | NeurIPS | Conformal adaptativo sin intercambiabilidad. |
| 2021 | [Principles and algorithms for forecasting groups of time series: Locality and globality](https://doi.org/10.1016/j.ijforecast.2021.03.004) | Montero-Manso, Hyndman | International Journal of Forecasting | Por qué funcionan los modelos globales. |
| 2022 | [M5 accuracy competition: Results, findings, and conclusions](https://doi.org/10.1016/j.ijforecast.2021.11.013) | Makridakis, Spiliotis, Assimakopoulos | International Journal of Forecasting | LightGBM global gana el M5. |
| 2022 | [Forecasting with trees](https://doi.org/10.1016/j.ijforecast.2021.10.004) | Januschowski, Wang, Torkkola et al. | International Journal of Forecasting | Por qué el boosting domina las competencias. |

## Bloque 5 · Semanas 10–11 · Del pronóstico a la decisión y deep learning I

| Año | Artículo | Autores | Revista | Por qué |
|---|---|---|---|---|
| 1998 | [Forecasting with artificial neural networks: The state of the art](https://doi.org/10.1016/S0169-2070(97)00044-7) | Zhang, Patuwo, Hu | International Journal of Forecasting | Panorama de las primeras redes neuronales para pronóstico. |
| 2000 | [Economic and statistical measures of forecast accuracy](https://doi.org/10.1002/1099-131X(200012)19:7<537::AID-FOR769>3.0.CO;2-G) | Granger, Pesaran | Journal of Forecasting | Evaluar pronósticos según la decisión que apoyan. |
| 2011 | [Quantiles as optimal point forecasts](https://doi.org/10.1016/j.ijforecast.2009.12.015) | Gneiting | International Journal of Forecasting | Con pérdida asimétrica, el óptimo es un cuantil. |
| 2019 | [The big data newsvendor: Practical insights from machine learning](https://doi.org/10.1287/opre.2018.1757) | Ban, Rudin | Operations Research | Newsvendor en un paso con regresión cuantílica. |
| 2020 | [From predictive to prescriptive analytics](https://doi.org/10.1287/mnsc.2018.3253) | Bertsimas, Kallus | Management Science | De modelos de ML a decisiones de inventario. |
| 2020 | [DeepAR: Probabilistic forecasting with autoregressive recurrent networks](https://doi.org/10.1016/j.ijforecast.2019.07.001) | Salinas et al. | International Journal of Forecasting | RNN global y probabilística (Amazon). |
| 2020 | [A hybrid method of exponential smoothing and recurrent neural networks for time series forecasting](https://doi.org/10.1016/j.ijforecast.2019.03.017) | Smyl | International Journal of Forecasting | ES-RNN, ganador del M4. |
| 2020 | [N-BEATS: Neural basis expansion analysis for interpretable time series forecasting](https://arxiv.org/abs/1905.10437) | Oreshkin, Carpov, Chapados et al. | ICLR | MLP puro que supera al ganador del M4. |
| 2022 | [Smart "Predict, then Optimize"](https://doi.org/10.1287/mnsc.2020.3922) | Elmachtoub, Grigas | Management Science | Entrenar con la pérdida de la decisión (SPO+). |
| 2023 | [NHITS: Neural Hierarchical Interpolation for Time Series Forecasting](https://doi.org/10.1609/aaai.v37i6.25854) | Challu, Olivares, Oreshkin et al. | AAAI | MLP jerárquico para horizontes largos. |

## Bloque 6 · Semanas 12–13 · Transformers y modelos fundacionales

| Año | Artículo | Autores | Revista | Por qué |
|---|---|---|---|---|
| 2021 | [Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting](https://doi.org/10.1609/aaai.v35i12.17325) | Zhou, Zhang, Peng et al. | AAAI | Inició la ola de Transformers para horizontes largos. |
| 2021 | [Temporal Fusion Transformers for interpretable multi-horizon time series forecasting](https://doi.org/10.1016/j.ijforecast.2021.03.012) | Lim, Arık, Loeff et al. | International Journal of Forecasting | Transformer interpretable con covariables y cuantiles. |
| 2023 | [Are Transformers Effective for Time Series Forecasting?](https://doi.org/10.1609/aaai.v37i9.26317) | Zeng, Chen, Zhang et al. | AAAI | Crítica: un modelo lineal supera a los Transformers. |
| 2023 | [A Time Series is Worth 64 Words: Long-term Forecasting with Transformers](https://arxiv.org/abs/2211.14730) | Nie, Nguyen, Sinthong et al. | ICLR | PatchTST responde a la crítica con parches. |
| 2023 | [TimeGPT-1](https://arxiv.org/abs/2310.03589) | Garza, Challu, Mergenthaler-Canseco | arXiv | Primer modelo fundacional comercial; zero-shot. |
| 2024 | [A decoder-only foundation model for time-series forecasting](https://proceedings.mlr.press/v235/das24c.html) | Das, Kong, Sen et al. | ICML | TimesFM: decoder con parches preentrenado. |
| 2024 | [Unified Training of Universal Time Series Forecasting Transformers](https://proceedings.mlr.press/v235/woo24a.html) | Woo, Liu, Kumar et al. | ICML | Moirai: modelo universal y probabilístico. |
| 2024 | [Chronos: Learning the Language of Time Series](https://arxiv.org/abs/2403.07815) | Ansari et al. | TMLR | Series como tokens en un LLM (T5). |
| 2024 | [Are Language Models Actually Useful for Time Series Forecasting?](https://arxiv.org/abs/2406.16964) | Tan, Merrill, Gupta et al. | NeurIPS | Crítica: quitar el LLM casi nunca empeora. |
| 2024 | [GIFT-Eval: A Benchmark for General Time Series Forecasting Model Evaluation](https://arxiv.org/abs/2410.10393) | Aksu, Woo, Liu et al. | arXiv | Benchmark para modelos fundacionales en zero-shot. |

## Bloque 7 · Semanas 14–15 · Jerárquicos y demanda intermitente

| Año | Artículo | Autores | Revista | Por qué |
|---|---|---|---|---|
| 1990 | [Disaggregation methods to expedite product line forecasting](https://doi.org/10.1002/for.3980090304) | Gross, Sohl | Journal of Forecasting | Origen del top-down con proporciones históricas. |
| 1996 | [Forecasting for items with intermittent demand](https://doi.org/10.1057/jors.1996.10) | Johnston, Boylan | Journal of the Operational Research Society | Cuándo tratar un artículo como intermitente. |
| 2005 | [The accuracy of intermittent demand estimates](https://doi.org/10.1016/j.ijforecast.2004.10.001) | Syntetos, Boylan | International Journal of Forecasting | Sesgo de Croston y corrección SBA. |
| 2005 | [On the categorization of demand patterns](https://doi.org/10.1057/palgrave.jors.2601841) | Syntetos, Boylan, Croston | Journal of the Operational Research Society | Clasificación ADI/CV² para elegir método. |
| 2011 | [Optimal combination forecasts for hierarchical time series](https://doi.org/10.1016/j.csda.2011.03.006) | Hyndman, Ahmed, Athanasopoulos, Shang | Computational Statistics & Data Analysis | Reconciliación óptima por regresión. |
| 2011 | [Intermittent demand: Linking forecasting to inventory obsolescence](https://doi.org/10.1016/j.ejor.2011.05.018) | Teunter, Syntetos, Babai | European Journal of Operational Research | Método TSB; liga pronóstico y obsolescencia. |
| 2011 | [An aggregate–disaggregate intermittent demand approach (ADIDA) to forecasting](https://doi.org/10.1057/jors.2010.32) | Nikolopoulos, Syntetos, Boylan et al. | Journal of the Operational Research Society | Agregación temporal para demanda intermitente. |
| 2017 | [Forecasting with temporal hierarchies](https://doi.org/10.1016/j.ejor.2017.02.046) | Athanasopoulos, Hyndman, Kourentzes, Petropoulos | European Journal of Operational Research | Reconciliar entre frecuencias temporales. |
| 2019 | [Optimal forecast reconciliation for hierarchical and grouped time series through trace minimization](https://doi.org/10.1080/01621459.2018.1448825) | Wickramasuriya, Athanasopoulos, Hyndman | Journal of the American Statistical Association | MinT: el estándar actual de reconciliación. |
| 2024 | [Probabilistic hierarchical forecasting with deep Poisson mixtures](https://doi.org/10.1016/j.ijforecast.2023.04.007) | Olivares, Meetei, Ma et al. | International Journal of Forecasting | Red neuronal con pronósticos probabilísticos coherentes. |
