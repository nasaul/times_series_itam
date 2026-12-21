---
title: Course Outline Spring 2027
linkTitle: Course outline
weight: 1
---

## General objective

Students will build, evaluate and use time series forecasts to make decisions under uncertainty, choosing judiciously among classical, machine learning, deep learning and foundation models.

## Specific objectives

By the end of the course, students will be able to:

1. **Distinguish time series from traditional ML:** temporal dependence, non-stationarity, and why a random split does not work. *(Weeks 1–2)*
2. **Evaluate forecasts correctly:** baselines, metrics and time series cross-validation. *(Week 3 and throughout the course)*
3. **Fit and compare model families** (classical, ML, deep learning, foundation) and produce coherent hierarchical forecasts. *(Weeks 4–7, 9, 11–14)*
4. **Generate and evaluate probabilistic forecasts:** quantiles, intervals and conformal prediction. *(Week 8)*
5. **Make decisions with forecasts:** asymmetric costs, and why the best forecast is not always the best decision. *(Weeks 10 and 15)*
6. **Read and critique recent literature** on time series and present it to the class. *(Paper presentations, weeks 2–15)*

## Weeks

Class 1 (Mon), Class 2 (Wed) and Lab (Thu), 19:00–20:30. Dates in the [calendar](calendario.md).

| Wk | Dates | Topic | Block |
|---|---|---|---|
| 1 | Jan 11–14 | What a time series is; panel format (`unique_id`, `ds`, `y`); probability review; stationarity, ergodicity, white noise and martingale differences | Foundations |
| 2 | Jan 18–21 | Autocorrelation, random walk; ACF/PACF | Foundations |
| 3 | Jan 25–28 | Baselines (naive, seasonal naive, drift); metrics; time series cross-validation | Foundations |
| 4 | Feb 3–4 | *(1 class: Mon 1 holiday)* STL/MSTL decomposition; Box-Cox transformations | Foundations |
| 5 | Feb 8–11 | Exponential smoothing: SES, Holt, Holt-Winters, ETS | Classical |
| 6 | Feb 15–18 | ARIMA I: AR, MA, differencing, identification | Classical |
| 7 | Feb 22–25 | ARIMA II: SARIMA, AutoARIMA, exogenous variables | Classical |
| 8 | Mar 1–4 | Probabilistic forecasting: quantiles, pinball, CRPS, coverage, conformal | Probabilistic |
| 9 | Mar 8–11 | ML: lags, windows, calendar features; global models; `mlforecast` + LightGBM | ML |
| 10 | Mar 17–18 | *(1 class: Mon 15 holiday)* From forecast to decision I: newsvendor and optimal quantile | Business |
| — | Mar 22–27 | Holy Week | — |
| 11 | Mar 29–Apr 1 | Deep learning I: MLP, RNN, N-BEATS, NHITS | Deep learning |
| 12 | Apr 5–8 | Deep learning II: Transformers (TFT, PatchTST) | Deep learning |
| 13 | Apr 12–15 | Foundation models: TimesFM, Chronos; zero-shot vs. fine-tuning | Foundation |
| 14 | Apr 19–22 | Hierarchical: coherence, BU/TD/MinT reconciliation | Hierarchical |
| 15 | Apr 26–29 | Decisions II: intermittent demand, inventory policy; the best forecast ≠ the best decision | Business |
| 16 | May 3–6 | *TBD* (candidate: causal inference) | TBD |
| 17 | May 10–12 | Final presentations (Mon 10 and Wed 12) | Project |

Topics outside the syllabus that may come in as presentation papers: anomalies, VAR (and causality if it does not take week 16).

## Tech stack

- **Python:** 3.13 (managed with `uv`).
- **Data handling:** `polars`.
- **Nixtla ecosystem:** `utilsforecast`, `statsforecast`, `mlforecast`, `neuralforecast`, `hierarchicalforecast`.
- **Foundation models:** `timesfm`, `chronos-forecasting`.
