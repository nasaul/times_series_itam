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
# Tendencia: población de México y su tasa de crecimiento anual.
pob = (
    owid.filter(pl.col("country") == "Mexico", pl.col("year") >= 1950)
    .drop_nulls("population")
    .with_columns((100 * pl.col("population").pct_change()).alias("tasa"))
)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].plot(pob["year"], pob["population"] / 1e6, color="C0", lw=2)
ax[0].set_title("Población de México (millones)")
ax[1].plot(pob["year"], pob["tasa"], color="C0", lw=2)
ax[1].set_ylim(0, None)
ax[1].set_title("Crecimiento anual (%): máximo en los 60, luego cae")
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

# 3. Split aleatorio vs. split temporal con el mismo modelo -----------------------------------
# Modelo genérico: promedio de los k meses de entrenamiento más cercanos en el tiempo; k se
# elige en calibración y la prueba usa entrenamiento + calibración como vecinos.
fechas, y = pasajeros["Month"].to_numpy(), pasajeros["Passengers"].to_numpy()
n, idx = len(y), np.arange(len(y))
CONJ = [("entrenamiento", "C0"), ("calibración", "C1"), ("prueba", "C2")]


def vecinos(conocidos, objetivo, k):
    dist = np.abs(objetivo[:, None] - conocidos[None, :])
    cerca = np.argsort(dist, axis=1, kind="stable")[:, :k]
    return y[conocidos][cerca].mean(axis=1)


def evalua(etiqueta):
    ent, cal, pru = (idx[etiqueta == k] for k in range(3))
    mae_k = {k: np.abs(vecinos(ent, cal, k) - y[cal]).mean() for k in range(1, 7)}
    k = min(mae_k, key=mae_k.get)
    pred = vecinos(np.concatenate([ent, cal]), pru, k)
    return pru, pred, k, np.abs(pred - y[pru]).mean()


azar = np.random.default_rng(1).permutation(np.repeat([0, 1, 2], [86, 29, 29]))
tiempo = np.repeat([0, 1, 2], [86, 29, 29])
resultados = {"aleatorio": evalua(azar), "temporal": evalua(tiempo)}
print({k: (v[2], round(v[3], 1)) for k, v in resultados.items()})

for nombre, etiqueta in [("aleatorio", azar), ("temporal", tiempo)]:
    pru, pred, k, mae = resultados[nombre]
    fig, ax = plt.subplots(figsize=(9, 3.9))
    ax.plot(fechas, y, color=GRIS, lw=0.8, zorder=1)
    for j, (et, c) in enumerate(CONJ):
        ax.scatter(fechas[etiqueta == j], y[etiqueta == j], s=14, color=c, label=et, zorder=2)
    ax.scatter(fechas[pru], pred, marker="x", s=30, color="k", label=f"pronóstico (promedio de {k} vecinos)", zorder=3)
    ax.set_title(f"Split {nombre}: error absoluto medio en prueba = {mae:.1f} miles de pasajeros", fontsize=10)
    ax.legend(frameon=False, ncols=4, loc="upper left", fontsize=8.5)
    guarda(fig, f"split_{nombre}.png")

fig, ax = plt.subplots(figsize=(5, 3.4))
maes = [resultados["aleatorio"][3], resultados["temporal"][3]]
ax.bar(["split aleatorio\n(lo que reportaríamos)", "split temporal\n(lo que pasaría al pronosticar)"], maes, color=["C1", "C3"])
for j, v in enumerate(maes):
    ax.text(j, v + 1, f"{v:.1f}", ha="center")
ax.set_ylabel("error absoluto medio en prueba")
ax.set_title(f"Mismo modelo, mismos datos: {maes[1] / maes[0]:.1f}× más error", fontsize=10)
guarda(fig, "split_comparacion.png")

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


# ===========================================================================================
# Profundizaciones (al final de cada tema en notas y diapositivas)
# ===========================================================================================

# E1. Más información, menor error: condicionar en ayer, en el mes o en ambos.
d = (
    temperatura.with_columns(
        pl.col("Temp").shift(1).round(0).alias("ayer"),
        pl.col("Date").dt.month().alias("mes"),
    )
    .drop_nulls()
)
errores = {"ninguna\n(media marginal)": ((d["Temp"] - d["Temp"].mean()) ** 2).mean()}
for nombre, llaves in [("mes", ["mes"]), ("ayer", ["ayer"]), ("ayer y mes", ["ayer", "mes"])]:
    m = d.with_columns(pl.col("Temp").mean().over(llaves).alias("m"))
    errores[nombre] = ((m["Temp"] - m["m"]) ** 2).mean()
print({k.split("\n")[0]: round(v, 2) for k, v in errores.items()})
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), gridspec_kw={"width_ratios": [1, 1.3]})
ax[0].bar(list(errores), list(errores.values()), color=["C3", "C1", "C0", "C4"])
for k, (n_, v) in enumerate(errores.items()):
    ax[0].text(k, v + 0.2, f"{v:.1f}", ha="center")
ax[0].set_ylabel("error cuadrático medio (°C²)")
ax[0].set_title("¿En qué condicionamos?")
ax[0].tick_params(axis="x", labelsize=8.5)
for mes, c, nombre in [(1, "C3", "enero"), (7, "C0", "julio")]:
    g = (
        d.filter(pl.col("mes") == mes)
        .group_by("ayer")
        .agg(pl.len().alias("n"), pl.col("Temp").mean().alias("m"))
        .filter(pl.col("n") >= 8)
        .sort("ayer")
    )
    ax[1].plot(g["ayer"], g["m"], "o-", color=c, ms=3, label=f"{nombre}")
ax[1].set_xlabel("ayer, $y_{t-1}$ (°C)")
ax[1].set_ylabel(r"$\hat{\mathbb{E}}[Y_t \mid Y_{t-1}, \mathrm{mes}]$")
ax[1].set_title("Con el mismo ayer, el mes cambia el pronóstico")
ax[1].legend(frameon=False)
guarda(fig, "informacion.png")

# E2. Cuantiles por mes: la distribución cambia a lo largo del año.
porm = (
    temperatura.group_by(pl.col("Date").dt.month().alias("mes"))
    .agg([pl.col("Temp").quantile(q).alias(f"q{int(q * 100)}") for q in (0.1, 0.25, 0.5, 0.75, 0.9)] + [pl.col("Temp").mean().alias("media")])
    .sort("mes")
)
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.fill_between(porm["mes"], porm["q10"], porm["q90"], color="C0", alpha=0.18, label="entre $q_{0.1}$ y $q_{0.9}$")
ax.fill_between(porm["mes"], porm["q25"], porm["q75"], color="C0", alpha=0.35, label="entre $q_{0.25}$ y $q_{0.75}$")
ax.plot(porm["mes"], porm["q50"], color="C0", lw=2, label="mediana")
ax.plot(porm["mes"], porm["media"], color="C3", ls="--", label="media")
ax.set_xticks(range(1, 13), list("EFMAMJJASOND"))
ax.set_ylabel("temperatura mínima (°C)")
ax.set_title("Cuantiles de la temperatura mínima por mes")
ax.legend(frameon=False, fontsize=8.5, ncols=2)
guarda(fig, "cuantiles_mes.png")

# E3. Verificación numérica: el promedio de cada pérdida se minimiza en su estadístico.
malla_q = np.linspace(0, 25, 501)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
for tau, c in [(0.1, "C2"), (0.5, "C3"), (0.9, "C4")]:
    perdida = [np.mean(np.where(z - q >= 0, tau * (z - q), (tau - 1) * (z - q))) for q in malla_q]
    ax[0].plot(malla_q, perdida, color=c, label=f"τ = {tau}")
    ax[0].axvline(np.quantile(z, tau), color=c, ls=":", lw=1)
ax[0].set_xlabel("pronóstico constante q (°C)")
ax[0].set_title(r"$\frac{1}{n}\sum_i \rho_\tau(y_i - q)$; punteado: cuantil empírico")
ax[0].legend(frameon=False)
ax[1].plot(malla_q, [np.mean((z - q) ** 2) for q in malla_q], color="C0", label="cuadrática")
ax[1].axvline(z.mean(), color="C0", ls=":", lw=1)
ax[1].plot(malla_q, [np.mean(np.abs(z - q)) * 8 for q in malla_q], color="C3", label="absoluta (×8)")
ax[1].axvline(np.median(z), color="C3", ls=":", lw=1)
ax[1].set_xlabel("pronóstico constante q (°C)")
ax[1].set_title("Media y mediana (punteado) minimizan su pérdida")
ax[1].legend(frameon=False)
guarda(fig, "perdidas.png")

# E4. Componentes que interactúan: la amplitud estacional crece con el nivel.
p = pasajeros.with_columns(pl.col("Month").dt.year().alias("anio"), pl.col("Month").dt.month().alias("mes"))
cmap = plt.get_cmap("viridis")
anios_p = sorted(p["anio"].unique())
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
for k, a in enumerate(anios_p):
    g = p.filter(pl.col("anio") == a)
    ax[0].plot(g["mes"], g["Passengers"], color=cmap(k / (len(anios_p) - 1)), lw=1.2)
ax[0].set_xticks(range(1, 13), list("EFMAMJJASOND"))
ax[0].set_title("Pasajeros por mes; color: año (1949 → 1960)")
rango = p.group_by("anio").agg((pl.col("Passengers").max() - pl.col("Passengers").min()).alias("r"), pl.col("Passengers").mean().alias("nivel")).sort("anio")
ax[1].scatter(rango["nivel"], rango["r"], c=range(len(rango)), cmap="viridis")
ax[1].set_xlabel("nivel: promedio del año")
ax[1].set_ylabel("amplitud: máx − mín del año")
ax[1].set_title("La amplitud estacional crece con el nivel")
guarda(fig, "interaccion.png")

# E5. Huecos reales: la serie de Melbourne no tiene el 31 de diciembre de 1984 ni de 1988.
completas = pl.DataFrame({"Date": pl.date_range(temperatura["Date"].min(), temperatura["Date"].max(), "1d", eager=True)})
faltan = completas.join(temperatura, on="Date", how="anti")
print(faltan)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
for a, f in zip(ax, faltan["Date"]):
    v = completas.join(temperatura, on="Date", how="left").filter(
        (pl.col("Date") - f).dt.total_days().abs() <= 6
    )
    a.plot(v["Date"], v["Temp"], "o-", color="C1")
    a.axvline(f, color="C3", ls="--")
    a.text(f, v["Temp"].max(), f"  falta {f}", color="C3", fontsize=9)
    a.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    a.xaxis.set_major_formatter(mdates.DateFormatter("%d-%b"))
    a.set_ylabel("°C")
fig.suptitle(f"{temperatura.height} filas para {completas.height} días: dos fechas no existen en el archivo", fontsize=10)
guarda(fig, "huecos.png")

# E6. Ancho vs. largo: la misma información en dos formas.
chico = panel.filter(pl.col("unique_id").is_in(["Chile", "Mexico"]), pl.col("ds").dt.year().is_in([2021, 2022, 2023]))
ancho = chico.pivot(on="unique_id", index="ds", values="y")
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
for a in ax:
    a.axis("off")
ax[0].set_title("Ancho: una columna por serie", fontsize=10)
filas_a = [("ds", "Chile", "Mexico")] + [(str(r[0]), f"{r[1]:.3f}", f"{r[2]:.3f}") for r in ancho.iter_rows()]
for i, fila in enumerate(filas_a):
    for j, (xx, txt) in enumerate(zip([0.05, 0.45, 0.72], fila)):
        col = "k" if i == 0 or j == 0 else COLOR[filas_a[0][j]]
        ax[0].text(xx, 0.85 - 0.15 * i, txt, color=col, family="monospace", fontsize=10, weight="bold" if i == 0 else "normal", transform=ax[0].transAxes)
ax[1].set_title("Largo: una fila por (serie, fecha)", fontsize=10)
filas_l = [("unique_id", "ds", "y", "k")] + [(r[0], str(r[1]), f"{r[2]:.3f}", COLOR[r[0]]) for r in chico.iter_rows()]
for i, (a_, b_, c_, col) in enumerate(filas_l):
    for xx, txt in zip([0.15, 0.48, 0.8], (a_, b_, c_)):
        ax[1].text(xx, 0.9 - 0.12 * i, txt, color=col, family="monospace", fontsize=10, weight="bold" if i == 0 else "normal", transform=ax[1].transAxes)
fig.text(0.505, 0.45, "unpivot →\n← pivot", ha="center", fontsize=11)
guarda(fig, "ancho_largo.png")


# ===========================================================================================
# Dependencia, estacionariedad y ergodicidad (cada figura con su propia semilla)
# ===========================================================================================


def media_por_bin(x, y, bins):
    idx = np.digitize(x, bins)
    centros = [(bins[i - 1] + bins[i]) / 2 for i in range(1, len(bins)) if np.sum(idx == i) >= 30]
    medias = [y[idx == i].mean() for i in range(1, len(bins)) if np.sum(idx == i) >= 30]
    return np.array(centros), np.array(medias)


# D1. Tres grados de dependencia entre dos variables.
g = np.random.default_rng(11)
xv = g.normal(size=3000)
casos = [
    ("independientes", g.normal(size=3000)),
    ("media independiente,\nno independientes", g.normal(size=3000) * (0.3 + np.abs(xv))),
    ("no correlacionadas,\nsin media independiente", xv**2 - 1 + 0.3 * g.normal(size=3000)),
]
fig, ax = plt.subplots(1, 3, figsize=(11, 3.6), sharex=True)
bins = np.linspace(-3, 3, 25)
for a, (titulo, yv) in zip(ax, casos):
    a.scatter(xv, yv, s=3, alpha=0.25, color=GRIS)
    cx, cm = media_por_bin(xv, yv, bins)
    a.plot(cx, cm, color="C0", lw=2.2, label=r"$\hat{\mathbb{E}}[Y \mid X = x]$")
    a.set_title(f"{titulo}\nCorr = {np.corrcoef(xv, yv)[0, 1]:+.2f}", fontsize=9.5)
    a.set_xlabel("X")
ax[0].legend(frameon=False, fontsize=8.5, loc="upper left")
guarda(fig, "dependencia_variables.png")

# D2. Proyección lineal vs. esperanza condicional.
g = np.random.default_rng(12)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
for a, (titulo, xs, ys, curva) in zip(ax, [
    ("Normal bivariada: coinciden", *(lambda u: (u, 0.8 * u + 0.6 * g.normal(size=2000), 0.8 * np.linspace(-3, 3, 50)))(g.normal(size=2000))),
    ("$Y = X^2 + \\varepsilon$: no coinciden", *(lambda u: (u, u**2 + 0.5 * g.normal(size=2000), np.linspace(-3, 3, 50) ** 2))(g.normal(size=2000))),
]):
    a.scatter(xs, ys, s=3, alpha=0.25, color=GRIS)
    b1 = np.cov(xs, ys)[0, 1] / np.var(xs, ddof=1)
    b0 = ys.mean() - b1 * xs.mean()
    mal = np.linspace(-3, 3, 50)
    a.plot(mal, curva, color="C0", lw=2.2, label=r"$\mathbb{E}[Y \mid X]$")
    a.plot(mal, b0 + b1 * mal, color="C3", lw=2.2, ls="--", label=r"proyección lineal $\beta_0 + \beta_1 X$")
    a.set_title(titulo, fontsize=10)
    a.set_xlabel("X")
    a.legend(frameon=False, fontsize=8.5, loc="upper left")
guarda(fig, "proyeccion.png")

# D3. Jensen condicional y Cov(Y, X) = Cov(E[Y|X], X) con la temperatura de Melbourne.
xb = np.round(x)
cx = np.array(sorted(set(xb)))
cx = cx[[np.sum(xb == c) >= 30 for c in cx]]
m1 = np.array([z[xb == c].mean() for c in cx])
m2 = np.array([(z[xb == c] ** 2).mean() for c in cx])
mx_ = np.array([z[xb == c].mean() for c in xb[np.isin(xb, cx)]])
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].bar(cx, m2 - m1**2, color="C3", alpha=0.7, width=0.8)
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlabel("ayer (°C)")
ax[0].set_ylabel(r"$\mathbb{E}[Y^2 \mid X] - (\mathbb{E}[Y \mid X])^2$")
ax[0].set_title("Jensen condicional: la diferencia es Var(Y | X) ≥ 0", fontsize=10)
xs_ = x[np.isin(xb, cx)]
ys_ = z[np.isin(xb, cx)]
ax[1].scatter(xs_, ys_, s=3, alpha=0.2, color=GRIS, label="$Y$")
ax[1].scatter(xs_, mx_, s=6, color="C0", label=r"$\mathbb{E}[Y \mid X]$")
c1 = np.cov(xs_, ys_)[0, 1]
c2 = np.cov(xs_, mx_)[0, 1]
ax[1].set_title(f"Cov(Y, X) = {c1:.2f}   Cov(E[Y|X], X) = {c2:.2f}", fontsize=10)
ax[1].set_xlabel("ayer (°C)")
ax[1].legend(frameon=False, fontsize=8.5, loc="upper left")
guarda(fig, "jensen_cov.png")

# D4. i.i.d. = idénticamente distribuidas + independientes: los cuatro casos.
g = np.random.default_rng(13)
T4 = 200
e = g.normal(size=T4)
dep4 = np.empty(T4)
dep4[0] = e[0]
for k in range(1, T4):
    dep4[k] = 0.9 * dep4[k - 1] + np.sqrt(1 - 0.9**2) * e[k]
series4 = [
    ("i.i.d.", g.normal(size=T4)),
    ("idénticas, dependientes", dep4),
    ("independientes, no idénticas", g.normal(size=T4) * np.linspace(0.3, 3, T4)),
    ("ni idénticas ni independientes", np.cumsum(g.normal(size=T4)) / 3),
]
fig, ax = plt.subplots(2, 2, figsize=(10, 4.6), sharex=True)
for a, (titulo, s4), c in zip(ax.flat, series4, ["C0", "C2", "C1", "C3"]):
    a.plot(s4, color=c, lw=0.9)
    a.set_title(titulo, fontsize=10)
guarda(fig, "id_ind.png")

# D5. Estacionariedad: las distribuciones no dependen de t.
g = np.random.default_rng(14)
Te, Me, phi_e = 100, 400, 0.8
est = np.empty((Me, Te))
est[:, 0] = g.normal(size=Me)
for k in range(1, Te):
    est[:, k] = phi_e * est[:, k - 1] + np.sqrt(1 - phi_e**2) * g.normal(size=Me)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), gridspec_kw={"width_ratios": [1.6, 1]})
ax[0].plot(est[:60].T, color=GRIS, lw=0.5, alpha=0.4)
for tk, c in [(20, "C0"), (70, "C1")]:
    h, b = np.histogram(est[:, tk], bins=25, density=True)
    ax[0].plot(tk + 12 * h, (b[1:] + b[:-1]) / 2, color=c, lw=2)
    ax[0].axvline(tk, color=c, lw=1, ls=":")
ax[0].set_title("Misma distribución en t = 20 y en t = 70", fontsize=10)
ax[0].set_xlabel("t")
ax[1].scatter(est[:, 20], est[:, 25], s=6, alpha=0.5, color="C0", label="$(Y_{20}, Y_{25})$")
ax[1].scatter(est[:, 70], est[:, 75], s=6, alpha=0.5, color="C1", label="$(Y_{70}, Y_{75})$")
ax[1].set_title("Mismo par a distancia 5, en dos momentos", fontsize=10)
ax[1].legend(frameon=False, fontsize=8.5)
guarda(fig, "estacionaria.png")

# D6. Cauchy i.i.d.: estrictamente estacionaria, pero sin media.
g = np.random.default_rng(15)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
for a, gen, titulo in [
    (ax[0], g.normal, "Normal i.i.d.: el promedio se concentra al crecer T"),
    (ax[1], g.standard_cauchy, "Cauchy i.i.d.: el promedio no se concentra"),
]:
    for Tc, c in [(10, "C0"), (1000, "C3")]:
        prom = gen(size=(3000, Tc)).mean(axis=1)
        a.hist(np.clip(prom, -6, 6), bins=np.linspace(-6, 6, 81), density=True, histtype="step", lw=1.8, color=c, label=f"T = {Tc}")
    a.set_title(titulo, fontsize=10)
    a.set_xlabel(r"$\bar y_T$ en 3000 repeticiones")
    a.legend(frameon=False)
guarda(fig, "cauchy.png")

# D7. i.i.d. ⇒ diferencia de martingala ⇒ ruido blanco, con contraejemplos.
g = np.random.default_rng(16)
Tm = 2000
iid_m = g.normal(size=Tm)
mds = np.zeros(Tm)
for k in range(1, Tm):
    mds[k] = np.sqrt(0.2 + 0.8 * mds[k - 1] ** 2) * g.normal()
ep = g.normal(size=Tm)
rb = ep.copy()
rb[1::2] = (ep[0::2][: len(rb[1::2])] ** 2 - 1) / np.sqrt(2)
procs = [("i.i.d.", iid_m), ("diferencia de martingala,\nno i.i.d.", mds), ("ruido blanco,\nno diferencia de martingala", rb)]
fig, ax = plt.subplots(2, 3, figsize=(11, 5.4), gridspec_kw={"height_ratios": [1, 1.3]})
for j, (titulo, s7) in enumerate(procs):
    ax[0, j].plot(s7[:200], color=f"C{j}", lw=0.8)
    ax[0, j].set_title(titulo, fontsize=10)
    prev, cur = s7[:-1], s7[1:]
    if j == 2:
        prev, cur = s7[0:-1:2], s7[1::2]
    ax[1, j].scatter(prev, cur, s=3, alpha=0.3, color=GRIS)
    cxm, cmm = media_por_bin(prev, cur, np.linspace(-3, 3, 25))
    ax[1, j].plot(cxm, cmm, color=f"C{j}", lw=2.2)
    idx_b = np.digitize(prev, np.linspace(-3, 3, 13))
    bx = [(np.linspace(-3, 3, 13)[i - 1] + np.linspace(-3, 3, 13)[i]) / 2 for i in range(1, 13) if np.sum(idx_b == i) >= 30]
    q1 = [np.quantile(cur[idx_b == i], 0.1) for i in range(1, 13) if np.sum(idx_b == i) >= 30]
    q9 = [np.quantile(cur[idx_b == i], 0.9) for i in range(1, 13) if np.sum(idx_b == i) >= 30]
    ax[1, j].fill_between(bx, q1, q9, color=f"C{j}", alpha=0.15)
    ax[1, j].set_xlim(-3.5, 3.5)
    ax[1, j].set_ylim(-4, 6)
    ax[1, j].set_xlabel("$y_{t-1}$")
    ax[1, j].set_title(f"Corr$(Y_t, Y_{{t-1}})$ = {np.corrcoef(prev, cur)[0, 1]:+.2f}" + ("  (t par)" if j == 2 else ""), fontsize=9.5)
ax[1, 0].set_ylabel("$y_t$  (línea: media; banda: 10–90 %)")
guarda(fig, "jerarquia_procesos.png")

# D8. Ergodicidad: promedios temporales de varias realizaciones.
g = np.random.default_rng(17)
Tg, Mg = 400, 5
erg = np.empty((Mg, Tg))
erg[:, 0] = g.normal(size=Mg)
for k in range(1, Tg):
    erg[:, k] = 0.8 * erg[:, k - 1] + 0.6 * g.normal(size=Mg)
Zg = g.normal(size=Mg)
noerg = Zg[:, None] + 0.6 * g.normal(size=(Mg, Tg))
tg = np.arange(1, Tg + 1)
fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for a, datos, titulo in [
    (ax[0], erg, "Ergódico: todos los promedios llegan a $\\mathbb{E}[Y_t] = 0$"),
    (ax[1], noerg, "No ergódico ($Y_t = Z + \\varepsilon_t$): cada uno se queda en su $Z$"),
]:
    for k in range(Mg):
        a.plot(tg, datos[k], color=f"C{k}", lw=0.4, alpha=0.35)
        a.plot(tg, np.cumsum(datos[k]) / tg, color=f"C{k}", lw=2.2)
    a.axhline(0, color="k", ls="--", lw=1)
    a.set_title(titulo, fontsize=10)
    a.set_xlabel("t")
ax[0].set_ylabel("línea delgada: realización; gruesa: promedio $\\bar y_t$")
guarda(fig, "ergodicidad.png")
