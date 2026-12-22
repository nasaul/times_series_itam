# /// script
# requires-python = ">=3.13"
# dependencies = ["polars", "matplotlib"]
# ///
"""Figuras de la semana 2. Desde la raíz del repo:

    uv run --with polars --with matplotlib site/content/semanas/02-autocorrelacion/figuras.py

Los datos reales se descargan de commits fijos y las simulaciones usan semilla fija,
así que las figuras son reproducibles. La ACF y la PACF muestrales se calculan aquí mismo
(funciones `acf` y `pacf`), con las fórmulas de las notas.
"""

from math import exp, factorial, gamma
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import polars as pl

AQUI = Path(__file__).parent
BROWNLEE = "https://raw.githubusercontent.com/jbrownlee/Datasets/d20fcb6402ae34e653d4513b00f39257bb37ed7f"
CAMBIO = "https://raw.githubusercontent.com/datasets/exchange-rates/62f45786d32df405381c68cd7f317269bad4d6ac/data/daily.csv"
GRIS = "0.55"

plt.rcParams.update({"figure.dpi": 150, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
rng = np.random.default_rng(2027)


def guarda(fig, nombre):
    fig.tight_layout()
    fig.savefig(AQUI / nombre, facecolor="white")
    plt.close(fig)


# ACF y PACF muestrales ---------------------------------------------------------------------
def acf(y, H):
    """rho_hat(0..H): autocovarianza muestral con divisor T, dividida entre la de rezago 0."""
    y = np.asarray(y, float) - np.mean(y)
    T = len(y)
    g = np.array([y[: T - h] @ y[h:] for h in range(H + 1)]) / T
    return g / g[0]


def acf_muchas(Y, H):
    """acf de cada fila de Y (simulaciones), vectorizada."""
    Y = Y - Y.mean(axis=1, keepdims=True)
    T = Y.shape[1]
    g = np.stack([(Y[:, : T - h] * Y[:, h:]).sum(axis=1) for h in range(H + 1)], axis=1) / T
    return g / g[:, :1]


def pacf_desde_acf(r, H):
    """alpha(k) = último coeficiente de Gamma_k^{-1} gamma_k (proyección de Y_t sobre k rezagos)."""
    sal = []
    for k in range(1, H + 1):
        G = r[np.abs(np.subtract.outer(np.arange(k), np.arange(k)))]
        sal.append(np.linalg.solve(G, r[1 : k + 1])[-1])
    return np.array(sal)


def pacf(y, H):
    return pacf_desde_acf(acf(y, H), H)


def pacf_residuos(y, H):
    """Definición directa: correlación de los residuos de Y_t y Y_{t-k} tras proyectar sobre los rezagos intermedios."""
    y = np.asarray(y, float)
    T, sal = len(y), []
    for k in range(1, H + 1):
        hoy, atras = y[k:], y[: T - k]
        Z = np.column_stack([np.ones(T - k)] + [y[k - j : T - j] for j in range(1, k)])
        u = hoy - Z @ np.linalg.lstsq(Z, hoy, rcond=None)[0]
        v = atras - Z @ np.linalg.lstsq(Z, atras, rcond=None)[0]
        sal.append(np.corrcoef(u, v)[0, 1])
    return np.array(sal)


def correlograma(ax, valores, T, titulo, color="C0", desde=1, teorica=None):
    """Barras de rho_hat(h) (o alpha_hat(k)) para h >= desde, con bandas ±1.96/√T."""
    h = np.arange(desde, desde + len(valores))
    ax.axhspan(-1.96 / np.sqrt(T), 1.96 / np.sqrt(T), color="C0", alpha=0.12, lw=0)
    ax.axhline(0, color="k", lw=0.6)
    ax.vlines(h, 0, valores, color=color, lw=1.4)
    ax.plot(h, valores, "o", color=color, ms=2.8)
    if teorica is not None:
        ax.plot(h, teorica, "_", color="k", ms=9, mew=1.8, label="teórica")
    ax.set_title(titulo, fontsize=9.5)
    ax.set_ylim(min(-0.35, np.min(valores) - 0.08), 1.05)


def simula_dependiente(phi, T, M=1, quema=200, sigma=1.0, g=rng):
    """Cada valor es phi veces el anterior más un choque nuevo."""
    e = g.normal(scale=sigma, size=(M, T + quema))
    y = np.zeros_like(e)
    for t in range(1, T + quema):
        y[:, t] = phi * y[:, t - 1] + e[:, t]
    return y[:, quema:]


def ljung_box(r, T, H):
    """Q de Ljung-Box con los rezagos 1..H (H par) y su valor p: cola de una ji-cuadrada con H grados de libertad."""
    assert H % 2 == 0, "la fórmula cerrada de la cola solo vale con H par"
    Q = T * (T + 2) * sum(r[h] ** 2 / (T - h) for h in range(1, H + 1))
    return Q, exp(-Q / 2) * sum((Q / 2) ** j / factorial(j) for j in range(H // 2))


# Autocomprobación: la PACF por el sistema de ecuaciones coincide con la definición por residuos.
_y = simula_dependiente(0.6, 3000)[0]
assert np.allclose(pacf(_y, 5), pacf_residuos(_y, 5), atol=0.01), "pacf: las dos formas de cálculo no coinciden"
assert np.isclose(acf(_y, 3)[0], 1.0)
CHI2_20 = 31.41  # cuantil 95 % de la ji-cuadrada con 20 grados de libertad
assert np.isclose(ljung_box(np.r_[1, np.sqrt(CHI2_20 * 99 / (100 * 102)), np.zeros(19)], 100, 20)[1], 0.05, atol=1e-3)

# Datos reales ------------------------------------------------------------------------------
pasajeros = pl.read_csv(f"{BROWNLEE}/airline-passengers.csv").with_columns(pl.col("Month").str.to_date("%Y-%m"))
temperatura = pl.read_csv(f"{BROWNLEE}/daily-min-temperatures.csv").with_columns(pl.col("Date").str.to_date())
manchas = pl.read_csv(f"{BROWNLEE}/monthly-sunspots.csv").with_columns(pl.col("Month").str.to_date("%Y-%m"))
nacimientos = pl.read_csv(f"{BROWNLEE}/daily-total-female-births.csv").with_columns(pl.col("Date").str.to_date())
cambio = (
    pl.read_csv(CAMBIO, schema_overrides={"Exchange rate": pl.Float64})
    .filter(pl.col("Country") == "Mexico")
    .with_columns(pl.col("Date").str.to_date())
    .filter(pl.col("Date").dt.year().is_between(2015, 2019))
    .drop_nulls("Exchange rate")
    .sort("Date")
    .with_columns(pl.col("Exchange rate").log().alias("log_tc"))
    .with_columns((100 * pl.col("log_tc").diff()).alias("rend"))
)

# =========================================================================================
# Tema 2.1 Autocorrelación
# =========================================================================================

# Pares (y_{t-h}, y_t) a varios rezagos en Melbourne.
temp = temperatura["Temp"].to_numpy()
REZ = [1, 7, 91, 182, 365]
fig, ax = plt.subplots(1, len(REZ), figsize=(12, 2.9), sharex=True, sharey=True)
for a, h in zip(ax, REZ):
    a.scatter(temp[:-h], temp[h:], s=1.5, alpha=0.2, color=GRIS)
    a.set_title(f"h = {h}: corr = {np.corrcoef(temp[:-h], temp[h:])[0, 1]:+.2f}", fontsize=9.5)
    a.set_xlabel("$y_{t-h}$")
ax[0].set_ylabel("$y_t$")
guarda(fig, "rezagos.png")

# El correlograma junta todas las nubes: una barra por rezago.
r_temp = acf(temp, 400)
fig, ax = plt.subplots(figsize=(10, 3.4))
correlograma(ax, r_temp[1:], len(temp), "ACF muestral de la temperatura mínima en Melbourne (cada barra es una nube de arriba)")
for h in REZ:
    ax.plot(h, r_temp[h], "o", color="C3", ms=6)
ax.set_xlabel("rezago h (días)")
guarda(fig, "correlograma.png")

# ACF teórica de dos procesos donde cada valor depende del anterior: simétrica en h.
fig, ax = plt.subplots(2, 2, figsize=(10.5, 4.6), gridspec_kw={"width_ratios": [1.6, 1]})
hh = np.arange(-15, 16)
for j, phi in enumerate([0.8, -0.8]):
    y = simula_dependiente(phi, 120)[0]
    ax[j, 0].plot(y, color=f"C{j}", lw=1)
    ax[j, 0].set_title(f"$Y_t = {phi:+.1f}\\,Y_{{t-1}} + \\varepsilon_t$: una realización", fontsize=9.5)
    ax[j, 1].axhline(0, color="k", lw=0.6)
    ax[j, 1].vlines(hh, 0, phi ** np.abs(hh), color=f"C{j}")
    ax[j, 1].plot(hh, phi ** np.abs(hh), "o", color=f"C{j}", ms=3)
    ax[j, 1].set_title(f"$\\rho(h) = ({phi:+.1f})^{{|h|}}$: simétrica, $|\\rho| \\leq 1$", fontsize=9.5)
ax[1, 0].set_xlabel("t")
ax[1, 1].set_xlabel("h")
guarda(fig, "acf_teorica.png")

# Semidefinida positiva: no toda sucesión con rho(0) = 1 y |rho| <= 1 es una ACF.
n = np.arange(2, 31)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.5))
for r1, c in [(0.4, "C0"), (0.5, "C2"), (0.8, "C3")]:
    ax[0].plot(n, 1 - 2 * (n - 1) / n * r1, "o-", ms=3, color=c, label=f"$\\rho(1) = {r1}$")
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlabel("n")
ax[0].set_title(r"$\frac{1}{n}\mathrm{Var}(\sum_{t=1}^n (-1)^t Y_t) = 1 - 2\frac{n-1}{n}\rho(1)$", fontsize=10)
ax[0].legend(frameon=False, fontsize=8.5)
for r1, c in [(0.4, "C0"), (0.8, "C3")]:
    G = np.eye(12) + r1 * (np.eye(12, k=1) + np.eye(12, k=-1))
    ax[1].plot(np.arange(1, 13), np.sort(np.linalg.eigvalsh(G)), "o-", ms=3, color=c, label=f"$\\rho(1) = {r1}$")
ax[1].axhline(0, color="k", lw=0.8)
ax[1].set_xlabel("índice")
ax[1].set_title("Eigenvalores de la matriz $[\\rho(i-j)]$, 12×12", fontsize=10)
ax[1].legend(frameon=False, fontsize=8.5)
guarda(fig, "semidefinida.png")

# Sesgo de la ACF muestral: ruido blanco (≈ -1/T) y un proceso con dependencia (hacia abajo).
M, Tc, H = 5000, 50, 15
blanco = rng.normal(size=(M, Tc))
dep = simula_dependiente(0.8, Tc, M)
rb, rd = acf_muchas(blanco, H), acf_muchas(dep, H)
h = np.arange(1, H + 1)
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.6))
ax[0].axhline(0, color="k", lw=0.6)
ax[0].plot(h, rb[:, 1:].mean(0), "o-", color="C0", ms=4, label="promedio de $\\hat\\rho(h)$ en 5000 series")
ax[0].plot(h, -(Tc - h) / (Tc * (Tc - 1)), "--", color="C3", label="$-(T-h)/(T(T-1))$")
ax[0].set_ylim(-0.06, 0.03)
ax[0].set_title(f"Ruido blanco, T = {Tc}: verdadera $\\rho(h) = 0$", fontsize=10)
ax[0].legend(frameon=False, fontsize=8.5)
ax[1].plot(h, 0.8**h, "o-", color="k", ms=4, label="verdadera $0.8^h$")
ax[1].plot(h, rd[:, 1:].mean(0), "o-", color="C0", ms=4, label="promedio de $\\hat\\rho(h)$")
ax[1].fill_between(h, *np.quantile(rd[:, 1:], [0.1, 0.9], axis=0), color="C0", alpha=0.15, label="10 %–90 % de $\\hat\\rho(h)$")
ax[1].set_title(f"Cada valor depende del anterior, T = {Tc}", fontsize=10)
ax[1].legend(frameon=False, fontsize=8.5)
for a in ax:
    a.set_xlabel("h")
guarda(fig, "sesgo_acf.png")
print("sesgo ruido blanco h=1:", rb[:, 1].mean(), "teórico", -(Tc - 1) / (Tc * (Tc - 1)))

# Bandas ±1.96/√T bajo ruido blanco.
M, Tb, H = 2000, 200, 20
rb = acf_muchas(rng.normal(size=(M, Tb)), H)
fuera = (np.abs(rb[:, 1:]) > 1.96 / np.sqrt(Tb)).mean(0)
fig, ax = plt.subplots(1, 3, figsize=(12, 3.4))
correlograma(ax[0], rb[0, 1:], Tb, f"Una serie de ruido blanco i.i.d., T = {Tb}")
ax[0].set_xlabel("h")
malla = np.linspace(-0.3, 0.3, 200)
ax[1].hist(rb[:, 1], bins=40, density=True, color="C0", alpha=0.6, label="$\\hat\\rho(1)$ en 2000 series")
ax[1].plot(malla, np.exp(-0.5 * malla**2 * Tb) * np.sqrt(Tb / (2 * np.pi)), color="C3", label="$\\mathcal{N}(0, 1/T)$")
for s in (-1, 1):
    ax[1].axvline(s * 1.96 / np.sqrt(Tb), color="k", ls="--", lw=1)
ax[1].legend(frameon=False, fontsize=8)
ax[1].set_title("Distribución de $\\hat\\rho(1)$", fontsize=9.5)
ax[2].bar(np.arange(1, H + 1), 100 * fuera, color="C0")
ax[2].axhline(5, color="C3", ls="--")
ax[2].set_ylim(0, 10)
ax[2].set_xlabel("h")
ax[2].set_title("% de series con $\\hat\\rho(h)$ fuera de la banda", fontsize=9.5)
guarda(fig, "bandas.png")
print("fuera de banda por rezago (%):", np.round(100 * fuera, 1))
print("alguno de 20 fuera (%):", 100 * (np.abs(rb[:, 1:]) > 1.96 / np.sqrt(Tb)).any(1).mean())

# ACF a mano con seis datos.
mano = np.array([3, 4, 5, 6, 7, 5.0])
d, r_mano = mano - mano.mean(), acf(mano, 5)
assert np.allclose(r_mano, [1, 0.4, -0.1, -0.4, -0.4, 0])
fig, ax = plt.subplots(1, 3, figsize=(12, 3))
ti = np.arange(1, 7)
ax[0].plot(ti, mano, "o-", color="C0")
ax[0].axhline(5, color="k", ls="--", lw=1)
ax[0].vlines(ti, 5, mano, color="C3", lw=2)
ax[0].set_title("La serie, su media y sus desviaciones $d_t$", fontsize=10)
ax[0].set_xlabel("t")
prod = d[1:] * d[:-1]
ax[1].bar(ti[:-1], prod, color=["C0" if p >= 0 else "C3" for p in prod])
ax[1].axhline(0, color="k", lw=0.6)
ax[1].set_xticks(ti[:-1], [f"$d_{k + 1}d_{k}$" for k in ti[:-1]])
ax[1].set_title("Productos a un rezago: suman 4", fontsize=10)
correlograma(ax[2], r_mano[1:], 6, "El correlograma y su banda, ±0.80")
ax[2].set_ylim(-1, 1.05)
ax[2].set_xlabel("h")
guarda(fig, "acf_mano.png")

# Veinte barras: cuántas se salen en cada una de las 2000 series de ruido blanco de arriba.
cuantas = (np.abs(rb[:, 1:]) > 1.96 / np.sqrt(Tb)).sum(1)
ej = int(np.argmax(cuantas == 2))
fig, ax = plt.subplots(1, 2, figsize=(11, 3.4))
correlograma(ax[0], rb[ej, 1:], Tb, "Ruido blanco i.i.d., y dos barras se salen")
fuera_ej = np.flatnonzero(np.abs(rb[ej, 1:]) > 1.96 / np.sqrt(Tb)) + 1
ax[0].plot(fuera_ej, rb[ej, fuera_ej], "o", color="C3", ms=6)
ax[0].set_ylim(-0.35, 0.35)
ax[0].set_xticks([1, 5, 10, 15, 20])
ax[0].set_xlabel("h")
ax[1].bar(range(6), [100 * (cuantas == k).mean() for k in range(6)], color=["C0"] + ["C3"] * 5)
ax[1].set_xlabel("barras fuera de la banda, de 20")
ax[1].set_title("% de las 2000 series de ruido blanco i.i.d.", fontsize=10)
guarda(fig, "veinte_barras.png")

# Ljung-Box: una sola prueba para las 20 barras.
debil = acf_muchas(simula_dependiente(0.25, Tb, 2000, g=np.random.default_rng(21)), 20)
pesos = Tb * (Tb + 2) / (Tb - np.arange(1, 21))
Q0, Q1 = (rb[:, 1:21] ** 2) @ pesos, (debil[:, 1:] ** 2) @ pesos
x = np.linspace(0.1, 70, 300)
fig, ax = plt.subplots(1, 2, figsize=(11, 3.4))
ax[0].hist(Q0, bins=40, density=True, color="C0", alpha=0.6, label="$Q$ en 2000 series i.i.d.")
ax[0].plot(x, x**9 * np.exp(-x / 2) / (2**10 * gamma(10)), color="C3", label="ji-cuadrada, 20 grados de libertad")
ax[0].axvline(CHI2_20, color="k", ls="--", lw=1, label=f"valor crítico = {CHI2_20}")
ax[0].legend(frameon=False, fontsize=8.5)
ax[0].set_xlabel("Q")
alarmas = [100 * (cuantas > 0).mean(), 100 * (Q0 > CHI2_20).mean(), 100 * (Q1 > CHI2_20).mean()]
ax[1].barh(["i.i.d.:\nalguna barra fuera", "i.i.d.:\n$Q$ rechaza", "$Y_t = 0.25\\,Y_{t-1} + \\varepsilon_t$:\n$Q$ rechaza"], alarmas, color=["C3", "C0", "C2"])
for k, v in enumerate(alarmas):
    ax[1].text(v + 1, k, f"{v:.0f} %", va="center")
ax[1].invert_yaxis()
ax[1].set_xlim(0, 100)
ax[1].set_title("% de series con alarma, T = 200", fontsize=10)
guarda(fig, "ljung_box.png")
print("Ljung-Box, alarmas (%):", np.round(alarmas, 1), "barras fuera 0..5 (%):", [round(100 * (cuantas == k).mean(), 1) for k in range(6)])

# =========================================================================================
# Tema 2.2 Caminata aleatoria
# =========================================================================================
M, Tw = 300, 200
choques = rng.normal(size=(M, Tw))
sin_drift = np.cumsum(choques, axis=1)
DELTA = 0.2
con_drift = np.cumsum(DELTA + choques, axis=1)
t = np.arange(1, Tw + 1)

fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for a, Y, d, tit in [(ax[0], sin_drift, 0, "Sin drift: $Y_t = Y_{t-1} + \\varepsilon_t$"),
                     (ax[1], con_drift, DELTA, f"Con drift: $Y_t = {DELTA} + Y_{{t-1}} + \\varepsilon_t$")]:
    a.plot(t, Y[:100].T, color=GRIS, lw=0.5, alpha=0.35)
    a.plot(t, Y[0], color="C3", lw=1.8, label="una realización")
    a.plot(t, d * t, color="C0", lw=2, label="media $\\delta t$")
    a.fill_between(t, d * t - 1.96 * np.sqrt(t), d * t + 1.96 * np.sqrt(t), color="C0", alpha=0.15, label="$\\delta t \\pm 1.96\\,\\sigma\\sqrt{t}$")
    a.set_title(tit, fontsize=10)
    a.set_xlabel("t")
    a.legend(frameon=False, fontsize=8.5, loc="upper left")
guarda(fig, "caminatas.png")

# Momentos estimados con muchas realizaciones contra las fórmulas.
M2 = 4000
W = np.cumsum(rng.normal(size=(M2, Tw)), axis=1)
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.6))
ax[0].plot(t, W.var(0), color="C0", label="varianza entre 4000 realizaciones")
ax[0].plot(t, t, "--", color="C3", label="$t\\sigma^2$")
ax[0].set_xlabel("t")
ax[0].set_title("La varianza crece con t", fontsize=10)
ax[0].legend(frameon=False, fontsize=8.5)
for hc, c in [(1, "C0"), (10, "C1"), (50, "C2")]:
    tt = np.arange(1, Tw - hc + 1)
    emp = [np.corrcoef(W[:, k - 1], W[:, k - 1 + hc])[0, 1] for k in tt[::5]]
    ax[1].plot(tt[::5], emp, "o", ms=2.5, color=c)
    ax[1].plot(tt, np.sqrt(tt / (tt + hc)), color=c, label=f"h = {hc}: $\\sqrt{{t/(t+h)}}$")
ax[1].set_xlabel("t")
ax[1].set_ylim(0, 1.02)
ax[1].set_title("Corr$(Y_t, Y_{t+h})$ depende de t, no solo de h", fontsize=10)
ax[1].legend(frameon=False, fontsize=8.5, loc="lower right")
guarda(fig, "caminata_momentos.png")

# ACF muestral de caminatas: decae lento, casi en línea recta.
H = 60
rw = acf_muchas(sin_drift, H)
rs = acf_muchas(simula_dependiente(0.8, Tw, M), H)
h = np.arange(1, H + 1)
fig, ax = plt.subplots(1, 2, figsize=(11, 3.6))
for k in range(30):
    ax[0].plot(h, rw[k, 1:], color=GRIS, lw=0.5, alpha=0.6)
ax[0].plot(h, rw[:, 1:].mean(0), color="C3", lw=2.2, label="caminata: promedio de 300")
ax[0].plot(h, rs[:, 1:].mean(0), color="C0", lw=2.2, label="estacionario $0.8^h$: promedio de 300")
ax[0].axhspan(-1.96 / np.sqrt(Tw), 1.96 / np.sqrt(Tw), color="C0", alpha=0.12, lw=0)
ax[0].axhline(0, color="k", lw=0.6)
ax[0].set_xlabel("h")
ax[0].set_title(f"ACF muestral de caminatas (gris), T = {Tw}", fontsize=10)
ax[0].legend(frameon=False, fontsize=8.5)
for Tn, c in [(100, "C1"), (400, "C2"), (1600, "C4")]:
    r = acf_muchas(np.cumsum(rng.normal(size=(300, Tn)), axis=1), H)[:, 1:].mean(0)
    ax[1].plot(h, r, color=c, lw=2, label=f"T = {Tn}")
ax[1].set_xlabel("h")
ax[1].set_ylim(0, 1)
ax[1].set_title("Promedio de $\\hat\\rho(h)$: más datos, decaimiento más lento", fontsize=10)
ax[1].legend(frameon=False, fontsize=8.5)
guarda(fig, "caminata_acf.png")

# Diferenciar la caminata recupera los choques.
y = con_drift[0]
dy = np.diff(y)
fig, ax = plt.subplots(2, 2, figsize=(11, 5))
ax[0, 0].plot(t, y, color="C3")
ax[0, 0].set_title(f"Caminata con drift $\\delta = {DELTA}$", fontsize=10)
correlograma(ax[0, 1], acf(y, 30)[1:], Tw, "ACF muestral: decae lento")
ax[1, 0].plot(t[1:], dy, color="C0", lw=0.8)
ax[1, 0].axhline(dy.mean(), color="k", ls="--", lw=1, label=f"media de las diferencias = {dy.mean():.2f}")
ax[1, 0].legend(frameon=False, fontsize=8.5)
ax[1, 0].set_title("$\\Delta Y_t = Y_t - Y_{t-1} = \\delta + \\varepsilon_t$", fontsize=10)
correlograma(ax[1, 1], acf(dy, 30)[1:], Tw - 1, "ACF muestral de las diferencias: ruido blanco")
ax[1, 0].set_xlabel("t")
ax[1, 1].set_xlabel("h")
guarda(fig, "diferencias.png")

# Tipo de cambio peso-dólar: nivel y diferencias.
lt, rend = cambio["log_tc"].to_numpy(), cambio["rend"].drop_nulls().to_numpy()
fechas = cambio["Date"].to_numpy()
fig, ax = plt.subplots(2, 2, figsize=(11, 5))
ax[0, 0].plot(fechas, np.exp(lt), color="C3", lw=0.8)
ax[0, 0].set_title("Pesos por dólar, diario 2015–2019", fontsize=10)
correlograma(ax[0, 1], acf(lt, 40)[1:], len(lt), "ACF del logaritmo: decae lento, como una caminata")
ax[1, 0].plot(fechas[1:], rend, color="C0", lw=0.5)
ax[1, 0].set_title("Diferencias del logaritmo (×100 ≈ cambio % diario)", fontsize=10)
correlograma(ax[1, 1], acf(rend, 40)[1:], len(rend), "ACF de las diferencias: casi todo dentro de la banda")
ax[1, 1].set_ylim(-0.15, 0.25)
ax[1, 1].set_xlabel("h (días hábiles)")
guarda(fig, "tipo_cambio.png")
print("tipo de cambio: T =", len(lt), "fuera de banda:", int((np.abs(acf(rend, 40)[1:]) > 1.96 / np.sqrt(len(rend))).sum()))

# Sin correlación no es "nada que predecir": los cuadrados sí están correlacionados.
fig, ax = plt.subplots(1, 2, figsize=(11, 3.3))
correlograma(ax[0], acf(rend, 40)[1:], len(rend), "ACF de las diferencias $r_t$")
ax[0].set_ylim(-0.15, 0.3)
correlograma(ax[1], acf(rend**2, 40)[1:], len(rend), "ACF de los cuadrados $r_t^2$", color="C3")
ax[1].set_ylim(-0.15, 0.3)
for a in ax:
    a.set_xlabel("h (días hábiles)")
guarda(fig, "tipo_cambio_cuadrados.png")

# Series no estacionarias: la ACF muestral se calcula, pero no describe la dependencia.
g = np.random.default_rng(22)
Tn = 400
ruido_n = g.normal(size=Tn)
con_tend = 0.01 * np.arange(1, Tn + 1) + ruido_n
e = g.normal(size=Tn)
cambia = np.zeros(Tn)
for k in range(1, Tn):
    cambia[k] = (0.8 if k < Tn // 2 else -0.8) * cambia[k - 1] + e[k]
fig, ax = plt.subplots(2, 3, figsize=(12, 5), gridspec_kw={"width_ratios": [1.5, 1, 1]})
ax[0, 0].plot(con_tend, color="C3", lw=0.8)
ax[0, 0].set_title("Cambia la media: tendencia + ruido independiente", fontsize=10)
correlograma(ax[0, 1], acf(con_tend, 20)[1:], Tn, "ACF muestral de la serie", color="C3")
correlograma(ax[0, 2], acf(ruido_n, 20)[1:], Tn, "ACF muestral del ruido: la dependencia real")
ax[1, 0].plot(np.arange(Tn // 2), cambia[: Tn // 2], color="C0", lw=0.8)
ax[1, 0].plot(np.arange(Tn // 2, Tn), cambia[Tn // 2 :], color="C1", lw=0.8)
ax[1, 0].set_title("Cambia la dependencia: $\\phi = 0.8$ y luego $\\phi = -0.8$", fontsize=10)
correlograma(ax[1, 1], acf(cambia, 20)[1:], Tn, "ACF muestral de toda la serie", color="C3")
for mitad, c, dx in [(cambia[: Tn // 2], "C0", -0.18), (cambia[Tn // 2 :], "C1", 0.18)]:
    ax[1, 2].vlines(np.arange(1, 21) + dx, 0, acf(mitad, 20)[1:], color=c, lw=2)
ax[1, 2].axhline(0, color="k", lw=0.6)
ax[1, 2].set_title("ACF muestral de cada mitad", fontsize=9.5)
for a in ax[:, 1:].flat:
    a.set_ylim(-1, 1.05)
guarda(fig, "no_estacionaria.png")
print("no estacionaria: tendencia", np.round(acf(con_tend, 20)[[1, 10, 20]], 2), "ruido", np.round(acf(ruido_n, 1)[1], 2),
      "cambio: toda", np.round(acf(cambia, 2)[1:], 2), "mitades", np.round(acf(cambia[:200], 2)[1:], 2), np.round(acf(cambia[200:], 2)[1:], 2))

# La distribución de Y_t se mueve y se ensancha: cortes de 4000 caminatas en tres instantes.
fig, ax = plt.subplots(1, 2, figsize=(11, 3.4), sharey=True)
for a, d, tit in [(ax[0], 0, "Sin drift: la media no cambia, la varianza sí"), (ax[1], DELTA, f"Con drift $\\delta = {DELTA}$: cambian las dos")]:
    for k, c in [(10, "C0"), (50, "C1"), (200, "C3")]:
        a.hist(W[:, k - 1] + d * k, bins=np.arange(-50, 91, 2), density=True, color=c, alpha=0.5, label=f"$Y_{{{k}}}$")
    a.set_title(tit, fontsize=10)
    a.legend(frameon=False)
guarda(fig, "caminata_cortes.png")

# El mejor pronóstico: futuros posibles desde el último dato.
g = np.random.default_rng(23)
pas_c = np.cumsum(DELTA + g.normal(size=100))
fut = pas_c[-1] + np.cumsum(DELTA + g.normal(size=(100, 60)), axis=1)
hf = np.arange(1, 61)
fig, ax = plt.subplots(figsize=(10, 3.6))
ax.plot(np.arange(1, 101), pas_c, color="C3", lw=1.5, label="observado")
ax.plot(100 + hf, fut.T, color=GRIS, lw=0.4, alpha=0.4)
ax.plot(100 + hf, pas_c[-1] + DELTA * hf, color="C0", lw=2, label="pronóstico $y_t + \\delta h$")
ax.fill_between(100 + hf, pas_c[-1] + DELTA * hf - 1.96 * np.sqrt(hf), pas_c[-1] + DELTA * hf + 1.96 * np.sqrt(hf), color="C0", alpha=0.15, label="$\\pm 1.96\\,\\sigma\\sqrt{h}$")
ax.legend(frameon=False, fontsize=9, loc="upper left")
ax.set_xlabel("t")
guarda(fig, "caminata_pronostico.png")

# Correlación espuria: pares de caminatas independientes.
g = np.random.default_rng(24)
corr = lambda A, B: ((A - A.mean(1, keepdims=True)) * (B - B.mean(1, keepdims=True))).mean(1) / (A.std(1) * B.std(1))
esp = {}
for Tn in (50, 200, 800):
    ea, eb = g.normal(size=(2, 4000, Tn))
    A, B = ea.cumsum(1), eb.cumsum(1)
    esp[Tn] = corr(A, B), corr(ea[:, 1:], eb[:, 1:])
    if Tn == 200:
        cual = int(np.argmin(np.abs(esp[Tn][0] - 0.85)))
        a_ej, b_ej, da, db = A[cual], B[cual], ea[cual, 1:], eb[cual, 1:]
    print(f"espuria T = {Tn}: % |corr| > 0.5 en niveles", round(100 * (np.abs(esp[Tn][0]) > 0.5).mean(), 1), "en diferencias",
          round(100 * (np.abs(esp[Tn][1]) > 0.5).mean(), 1), "desv. est.", round(esp[Tn][0].std(), 2), round(esp[Tn][1].std(), 3))
fig, ax = plt.subplots(1, 3, figsize=(12, 3.5), gridspec_kw={"width_ratios": [1.3, 1, 1.2]})
ax[0].plot(a_ej, color="C0")
ax[0].plot(b_ej, color="C1")
ax[0].set_title(f"Dos caminatas independientes: corr = {np.corrcoef(a_ej, b_ej)[0, 1]:.2f}", fontsize=10)
ax[1].scatter(da, db, s=8, alpha=0.5, color="C0")
ax[1].set_title(f"Sus diferencias: corr = {np.corrcoef(da, db)[0, 1]:.2f}", fontsize=10)
cajas = np.linspace(-1, 1, 41)
ax[2].hist(esp[200][0], bins=cajas, density=True, color="C3", alpha=0.6, label="niveles")
ax[2].hist(esp[200][1], bins=cajas, density=True, color="C0", alpha=0.6, label="diferencias")
ax[2].set_title("Correlación en 4000 pares independientes", fontsize=10)
ax[2].legend(frameon=False, fontsize=9)
guarda(fig, "espuria.png")

# Tendencia más ruido contra caminata con drift: se parecen, pero responden distinto a un choque.
g = np.random.default_rng(25)
Tn, DT = 200, 0.2
tt = np.arange(1, Tn + 1)
e1, e2 = g.normal(size=Tn), g.normal(size=Tn)
tend, cam = DT * tt + 2 * e1, np.cumsum(DT + e2)
golpe = np.zeros(Tn)
golpe[99] = 15
fig, ax = plt.subplots(1, 3, figsize=(12, 3.5), gridspec_kw={"width_ratios": [1.2, 1.2, 1]})
for a, y, y2, c, tit in [(ax[0], tend, tend + golpe, "C0", "Tendencia + ruido: el choque se olvida"),
                         (ax[1], cam, cam + np.cumsum(golpe), "C3", "Caminata con drift: el choque se queda")]:
    a.plot(tt, y2, color="k", lw=0.9, label="con un choque de 15 en $t = 100$")
    a.plot(tt, y, color=c, lw=1, label="sin el choque")
    a.set_title(tit, fontsize=10)
    a.legend(frameon=False, fontsize=8.5, loc="upper left")
    a.set_xlabel("t")
r_t, r_c = acf(np.diff(tend), 10)[1:], acf(np.diff(cam), 10)[1:]
ax[2].axhspan(-1.96 / np.sqrt(Tn), 1.96 / np.sqrt(Tn), color="C0", alpha=0.12, lw=0)
ax[2].axhline(0, color="k", lw=0.6)
ax[2].vlines(np.arange(1, 11) - 0.13, 0, r_t, color="C0", lw=3, label="tendencia + ruido")
ax[2].vlines(np.arange(1, 11) + 0.13, 0, r_c, color="C3", lw=3, label="caminata con drift")
ax[2].set_ylim(-0.7, 0.7)
ax[2].set_title("ACF muestral de las diferencias", fontsize=10)
ax[2].legend(frameon=False, fontsize=8.5)
ax[2].set_xlabel("h")
guarda(fig, "tendencia_o_drift.png")
print("tendencia o drift: rho(1) de las diferencias", round(r_t[0], 2), round(r_c[0], 2))

# =========================================================================================
# Tema 2.3 PACF
# =========================================================================================

# Idea: Y_t y Y_{t-2} están correlacionados solo a través de Y_{t-1}.
PHI = 0.8
y = simula_dependiente(PHI, 3000)[0]
hoy, ayer, antier = y[2:], y[1:-1], y[:-2]
b_hoy = np.polyfit(ayer, hoy, 1)
b_ant = np.polyfit(ayer, antier, 1)
u, v = hoy - np.polyval(b_hoy, ayer), antier - np.polyval(b_ant, ayer)
fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
ax[0].scatter(antier, hoy, s=2, alpha=0.25, color=GRIS)
ax[0].set_title(f"$(y_{{t-2}}, y_t)$: corr = {np.corrcoef(antier, hoy)[0, 1]:+.2f}", fontsize=10)
ax[0].set_xlabel("$y_{t-2}$")
ax[0].set_ylabel("$y_t$")
ax[1].scatter(ayer, hoy, s=2, alpha=0.25, color=GRIS)
xs = np.linspace(ayer.min(), ayer.max(), 2)
ax[1].plot(xs, np.polyval(b_hoy, xs), color="C3", lw=2, label="$L(Y_t \\mid 1, Y_{t-1})$")
ax[1].set_title("Quitamos lo que explica $y_{t-1}$…", fontsize=10)
ax[1].set_xlabel("$y_{t-1}$")
ax[1].legend(frameon=False, fontsize=8.5)
ax[2].scatter(v, u, s=2, alpha=0.25, color="C0")
ax[2].set_title(f"…y correlacionamos los residuos: corr = {np.corrcoef(u, v)[0, 1]:+.2f}", fontsize=10)
ax[2].set_xlabel("$y_{t-2} - L(Y_{t-2} \\mid 1, Y_{t-1})$")
ax[2].set_ylabel("$y_t - L(Y_t \\mid 1, Y_{t-1})$")
guarda(fig, "pacf_idea.png")

# La misma serie, ahora con una sola proyección: el último coeficiente da la misma alpha(2).
unos = np.ones(len(hoy))
c1 = np.linalg.lstsq(np.column_stack([unos, ayer]), hoy, rcond=None)[0][1:]
c2 = np.linalg.lstsq(np.column_stack([unos, ayer, antier]), hoy, rcond=None)[0][1:]
assert abs(c2[1] - np.corrcoef(u, v)[0, 1]) < 0.005
fig, ax = plt.subplots(1, 2, figsize=(11, 3.4), sharey=True, gridspec_kw={"width_ratios": [1, 2]})
for a, c, nombres, tit in [(ax[0], c1, ["$\\phi_{11}$, de $y_{t-1}$"], "Un rezago: $\\alpha(1) = \\phi_{11}$"),
                           (ax[1], c2, ["$\\phi_{21}$, de $y_{t-1}$", "$\\phi_{22}$, de $y_{t-2}$"],
                            "Dos rezagos: $\\alpha(2) = \\phi_{22}$")]:
    barras = a.bar(nombres, c, width=0.45, color=[GRIS] * (len(c) - 1) + ["C3"])
    a.bar_label(barras, fmt="%.2f", padding=4, fontsize=13)
    a.axhline(0, color="k", lw=0.8)
    a.set_xlim(-0.6, len(c) - 0.4)
    a.set_ylim(-0.2, 1.05)
    a.set_title(tit, fontsize=13)
    a.tick_params(axis="x", labelsize=13, length=0)
ax[0].set_ylabel("coeficiente")
guarda(fig, "pacf_ultimo.png")
print("coeficientes con uno y dos rezagos:", c1.round(3), c2.round(3), "corr residuos", np.corrcoef(u, v)[0, 1].round(3))

# Dos cálculos de la PACF muestral de las manchas solares: coinciden.
sol = manchas["Sunspots"].to_numpy()
H = 30
p_sis, p_res = pacf(sol, H), pacf_residuos(sol, H)
fig, ax = plt.subplots(figsize=(9, 3.4))
correlograma(ax, p_sis, len(sol), "PACF muestral de las manchas solares: dos formas de calcularla")
ax.plot(np.arange(1, H + 1), p_res, "x", color="C3", ms=7, label="correlación de residuos (definición)")
ax.plot([], [], "o", color="C0", ms=4, label="último coeficiente de la proyección sobre $k$ rezagos")
ax.legend(frameon=False, fontsize=8.5)
ax.set_xlabel("k (meses)")
guarda(fig, "pacf_calculo.png")
print("max |pacf sistema - residuos| manchas:", np.abs(p_sis - p_res).max())

# ACF y PACF lado a lado en tres procesos simulados.
Ts, H = 300, 20
e = rng.normal(size=Ts + 1)
TH = 0.8
procesos = [
    ("Ruido blanco", e[1:], np.zeros(H), np.zeros(H)),
    ("Cada valor depende del anterior: $Y_t = 0.8\\,Y_{t-1} + \\varepsilon_t$", simula_dependiente(0.8, Ts)[0],
     0.8 ** np.arange(1, H + 1), np.r_[0.8, np.zeros(H - 1)]),
    ("Choque actual más parte del anterior: $Y_t = \\varepsilon_t + 0.8\\,\\varepsilon_{t-1}$", e[1:] + TH * e[:-1],
     np.r_[TH / (1 + TH**2), np.zeros(H - 1)], pacf_desde_acf(np.r_[1, TH / (1 + TH**2), np.zeros(H)], H)),
]
fig, ax = plt.subplots(3, 3, figsize=(12, 7.5), gridspec_kw={"width_ratios": [1.5, 1, 1]})
for i, (nom, y, rt, pt) in enumerate(procesos):
    ax[i, 0].plot(y, color=f"C{i}", lw=0.7)
    ax[i, 0].set_title(nom, fontsize=9.5)
    correlograma(ax[i, 1], acf(y, H)[1:], Ts, "ACF", color=f"C{i}", teorica=rt)
    correlograma(ax[i, 2], pacf(y, H), Ts, "PACF", color=f"C{i}", teorica=pt)
    for a in ax[i, 1:]:
        a.set_ylim(-0.6, 1.05)
ax[0, 1].legend(frameon=False, fontsize=8, loc="upper right")
guarda(fig, "acf_pacf_simulados.png")

# Caminata aleatoria: ACF lenta, PACF con un solo valor grande.
y = sin_drift[0]
fig, ax = plt.subplots(1, 3, figsize=(12, 3.2), gridspec_kw={"width_ratios": [1.5, 1, 1]})
ax[0].plot(t, y, color="C3")
ax[0].set_title("Caminata aleatoria sin drift", fontsize=10)
correlograma(ax[1], acf(y, 20)[1:], Tw, "ACF", color="C3")
correlograma(ax[2], pacf(y, 20), Tw, "PACF", color="C3")
guarda(fig, "caminata_pacf.png")

# Esquema: directo contra heredado.
fig, ax = plt.subplots(figsize=(10, 2.7))
ax.axis("off")
ax.set_xlim(0, 10)
ax.set_ylim(0, 3)
caja = {"boxstyle": "round,pad=0.5", "fc": "white", "ec": "C0", "lw": 1.5}
for x0, tx in [(1.2, "$Y_{t-2}$"), (5, "$Y_{t-1}$"), (8.8, "$Y_t$")]:
    ax.text(x0, 1, tx, ha="center", va="center", fontsize=16, bbox=caja)
for x0, x1 in [(1.9, 4.3), (5.7, 8.2)]:
    ax.annotate("", (x1, 1), (x0, 1), arrowprops={"arrowstyle": "-|>", "color": "C0", "lw": 2})
    ax.text((x0 + x1) / 2, 0.55, "0.8", ha="center", color="C0", fontsize=13)
ax.annotate("", (8.6, 1.5), (1.4, 1.5), arrowprops={"arrowstyle": "-|>", "color": "C3", "lw": 1.5, "ls": "--", "connectionstyle": "arc3,rad=-0.18"})
ax.text(5, 2.6, "¿flecha directa? No: 0.64 = 0.8 × 0.8 se hereda", ha="center", color="C3", fontsize=12)
guarda(fig, "directa_indirecta.png")

# El caso k = 2: alpha(2) mide el exceso de rho(2) sobre rho(1)^2.
fig, ax = plt.subplots(figsize=(8.5, 3.4))
for r1, c in [(0.8, "C1"), (0.8 / 1.64, "C2")]:
    r2 = np.linspace(2 * r1**2 - 1, 1, 50)  # rango en que la matriz 3x3 es semidefinida positiva
    ax.plot(r2, (r2 - r1**2) / (1 - r1**2), color=c, label=f"$\\rho(1) = {r1:.2f}$")
    ax.plot(r1**2, 0, "o", color=c)
ax.plot(0, -((0.8 / 1.64) ** 2) / (1 - (0.8 / 1.64) ** 2), "s", color="C3", ms=8, label="$Y_t = \\varepsilon_t + 0.8\\,\\varepsilon_{t-1}$")
ax.axhline(0, color="k", lw=0.6)
ax.set_xlabel("$\\rho(2)$")
ax.set_ylabel("$\\alpha(2)$")
ax.set_title("Cero justo donde $\\rho(2) = \\rho(1)^2$ (puntos)", fontsize=10)
ax.legend(frameon=False, fontsize=9)
guarda(fig, "pacf_k2.png")

# El atajo: la pendiente entre residuos es el coeficiente del último rezago.
g = np.random.default_rng(31)
e = g.normal(size=5200)
y = np.zeros(5200)
for k in range(2, 5200):
    y[k] = 0.5 * y[k - 1] + 0.3 * y[k - 2] + e[k]
hoy, ayer, antier = y[202:], y[201:-1], y[200:-2]
v = hoy - np.polyval(np.polyfit(ayer, hoy, 1), ayer)
u = antier - np.polyval(np.polyfit(ayer, antier, 1), ayer)
coef = np.linalg.lstsq(np.column_stack([np.ones(len(hoy)), ayer, antier]), hoy, rcond=None)[0]
pend = (u @ v) / (u @ u)
assert np.isclose(pend, coef[2])
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.5))
ax[0].scatter(u, v, s=2, alpha=0.25, color=GRIS)
xs = np.array([u.min(), u.max()])
ax[0].plot(xs, pend * xs, color="C3", lw=2, label=f"pendiente = {pend:.3f}")
ax[0].set_xlabel("$U$: parte nueva de $y_{t-2}$")
ax[0].set_ylabel("$V$: parte nueva de $y_t$")
ax[0].legend(frameon=False)
ax[0].set_title("$Y_t = 0.5\\,Y_{t-1} + 0.3\\,Y_{t-2} + \\varepsilon_t$", fontsize=10)
vals = [pend, coef[2], np.corrcoef(u, v)[0, 1]]
ax[1].barh(["pendiente entre residuos", "coeficiente de $y_{t-2}$ en la regresión", "correlación de residuos, $\\hat\\alpha(2)$"], vals, color=["C3", "C0", "C2"])
for k, x0 in enumerate(vals):
    ax[1].text(x0 + 0.005, k, f"{x0:.3f}", va="center")
ax[1].set_xlim(0, 0.42)
ax[1].invert_yaxis()
ax[1].set_title("Tres cálculos, el mismo número", fontsize=10)
guarda(fig, "pacf_pendiente.png")

# Dependencia directa en los rezagos 1, 2 y 365: ACF y PACF teóricas.
F1, F2, F365 = 0.5, 0.2, 0.25
N = 40000
psi = np.zeros(N)  # Y_t como suma de choques pasados: peso de cada choque
psi[0] = 1
for j in range(1, N):
    psi[j] = F1 * psi[j - 1] + (F2 * psi[j - 2] if j >= 2 else 0) + (F365 * psi[j - 365] if j >= 365 else 0)
g365 = np.array([psi[: N - h] @ psi[h:] for h in range(401)])
r365 = g365 / g365[0]
a365 = pacf_desde_acf(r365, 400)
assert np.isclose(a365[364], F365) and np.abs(a365[365:]).max() < 1e-8
assert np.isclose(a365[363], F1 * F365 / (1 - F365**2))
print("1, 2, 365: ACF en 1, 2, 182, 364, 365:", np.round(r365[[1, 2, 182, 364, 365]], 3), "PACF en 1, 2, 3, 363, 364, 365, 366:",
      np.round(a365[[0, 1, 2, 362, 363, 364, 365]], 3), "max |PACF| en 3..330:", np.abs(a365[2:330]).max())
k = np.arange(1, 401)
fig, ax = plt.subplots(1, 2, figsize=(12, 3.4), sharey=True)
for a, v, tit in [(ax[0], r365[1:], "ACF teórica"), (ax[1], a365, "PACF teórica")]:
    a.axhline(0, color="k", lw=0.6)
    a.vlines(k, 0, v, color=GRIS, lw=1)
    a.plot([1, 2, 365], v[[0, 1, 364]], "o", color="C3", ms=5, label="rezagos 1, 2 y 365")
    a.set_title(tit, fontsize=10)
    a.set_xlabel("rezago")
    a.legend(frameon=False, fontsize=9, loc="upper center")
guarda(fig, "rezago365.png")

# Dos trampas: el 364 en la PACF, y Melbourne, con ACF alta en 365 pero sin dependencia directa.
p_temp = pacf(temp, 400)
fig, ax = plt.subplots(1, 3, figsize=(12, 3.5))
z = np.arange(357, 370)
ax[0].bar(z - 0.2, a365[z - 1], width=0.4, color="C0", label="PACF $\\alpha(k)$")
ax[0].bar(z + 0.2, np.where(z == 365, F365, 0), width=0.4, color="C3", label="coeficiente verdadero")
ax[0].set_title("Proceso con rezagos 1, 2 y 365", fontsize=10)
ax[0].legend(frameon=False, fontsize=8.5, loc="upper left")
ax[0].set_ylim(0, 0.36)
ax[0].set_xticks([357, 361, 365, 369])
for a, v, tit in [(ax[1], r_temp[1:401], "Melbourne: ACF muestral"), (ax[2], p_temp, "Melbourne: PACF muestral")]:
    correlograma(a, v, len(temp), tit, color=GRIS)
    a.plot(365, v[364], "o", color="C3", ms=7, label=f"rezago 365: {v[364]:+.2f}")
    a.legend(frameon=False, fontsize=9, loc="upper right")
    a.set_ylim(-0.6, 1.05)
for a in ax:
    a.set_xlabel("rezago")
guarda(fig, "rezago365_trampas.png")
b_temp = 1.96 / np.sqrt(len(temp))
print("Melbourne: ACF(365) =", r_temp[365], "PACF(365) =", p_temp[364], "banda", b_temp, "PACF fuera en 1..365:", int((np.abs(p_temp[:365]) > b_temp).sum()))

# El costo de estimar rezagos de más: 10 años diarios para estimar, 10 más para evaluar.
g = np.random.default_rng(365)
n_est, n_ev, quema = 3650, 3650, 4000


def matriz(y, rezagos, filas):
    return np.column_stack([np.ones(len(filas))] + [y[filas - l] for l in rezagos])


listas = {"1 y 2": [1, 2], "1, 2 y 365": [1, 2, 365], "1 a 30 y 365": [*range(1, 31), 365], "1 a 365": list(range(1, 366))}
errores = {nom: [] for nom in listas}
for _ in range(20):
    e = g.normal(size=quema + n_est + n_ev)
    y = np.zeros_like(e)
    for k in range(365, len(e)):
        y[k] = F1 * y[k - 1] + F2 * y[k - 2] + F365 * y[k - 365] + e[k]
    y = y[quema:]
    est, ev = np.arange(365, n_est), np.arange(n_est, n_est + n_ev)
    for nom, L in listas.items():
        beta = np.linalg.lstsq(matriz(y, L, est), y[est], rcond=None)[0]
        errores[nom].append(np.mean((y[ev] - matriz(y, L, ev) @ beta) ** 2))
medias = [np.mean(v) for v in errores.values()]
fig, ax = plt.subplots(figsize=(9.5, 3.2))
ax.barh([f"rezagos {n}" for n in listas], medias, color=["C1", "C0", GRIS, "C3"])
for k, v in enumerate(medias):
    ax.text(v + 0.003, k, f"{v:.3f}", va="center")
ax.axvline(1, color="k", ls="--", lw=1)
ax.text(1.001, -0.62, "mínimo posible: $\\sigma^2 = 1$", fontsize=9)
ax.set_xlim(0.95, 1.2)
ax.set_ylim(3.5, -0.85)
ax.set_xlabel("error cuadrático medio en 10 años nuevos (el eje empieza en 0.95)")
guarda(fig, "costo_rezagos.png")
print("costo de rezagos:", dict(zip(listas, np.round(medias, 3))), "todos contra tres:", medias[3] / medias[1] - 1, "p/n:", 366 / len(est))

# =========================================================================================
# Tema 2.4 Leer la ACF y la PACF
# =========================================================================================

# Patrones en series simuladas: tendencia, estacionalidad, ambas.
Tp, m, H = 144, 12, 40
tp = np.arange(1, Tp + 1)
ruido = rng.normal(size=Tp)
hp = np.arange(1, H + 1)
s2 = 0.05**2 * (Tp**2 - 1) / 12  # varianza muestral de la recta 0.05 t
k_tend = s2 / (s2 + 1)
casos = [
    ("Tendencia: $0.05\\,t + \\varepsilon_t$", 0.05 * tp + ruido, k_tend * (1 - 3 * hp / Tp + 2 * (hp / Tp) ** 3), f"≈ ${k_tend:.2f}\\,(1 - 3h/T)$"),
    ("Estacionalidad: $2\\cos(2\\pi t/12) + \\varepsilon_t$", 2 * np.cos(2 * np.pi * tp / m) + ruido,
     2 / 3 * np.cos(2 * np.pi * np.arange(1, H + 1) / m), "≈ $\\frac{2}{3}\\cos(2\\pi h/12)$"),
    ("Ambas", 0.05 * tp + 2 * np.cos(2 * np.pi * tp / m) + ruido, None, None),
]
fig, ax = plt.subplots(3, 3, figsize=(12, 7.5), gridspec_kw={"width_ratios": [1.5, 1, 1]})
for i, (nom, y, aprox, et) in enumerate(casos):
    ax[i, 0].plot(tp, y, color=f"C{i}")
    ax[i, 0].set_title(nom, fontsize=10)
    correlograma(ax[i, 1], acf(y, H)[1:], Tp, "ACF", color=f"C{i}")
    if aprox is not None:
        ax[i, 1].plot(np.arange(1, H + 1), aprox, "--", color="k", lw=1.2, label=et)
        ax[i, 1].legend(frameon=False, fontsize=8, loc="lower left")
    correlograma(ax[i, 2], pacf(y, H), Tp, "PACF", color=f"C{i}")
    for a in ax[i, 1:]:
        a.set_ylim(-1, 1.05)
        a.set_xticks([0, 12, 24, 36])
guarda(fig, "patrones.png")

# Pasajeros: nivel y primera diferencia.
pas = pasajeros["Passengers"].to_numpy().astype(float)
H = 40
fig, ax = plt.subplots(2, 3, figsize=(12, 5.4), gridspec_kw={"width_ratios": [1.5, 1, 1]})
for i, (nom, y) in enumerate([("Pasajeros aéreos (miles)", pas), ("Diferencia mensual $y_t - y_{t-1}$", np.diff(pas))]):
    ax[i, 0].plot(y, color=f"C{i}")
    ax[i, 0].set_title(nom, fontsize=10)
    correlograma(ax[i, 1], acf(y, H)[1:], len(y), "ACF", color=f"C{i}")
    correlograma(ax[i, 2], pacf(y, H), len(y), "PACF", color=f"C{i}")
    for a in ax[i, 1:]:
        a.set_ylim(-0.7, 1.05)
        a.set_xticks([0, 12, 24, 36])
ax[1, 0].set_xlabel("mes")
guarda(fig, "pasajeros_acf.png")
print("pasajeros dif: rho(12) =", acf(np.diff(pas), 24)[12], "rho(24) =", acf(np.diff(pas), 24)[24])

# Melbourne: ACF larga (estacionalidad anual) y PACF corta.
fig, ax = plt.subplots(1, 2, figsize=(12, 3.4), gridspec_kw={"width_ratios": [1.8, 1]})
correlograma(ax[0], acf(temp, 1100)[1:], len(temp), "ACF de la temperatura mínima, 3 años de rezagos")
ax[0].set_xticks([0, 365, 730, 1095])
ax[0].set_xlabel("h (días)")
correlograma(ax[1], pacf(temp, 30), len(temp), "PACF, primeros 30 rezagos")
ax[1].set_xlabel("k (días)")
guarda(fig, "melbourne_acf.png")

# Manchas solares: ciclo sin periodo fijo.
fig, ax = plt.subplots(1, 3, figsize=(12, 3.2), gridspec_kw={"width_ratios": [1.5, 1.2, 1]})
ax[0].plot(manchas["Month"], sol, color="C2", lw=0.5)
ax[0].set_title("Manchas solares (mensual)", fontsize=10)
correlograma(ax[1], acf(sol, 300)[1:], len(sol), "ACF: oscilación amortiguada", color="C2")
ax[1].set_xticks([0, 132, 264])
ax[1].set_xlabel("h (meses)")
correlograma(ax[2], pacf(sol, 30), len(sol), "PACF", color="C2")
ax[2].set_xlabel("k (meses)")
guarda(fig, "manchas_acf.png")

# Nacimientos diarios en California, 1959: casi ruido blanco alrededor de un nivel.
nac = nacimientos["Births"].to_numpy().astype(float)
fig, ax = plt.subplots(1, 3, figsize=(12, 3.2), gridspec_kw={"width_ratios": [1.5, 1, 1]})
ax[0].plot(nacimientos["Date"], nac, color="C4", lw=0.8)
ax[0].set_title("Nacimientos diarios de niñas, California 1959", fontsize=10)
correlograma(ax[1], acf(nac, 30)[1:], len(nac), "ACF", color="C4")
correlograma(ax[2], pacf(nac, 30), len(nac), "PACF", color="C4")
for a in ax[1:]:
    a.set_ylim(-0.35, 0.5)
guarda(fig, "nacimientos_acf.png")
print("nacimientos rho(1..3):", np.round(acf(nac, 3)[1:], 3), "pacf(1..3):", np.round(pacf(nac, 3), 3))

# Adivina el proceso: cinco series y sus correlogramas en otro orden.
g = np.random.default_rng(41)
Ta = 200
ta = np.arange(1, Ta + 1)
cinco = [simula_dependiente(0.85, Ta, g=g)[0], np.cumsum(g.normal(size=Ta)), g.normal(size=Ta),
         1.5 * np.cos(2 * np.pi * ta / 12) + g.normal(size=Ta), simula_dependiente(-0.7, Ta, g=g)[0]]
orden = [2, 4, 1, 0, 3]  # el correlograma i corresponde a la serie orden[i]
for nombre, filas in [("adivina.png", orden), ("adivina_respuestas.png", range(5))]:
    fig, ax = plt.subplots(5, 3, figsize=(14.5, 6.2), sharex="col", gridspec_kw={"width_ratios": [1.7, 1, 1]})
    for i, j in enumerate(filas):
        ax[i, 0].plot(cinco[i], color="k", lw=0.8)
        ax[i, 0].set_ylabel("ABCDE"[i], rotation=0, fontsize=15, fontweight="bold", labelpad=16, va="center")
        num, col = orden.index(j) + 1, "k" if nombre == "adivina.png" else f"C{j}"
        correlograma(ax[i, 1], acf(cinco[j], 30)[1:], Ta, f"{num}: ACF", color=col)
        correlograma(ax[i, 2], pacf(cinco[j], 30), Ta, f"{num}: PACF", color=col)
        for a in ax[i, 1:]:
            a.set_ylim(-1, 1.05)
            a.set_xticks([0, 12, 24])
    guarda(fig, nombre)

# Caso completo: nacimientos. Se eligen rezagos con los primeros 275 días; los últimos 90 solo evalúan.
CORTE = 275
antes = nac[:CORTE]
r_a, p_a = acf(antes, 28), pacf(antes, 28)
b_a = 1.96 / np.sqrt(CORTE)
fig, ax = plt.subplots(1, 3, figsize=(12, 3.5), gridspec_kw={"width_ratios": [1.6, 1, 1]})
ax[0].plot(np.arange(1, CORTE + 1), antes, color="C4", lw=0.8)
ax[0].plot(np.arange(CORTE + 1, 366), nac[CORTE:], color=GRIS, lw=0.8)
ax[0].axvline(CORTE + 0.5, color="k", ls="--", lw=1)
ax[0].text(CORTE + 5, nac.max(), "para evaluar", fontsize=9, va="top")
ax[0].set_title("Nacimientos diarios de niñas, California 1959", fontsize=10)
ax[0].set_xlabel("día")
correlograma(ax[1], r_a[1:], CORTE, "ACF, primeros 275 días", color="C4")
correlograma(ax[2], p_a, CORTE, "PACF, primeros 275 días", color="C4")
for a in ax[1:]:
    a.set_ylim(-0.25, 0.4)
    a.set_xticks([1, 7, 14, 21, 28])
guarda(fig, "caso_mirar.png")
print("caso: banda", b_a, "ACF fuera", [(h, round(r_a[h], 2)) for h in range(1, 29) if abs(r_a[h]) > b_a],
      "PACF fuera", [(h, round(p_a[h - 1], 2)) for h in range(1, 29) if abs(p_a[h - 1]) > b_a], "Ljung-Box", ljung_box(r_a, CORTE, 20))
est, ev = np.arange(28, CORTE), np.arange(CORTE, 365)
opciones = {"ninguno (la media)": [], "1": [1], "1 y 7": [1, 7], "1 a 7": list(range(1, 8)), "1 a 28": list(range(1, 29))}
dentro, fuera_m = [], []
for nom, L in opciones.items():
    beta = np.linalg.lstsq(matriz(nac, L, est), nac[est], rcond=None)[0]
    res = nac[est] - matriz(nac, L, est) @ beta
    dentro.append(np.mean(res**2))
    fuera_m.append(np.mean((nac[ev] - matriz(nac, L, ev) @ beta) ** 2))
    if L == [1, 7]:
        r_res = acf(res, 28)
        print("caso, rezagos 1 y 7: coeficientes", np.round(beta, 2), "Ljung-Box de los residuos", ljung_box(r_res, len(res), 20),
              "fuera", [(h, round(r_res[h], 2)) for h in range(1, 29) if abs(r_res[h]) > 1.96 / np.sqrt(len(res))])
print("caso: rezagos, ECM dentro, ECM en los 90 días", list(zip(opciones, np.round(dentro, 1), np.round(fuera_m, 1))))
fig, ax = plt.subplots(1, 2, figsize=(12, 3.5), gridspec_kw={"width_ratios": [1, 1.3]})
correlograma(ax[0], r_res[1:], len(est), "ACF de los residuos con los rezagos 1 y 7", color="C2")
ax[0].set_ylim(-0.25, 0.4)
ax[0].set_xticks([1, 7, 14, 21, 28])
pos = np.arange(len(opciones))
ax[1].barh(pos - 0.2, dentro, height=0.38, color=GRIS, label="datos usados para estimar")
ax[1].barh(pos + 0.2, fuera_m, height=0.38, color="C3", label="últimos 90 días")
for k in pos:
    ax[1].text(dentro[k] + 0.5, k - 0.2, f"{dentro[k]:.1f}", va="center", fontsize=8.5)
    ax[1].text(fuera_m[k] + 0.5, k + 0.2, f"{fuera_m[k]:.1f}", va="center", fontsize=8.5)
ax[1].set_yticks(pos, [f"rezagos: {n}" for n in opciones])
ax[1].invert_yaxis()
ax[1].set_xlim(0, 100)
ax[1].legend(frameon=False, fontsize=8.5, loc="center right")
ax[1].set_title("Error cuadrático medio", fontsize=10)
guarda(fig, "caso_elegir.png")
