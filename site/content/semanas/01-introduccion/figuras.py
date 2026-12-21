# /// script
# requires-python = ">=3.13"
# dependencies = ["polars", "matplotlib"]
# ///
"""Figuras de la semana 1. Desde la raíz del repo:

    uv run --with polars --with matplotlib site/content/semanas/01-introduccion/figuras.py

Los datos se descargan de commits fijos para que las figuras sean reproducibles.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import polars as pl

AQUI = Path(__file__).parent
BROWNLEE = "https://raw.githubusercontent.com/jbrownlee/Datasets/d20fcb6402ae34e653d4513b00f39257bb37ed7f"
OWID = "https://raw.githubusercontent.com/owid/co2-data/7c2082bcb5a4d340aa8b32a3374c68743848e2b0/owid-co2-data.csv"
PAISES = ["Mexico", "Brazil", "Argentina", "Chile", "Colombia"]

plt.rcParams.update({"figure.dpi": 150, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})


def guarda(fig, nombre):
    fig.tight_layout()
    fig.savefig(AQUI / nombre, facecolor="white")
    plt.close(fig)


# Datos ---------------------------------------------------------------------------------
pasajeros = pl.read_csv(f"{BROWNLEE}/airline-passengers.csv").with_columns(
    pl.col("Month").str.to_date("%Y-%m")
)
temperatura = pl.read_csv(f"{BROWNLEE}/daily-min-temperatures.csv").with_columns(
    pl.col("Date").str.to_date()
)
manchas = pl.read_csv(f"{BROWNLEE}/monthly-sunspots.csv").with_columns(
    pl.col("Month").str.to_date("%Y-%m")
)

# Formato panel: una fila por (serie, fecha). Es el mismo código que aparece en las notas.
panel = (
    pl.read_csv(OWID, columns=["country", "year", "co2_per_capita"], schema_overrides={"co2_per_capita": pl.Float64})
    .filter(pl.col("country").is_in(PAISES), pl.col("year") >= 1950)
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

# 1. Cuatro series reales -------------------------------------------------------------------
fig, ax = plt.subplots(2, 2, figsize=(10, 5.6))
ax[0, 0].plot(pasajeros["Month"], pasajeros["Passengers"], color="C0")
ax[0, 0].set_title("Pasajeros aéreos internacionales (miles, mensual)")
t90 = temperatura.filter(pl.col("Date").dt.year() >= 1988)
ax[0, 1].plot(t90["Date"], t90["Temp"], color="C1", lw=0.6)
ax[0, 1].set_title("Temperatura mínima en Melbourne (°C, diaria)")
ax[0, 1].xaxis.set_major_locator(mdates.YearLocator())
ax[0, 1].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax[1, 0].plot(manchas["Month"], manchas["Sunspots"], color="C2", lw=0.5)
ax[1, 0].set_title("Manchas solares (mensual)")
mx = panel.filter(pl.col("unique_id") == "Mexico")
ax[1, 1].plot(mx["ds"], mx["y"], color="C3")
ax[1, 1].set_title("CO₂ per cápita en México (t, anual)")
guarda(fig, "ejemplos.png")

# 2. Esperanza condicional estimada: E[Y_t | Y_{t-1}] en la temperatura de Melbourne ------
pares = temperatura.select(
    pl.col("Temp").shift(1).alias("ayer"), pl.col("Temp").alias("hoy")
).drop_nulls()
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
ax.scatter(pares["ayer"], pares["hoy"], s=3, alpha=0.25, color="gray", label="pares $(y_{t-1}, y_t)$")
ax.plot(por_bin["bin"], por_bin["media"], color="C0", lw=2.5, label=r"media condicional $\approx \mathbb{E}[Y_t \mid Y_{t-1}=x]$")
ax.fill_between(por_bin["bin"], por_bin["q10"], por_bin["q90"], color="C0", alpha=0.18, label="cuantiles condicionales 10 % y 90 %")
ax.axhline(pares["hoy"].mean(), color="C3", ls="--", label=r"media marginal $\mathbb{E}[Y_t]$")
ax.set_xlabel("temperatura mínima ayer, $y_{t-1}$ (°C)")
ax.set_ylabel("temperatura mínima hoy, $y_t$ (°C)")
ax.legend(loc="upper left", fontsize=8.5, frameon=False)
guarda(fig, "condicional.png")

# 3. El panel completo ---------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4.2))
for nombre, g in panel.group_by("unique_id", maintain_order=True):
    ax.plot(g["ds"], g["y"], label=nombre[0])
ax.set_ylabel("t de CO₂ per cápita")
ax.set_title("Un panel: cinco series con las mismas columnas unique_id, ds, y")
ax.legend(frameon=False, ncols=5, loc="upper center", bbox_to_anchor=(0.5, -0.08))
guarda(fig, "panel.png")
