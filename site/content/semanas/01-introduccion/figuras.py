# /// script
# requires-python = ">=3.13"
# dependencies = ["polars", "matplotlib"]
# ///
"""Figuras de la semana 1. Desde la raíz del repo:

    uv run --with polars --with matplotlib site/content/semanas/01-introduccion/figuras.py

Los datos reales se descargan de commits fijos y las simulaciones usan semilla fija,
así que las figuras son reproducibles.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import polars as pl

AQUI = Path(__file__).parent
BROWNLEE = "https://raw.githubusercontent.com/jbrownlee/Datasets/d20fcb6402ae34e653d4513b00f39257bb37ed7f"
OWID = "https://raw.githubusercontent.com/owid/co2-data/7c2082bcb5a4d340aa8b32a3374c68743848e2b0/owid-co2-data.csv"
PAISES = ["Mexico", "Brazil", "Argentina", "Chile", "Colombia"]
GRIS = "0.55"

plt.rcParams.update({"figure.dpi": 150, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
rng = np.random.default_rng(2027)


def guarda(fig, nombre):
    fig.tight_layout()
    fig.savefig(AQUI / nombre, facecolor="white")
    plt.close(fig)


def anios(ax, cada=1):
    ax.xaxis.set_major_locator(mdates.YearLocator(cada))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


# Datos reales ------------------------------------------------------------------------------
pasajeros = pl.read_csv(f"{BROWNLEE}/airline-passengers.csv").with_columns(
    pl.col("Month").str.to_date("%Y-%m")
)
temperatura = pl.read_csv(f"{BROWNLEE}/daily-min-temperatures.csv").with_columns(
    pl.col("Date").str.to_date()
)
manchas = pl.read_csv(f"{BROWNLEE}/monthly-sunspots.csv").with_columns(
    pl.col("Month").str.to_date("%Y-%m")
)
owid = pl.read_csv(
    OWID,
    columns=["country", "year", "co2_per_capita", "population"],
    schema_overrides={"co2_per_capita": pl.Float64, "population": pl.Float64},
)

# Formato panel: una fila por (serie, fecha). Es el mismo código que aparece en las notas.
panel = (
    owid.filter(pl.col("country").is_in(PAISES), pl.col("year") >= 1950)
    .select(
        pl.col("country").alias("unique_id"),
        pl.date(pl.col("year"), 1, 1).alias("ds"),
        pl.col("co2_per_capita").alias("y"),
    )
    .drop_nulls()
    .sort("unique_id", "ds")
)
print(panel.head())
print(panel.group_by("unique_id").agg(pl.len().alias("n"), pl.col("ds").min().alias("desde"), pl.col("ds").max().alias("hasta")).sort("unique_id"))
mx = panel.filter(pl.col("unique_id") == "Mexico")
COLOR = {p: f"C{i}" for i, p in enumerate(sorted(PAISES))}

# 1. Cuatro series reales -------------------------------------------------------------------
fig, ax = plt.subplots(2, 2, figsize=(10, 5.6))
ax[0, 0].plot(pasajeros["Month"], pasajeros["Passengers"], color="C0")
ax[0, 0].set_title("Pasajeros aéreos internacionales (miles, mensual)")
t88 = temperatura.filter(pl.col("Date").dt.year() >= 1988)
ax[0, 1].plot(t88["Date"], t88["Temp"], color="C1", lw=0.6)
ax[0, 1].set_title("Temperatura mínima en Melbourne (°C, diaria)")
anios(ax[0, 1])
ax[1, 0].plot(manchas["Month"], manchas["Sunspots"], color="C2", lw=0.5)
ax[1, 0].set_title("Manchas solares (mensual)")
ax[1, 1].plot(mx["ds"], mx["y"], color="C3")
ax[1, 1].set_title("CO₂ per cápita en México (t, anual)")
guarda(fig, "ejemplos.png")

# 2. Componentes, una figura cada uno --------------------------------------------------------
# Tendencia: población de México.
pob = owid.filter(pl.col("country") == "Mexico", pl.col("year") >= 1950).drop_nulls("population")
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.plot(pob["year"], pob["population"] / 1e6, color="C0", lw=2)
ax.set_title("Población de México (millones, anual)")
ax.annotate("crece rápido…", xy=(1975, 60), xytext=(1955, 90), arrowprops={"arrowstyle": "->"})
ax.annotate("…y cada vez más lento", xy=(2015, 120), xytext=(1978, 115), arrowprops={"arrowstyle": "->"})
guarda(fig, "tendencia.png")

# Estacionalidad: temperatura mínima, la serie y un año encima del otro.
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), gridspec_kw={"width_ratios": [1.4, 1]})
ax[0].plot(temperatura["Date"], temperatura["Temp"], color="C1", lw=0.4)
ax[0].set_title("Temperatura mínima en Melbourne (°C, diaria)")
anios(ax[0], 2)
mensual = (
    temperatura.group_by(pl.col("Date").dt.year().alias("anio"), pl.col("Date").dt.month().alias("mes"))
    .agg(pl.col("Temp").mean())
    .sort("anio", "mes")
)
for (anio,), g in mensual.group_by("anio", maintain_order=True):
    ax[1].plot(g["mes"], g["Temp"], color="C1", alpha=0.45)
ax[1].set_xticks(range(1, 13), list("EFMAMJJASOND"))
ax[1].set_title("Promedio mensual, un año encima del otro")
guarda(fig, "estacionalidad.png")

# Ciclos irregulares: manchas solares, picos de la media móvil de 13 meses.
suave = manchas.with_columns(pl.col("Sunspots").rolling_mean(13, center=True).alias("m")).drop_nulls()
picos = suave.filter(pl.col("m") == pl.col("m").rolling_max(97, center=True), pl.col("m") > 40)
fig, ax = plt.subplots(figsize=(9, 3.8))
ax.plot(manchas["Month"], manchas["Sunspots"], color="C2", lw=0.4, alpha=0.5)
ax.plot(suave["Month"], suave["m"], color="C2", lw=1.6)
ax.plot(picos["Month"], picos["m"], "v", color="k", ms=5)
sep = np.diff(picos["Month"].dt.year().to_numpy())
ax.set_title(f"Manchas solares: {len(picos)} picos separados por entre {sep.min()} y {sep.max()} años, con alturas distintas")
guarda(fig, "ciclos.png")

# Cambio de régimen: CO2 per cápita en México, quiebre en 1982.
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.plot(mx["ds"].dt.year(), mx["y"], color="C3", lw=2)
ax.axvline(1982, color="k", ls="--", lw=1)
ax.axvspan(1950, 1982, color="C3", alpha=0.07)
ax.text(1960, 3.6, "crecimiento sostenido", ha="center")
ax.text(2002, 2.6, "meseta y descenso", ha="center")
ax.text(1983, 1.2, "1982: crisis de la deuda", fontsize=9)
ax.set_title("CO₂ per cápita en México (t, anual)")
guarda(fig, "regimen.png")

# 3. Split aleatorio vs. split temporal ------------------------------------------------------
fechas, y = pasajeros["Month"].to_numpy(), pasajeros["Passengers"].to_numpy()
n = len(y)
conjuntos = [("entrenamiento", "C0"), ("calibración", "C1"), ("prueba", "C2")]
azar = rng.choice(3, size=n, p=[0.6, 0.2, 0.2])
tiempo = np.repeat([0, 1, 2], [int(0.6 * n), int(0.2 * n), n - int(0.6 * n) - int(0.2 * n)])
fig, ax = plt.subplots(2, 1, figsize=(9, 5.4), sharex=True)
for a, etiqueta, titulo in [
    (ax[0], azar, "Split aleatorio: el entrenamiento contiene meses posteriores a la prueba (fuga del futuro)"),
    (ax[1], tiempo, "Split temporal: se entrena con el pasado y se evalúa en el futuro"),
]:
    a.plot(fechas, y, color=GRIS, lw=0.8, zorder=1)
    for k, (nombre, c) in enumerate(conjuntos):
        a.scatter(fechas[etiqueta == k], y[etiqueta == k], s=14, color=c, label=nombre, zorder=2)
    a.set_title(titulo, fontsize=10)
ax[0].legend(frameon=False, ncols=3, loc="upper left")
guarda(fig, "split.png")

# 4. Proceso simulado: cada paso suma un choque normal ----------------------------------------
T, M = 100, 300
caminos = np.cumsum(rng.normal(size=(M, T)), axis=1)
t = np.arange(1, T + 1)
T0, T1, T2 = 60, 30, 80

# Variable aleatoria: fijo t, la distribución de Y_t entre realizaciones.
fig, ax = plt.subplots(1, 2, figsize=(10, 4), sharey=True, gridspec_kw={"width_ratios": [3, 1]})
ax[0].plot(t, caminos[:80].T, color=GRIS, lw=0.5, alpha=0.5)
ax[0].axvline(T0, color="C0", lw=2)
ax[0].scatter(np.full(M, T0), caminos[:, T0 - 1], s=6, color="C0", zorder=3)
ax[0].set_xlabel("t")
ax[0].set_title(f"Muchas realizaciones posibles; fijamos t = {T0}")
ax[1].hist(caminos[:, T0 - 1], bins=30, orientation="horizontal", color="C0", alpha=0.7)
ax[1].set_title(f"Distribución de $Y_{{{T0}}}$")
ax[1].set_xlabel("frecuencia")
guarda(fig, "variable_aleatoria.png")

# Realización: fijo ω, una trayectoria completa.
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(t, caminos[:80].T, color=GRIS, lw=0.5, alpha=0.35)
ax.plot(t, caminos[0], color="C3", lw=2.2, label=r"la realización observada: $t \mapsto Y_t(\omega)$")
ax.plot([], [], color=GRIS, label="otras realizaciones que pudieron ocurrir")
ax.set_xlabel("t")
ax.legend(frameon=False, loc="upper left")
guarda(fig, "realizacion.png")

# Distribuciones finito-dimensionales: dos cortes y su dispersión conjunta.
fig, ax = plt.subplots(1, 2, figsize=(10, 4), gridspec_kw={"width_ratios": [1.6, 1]})
ax[0].plot(t, caminos[:80].T, color=GRIS, lw=0.5, alpha=0.4)
for tk, c in [(T1, "C0"), (T2, "C1")]:
    ax[0].axvline(tk, color=c, lw=2)
    ax[0].scatter(np.full(M, tk), caminos[:, tk - 1], s=6, color=c, zorder=3)
ax[0].set_xticks([T1, T2], ["$t_1$", "$t_2$"])
ax[0].set_title("Dos cortes del mismo conjunto de realizaciones")
ax[1].scatter(caminos[:, T1 - 1], caminos[:, T2 - 1], s=8, color="C4", alpha=0.6)
ax[1].set_xlabel("$Y_{t_1}$")
ax[1].set_ylabel("$Y_{t_2}$")
ax[1].set_title("Cada realización da un punto $(Y_{t_1}, Y_{t_2})$")
guarda(fig, "finito_dimensional.png")

# Momentos del proceso: media y banda por t, covarianzas entre pares (s, t).
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
media, sd = caminos.mean(axis=0), caminos.std(axis=0)
ax[0].plot(t, caminos[:40].T, color=GRIS, lw=0.5, alpha=0.4)
ax[0].plot(t, media, color="C0", lw=2, label=r"$\hat\mu_t$")
ax[0].fill_between(t, media - 2 * sd, media + 2 * sd, color="C0", alpha=0.15, label=r"$\hat\mu_t \pm 2\sqrt{\hat\gamma(t,t)}$")
ax[0].legend(frameon=False, loc="upper left")
ax[0].set_xlabel("t")
im = ax[1].imshow(np.cov(caminos, rowvar=False), origin="lower", extent=(1, T, 1, T), cmap="viridis")
fig.colorbar(im, ax=ax[1], label=r"$\hat\gamma(s, t)$")
ax[1].set_xlabel("t")
ax[1].set_ylabel("s")
ax[1].set_title("Matriz de covarianzas entre instantes")
guarda(fig, "momentos.png")

# 5. Conjunta, marginales y una condicional (temperatura de ayer y de hoy) --------------------
pares = temperatura.select(pl.col("Temp").shift(1).alias("ayer"), pl.col("Temp").alias("hoy")).drop_nulls()
x, z = pares["ayer"].to_numpy(), pares["hoy"].to_numpy()
fig = plt.figure(figsize=(9, 5))
gs = fig.add_gridspec(2, 3, width_ratios=[4, 1, 2.6], height_ratios=[1, 4], hspace=0.05, wspace=0.05)
centro = fig.add_subplot(gs[1, 0])
arriba = fig.add_subplot(gs[0, 0], sharex=centro)
lado = fig.add_subplot(gs[1, 1], sharey=centro)
cond = fig.add_subplot(gs[1, 2], sharey=centro)
centro.scatter(x, z, s=3, alpha=0.25, color=GRIS)
franja = np.abs(x - 15) <= 0.5
centro.scatter(x[franja], z[franja], s=5, color="C3")
centro.set_xlabel("ayer, $y_{t-1}$ (°C)")
centro.set_ylabel("hoy, $y_t$ (°C)")
arriba.hist(x, bins=40, color="C0", alpha=0.7)
arriba.set_title("conjunta (centro) y marginales (bordes)", fontsize=10)
lado.hist(z, bins=40, orientation="horizontal", color="C0", alpha=0.7)
cond.hist(z[franja], bins=20, orientation="horizontal", color="C3", alpha=0.7, density=True)
cond.hist(z, bins=40, orientation="horizontal", histtype="step", color="C0", density=True)
cond.set_title("hoy dado ayer ≈ 15 °C (rojo)\nvs. marginal (azul)", fontsize=9)
for a in (arriba, lado, cond):
    a.axis("off")
fig.savefig(AQUI / "conjunta.png", facecolor="white", bbox_inches="tight")
plt.close(fig)

# 6. Covarianza y correlación (simulado) ------------------------------------------------------
fig, ax = plt.subplots(1, 4, figsize=(11, 3))
u = rng.normal(size=600)
for a, r in zip(ax[:3], [0.9, 0.0, -0.6]):
    v = r * u + np.sqrt(1 - r**2) * rng.normal(size=600)
    a.scatter(u, v, s=4, alpha=0.5, color="C0")
    a.set_title(f"Corr = {r:+.1f}")
ax[3].scatter(u, u**2, s=4, alpha=0.5, color="C3")
ax[3].set_title(r"$Y = X^2$: Corr ≈ 0, dependientes")
for a in ax:
    a.set_xticks([])
    a.set_yticks([])
guarda(fig, "correlacion.png")

# 7. Normal bivariada y su condicional --------------------------------------------------------
r = 0.8
g1 = rng.normal(size=4000)
g2 = r * g1 + np.sqrt(1 - r**2) * rng.normal(size=4000)
fig, ax = plt.subplots(1, 2, figsize=(9.5, 4), sharey=True, gridspec_kw={"width_ratios": [1.4, 1]})
ax[0].scatter(g1, g2, s=3, alpha=0.25, color=GRIS)
ax[0].plot([-3, 3], [-3 * r, 3 * r], color="C3", lw=2, label=r"media condicional $\mu_2 + \frac{\Sigma_{21}}{\Sigma_{11}}(y_1 - \mu_1)$")
ax[0].axvline(1.5, color="C3", ls=":")
ax[0].set_xlabel("$Y_1$ (pasado)")
ax[0].set_ylabel("$Y_2$ (futuro)")
ax[0].legend(frameon=False, loc="upper left", fontsize=8.5)
malla = np.linspace(-4, 4, 300)
normal = lambda m, s: np.exp(-0.5 * ((malla - m) / s) ** 2) / (s * np.sqrt(2 * np.pi))
ax[1].plot(normal(0, 1), malla, color="C0", label="marginal de $Y_2$")
ax[1].plot(normal(r * 1.5, np.sqrt(1 - r**2)), malla, color="C3", label="$Y_2$ dado $Y_1 = 1.5$")
ax[1].legend(frameon=False, fontsize=8.5)
ax[1].set_xlabel("densidad")
guarda(fig, "normal_condicional.png")

# 8. Esperanza condicional estimada: E[Y_t | Y_{t-1}] en la temperatura de Melbourne ------
por_bin = (
    pares.with_columns(pl.col("ayer").round(0).alias("bin"))
    .group_by("bin")
    .agg(
        pl.len().alias("n"),
        pl.col("hoy").mean().alias("media"),
        pl.col("hoy").quantile(0.1).alias("q10"),
        pl.col("hoy").quantile(0.9).alias("q90"),
    )
    .filter(pl.col("n") >= 30)
    .sort("bin")
)
fig, ax = plt.subplots(figsize=(7, 4.6))
ax.scatter(x, z, s=3, alpha=0.25, color=GRIS, label="pares $(y_{t-1}, y_t)$")
ax.plot(por_bin["bin"], por_bin["media"], color="C0", lw=2.5, label=r"media condicional $\approx \mathbb{E}[Y_t \mid Y_{t-1}=x]$")
ax.fill_between(por_bin["bin"], por_bin["q10"], por_bin["q90"], color="C0", alpha=0.18, label="cuantiles condicionales 10 % y 90 %")
ax.axhline(z.mean(), color="C3", ls="--", label=r"media marginal $\mathbb{E}[Y_t]$")
ax.set_xlabel("temperatura mínima ayer, $y_{t-1}$ (°C)")
ax.set_ylabel("temperatura mínima hoy, $y_t$ (°C)")
ax.legend(loc="upper left", fontsize=8.5, frameon=False)
guarda(fig, "condicional.png")

# 9. Cuantiles y la pérdida asimétrica que minimizan ------------------------------------------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
orden = np.sort(z)
ax[0].step(orden, np.arange(1, len(orden) + 1) / len(orden), color="C0", where="post")
for tau, c in [(0.1, "C2"), (0.5, "C3"), (0.9, "C4")]:
    q = np.quantile(z, tau)
    ax[0].plot([orden[0], q, q], [tau, tau, 0], color=c, ls="--", lw=1)
    ax[0].text(q, tau + 0.03, f"$q_{{{tau}}}$ = {q:.1f} °C", color=c, fontsize=9)
ax[0].set_xlabel("temperatura mínima (°C)")
ax[0].set_ylabel("$F(y)$")
ax[0].set_title("Función de distribución empírica")
uu = np.linspace(-2, 2, 200)
for tau, c in [(0.1, "C2"), (0.5, "C3"), (0.9, "C4")]:
    ax[1].plot(uu, np.where(uu >= 0, tau * uu, (tau - 1) * uu), color=c, label=f"τ = {tau}")
ax[1].set_xlabel("$u = y - q$  (positivo: te quedaste corto)")
ax[1].set_title(r"Pérdida $\rho_\tau(u)$")
ax[1].legend(frameon=False)
guarda(fig, "cuantiles.png")

# 10. Varianza de la media con y sin dependencia (simulado) -----------------------------------
T, M, phi = 100, 4000, 0.8
iid = rng.normal(size=(M, T))
dep = np.empty_like(iid)
dep[:, 0] = iid[:, 0]
for k in range(1, T):  # varianza marginal 1 en ambos casos
    dep[:, k] = phi * dep[:, k - 1] + np.sqrt(1 - phi**2) * iid[:, k]
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6), gridspec_kw={"width_ratios": [1.4, 1]})
ax[0].plot(iid[0], color="C0", lw=0.8, label="independientes")
ax[0].plot(dep[1] + 5, color="C3", lw=0.8, label="dependientes (desplazada +5)")
ax[0].legend(frameon=False, fontsize=8.5, loc="upper left")
ax[0].set_title("Misma media 0 y varianza 1 en cada t")
ax[1].hist(iid.mean(axis=1), bins=50, color="C0", alpha=0.6, density=True, label="independientes")
ax[1].hist(dep.mean(axis=1), bins=50, color="C3", alpha=0.6, density=True, label="dependientes")
ax[1].set_title(f"Distribución de $\\bar Y$ con T = {T}")
ax[1].legend(frameon=False, fontsize=8.5)
guarda(fig, "promedio.png")

# 11. El panel: la tabla larga junto a la gráfica ---------------------------------------------
fig, ax = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1, 1.6]})
tabla = ax[0]
tabla.axis("off")
filas = [("unique_id", "ds", "y", "k")]
for p in sorted(PAISES):
    g = panel.filter(pl.col("unique_id") == p)
    for fila in g.head(2).iter_rows():
        filas.append((fila[0], str(fila[1]), f"{fila[2]:.3f}", COLOR[p]))
    filas.append(("...", "...", "...", COLOR[p]))
for i, (a, b, c, col) in enumerate(filas):
    peso = "bold" if i == 0 else "normal"
    yy = 0.95 - 0.95 * i / len(filas)
    for xx, txt in [(0.0, a), (0.42, b), (0.85, c)]:
        tabla.text(xx, yy, txt, color=col, family="monospace", fontsize=9.5, weight=peso, transform=tabla.transAxes)
tabla.set_title(f"Formato largo: {panel.height} filas, 3 columnas", fontsize=10)
for p in sorted(PAISES):
    g = panel.filter(pl.col("unique_id") == p)
    ax[1].plot(g["ds"], g["y"], color=COLOR[p], label=p)
ax[1].set_ylabel("t de CO₂ per cápita")
ax[1].set_title("Cada unique_id es una serie: mismo color en la tabla y en la gráfica", fontsize=10)
ax[1].legend(frameon=False, ncols=5, loc="upper center", bbox_to_anchor=(0.5, -0.08), fontsize=9)
guarda(fig, "panel.png")
