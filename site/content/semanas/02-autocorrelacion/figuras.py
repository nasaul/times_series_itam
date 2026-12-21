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


# Autocomprobación: la PACF por el sistema de ecuaciones coincide con la definición por residuos.
_y = simula_dependiente(0.6, 3000)[0]
assert np.allclose(pacf(_y, 5), pacf_residuos(_y, 5), atol=0.01), "pacf: las dos formas de cálculo no coinciden"
assert np.isclose(acf(_y, 3)[0], 1.0)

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
correlograma(ax[0], rb[0, 1:], Tb, f"Una serie de ruido blanco, T = {Tb}")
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

# =========================================================================================
# Tema 2.2 Caminata aleatoria
# =========================================================================================
M, Tw = 300, 200
choques = rng.normal(size=(M, Tw))
sin_deriva = np.cumsum(choques, axis=1)
DELTA = 0.2
con_deriva = np.cumsum(DELTA + choques, axis=1)
t = np.arange(1, Tw + 1)

fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for a, Y, d, tit in [(ax[0], sin_deriva, 0, "Sin deriva: $Y_t = Y_{t-1} + \\varepsilon_t$"),
                     (ax[1], con_deriva, DELTA, f"Con deriva: $Y_t = {DELTA} + Y_{{t-1}} + \\varepsilon_t$")]:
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
rw = acf_muchas(sin_deriva, H)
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
y = con_deriva[0]
dy = np.diff(y)
fig, ax = plt.subplots(2, 2, figsize=(11, 5))
ax[0, 0].plot(t, y, color="C3")
ax[0, 0].set_title(f"Caminata con deriva $\\delta = {DELTA}$", fontsize=10)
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

# Dos cálculos de la PACF muestral de las manchas solares: coinciden.
sol = manchas["Sunspots"].to_numpy()
H = 30
p_sis, p_res = pacf(sol, H), pacf_residuos(sol, H)
fig, ax = plt.subplots(figsize=(9, 3.4))
correlograma(ax, p_sis, len(sol), "PACF muestral de las manchas solares: dos formas de calcularla")
ax.plot(np.arange(1, H + 1), p_res, "x", color="C3", ms=7, label="correlación de residuos (definición)")
ax.plot([], [], "o", color="C0", ms=4, label="último coeficiente de $\\hat\\Gamma_k^{-1}\\hat\\gamma_k$")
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
y = sin_deriva[0]
fig, ax = plt.subplots(1, 3, figsize=(12, 3.2), gridspec_kw={"width_ratios": [1.5, 1, 1]})
ax[0].plot(t, y, color="C3")
ax[0].set_title("Caminata aleatoria sin deriva", fontsize=10)
correlograma(ax[1], acf(y, 20)[1:], Tw, "ACF", color="C3")
correlograma(ax[2], pacf(y, 20), Tw, "PACF", color="C3")
guarda(fig, "caminata_pacf.png")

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
