# practica_puntos_histogramas.py - Practica guiada 4b-bis
# Ejecuta desde la raiz del repositorio:
#   python scripts/practica_puntos_histogramas.py

from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd


AZUL = "#205080"
ORO = "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    ventas = pd.read_csv("data/ventas_express.csv", encoding="utf-8")
    print("=== Forma y tipos ===")
    print(ventas.shape)
    print(ventas.dtypes)
    print("=== Primeras filas ===")
    print(ventas.head())

    resumen_tienda = (ventas.groupby("tienda")["ventas"]
                      .agg(["count", "mean", "median", "std", "min", "max"])
                      .sort_values(by="median", ascending=False).round(1))
    print("=== Resumen por tienda ===")
    print(resumen_tienda)

    print("\n=== Resumen por tipo de dia ===")
    resumen_tipo_dia = (
        ventas.groupby("tipo_dia", sort=False)["ventas"]
        .agg(["count", "mean", "median", "std", "min", "max"])
        .round(1)
    )
    print(resumen_tipo_dia)

    print("\n=== Verificacion ===")
    print("Registros totales:", len(ventas))
    print("Dias por tienda:")
    print(ventas.groupby("tienda").size())
    print("Dias por tipo:")
    print(ventas.groupby("tipo_dia").size())
    print("Valores faltantes:", int(ventas.isna().sum().sum()))

    assert len(ventas) == 120
    assert ventas.groupby("tienda").size().eq(30).all()
    assert ventas.groupby("tipo_dia").size().to_dict() == {
        "Laborable": 80,
        "Fin de semana": 40,
    }
    assert ventas.isna().sum().sum() == 0

    orden = (
        ventas.groupby("tienda")["ventas"]
        .median()
        .sort_values(ascending=False)
        .index.tolist()
    )
    posicion = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)

    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=30,
        color=AZUL,
        alpha=0.65,
        edgecolor="white",
        linewidth=0.4,
    )
    for tienda in orden:
        i = posicion[tienda]
        mediana = ventas.loc[ventas["tienda"] == tienda, "ventas"].median()
        ax.hlines(mediana, i - 0.22, i + 0.22, color=ORO,
                  linewidth=2.5, zorder=3)

    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(handles=[Line2D([0], [0], color=ORO, lw=2.5,
                              label="Mediana")], loc="upper right")
    ax.grid(axis="y", alpha=0.2)
    guardar(fig, "puntos_ventas_tienda")

    colores = ventas["tipo_dia"].map({
        "Laborable": AZUL,
        "Fin de semana": ORO,
    })
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=30,
        c=colores,
        alpha=0.65,
        edgecolor="white",
        linewidth=0.4,
    )
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda y tipo de dia")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(
        handles=[
            Line2D([0], [0], marker="o", color="none", markerfacecolor=AZUL,
                   markeredgecolor="none", markersize=7, label="Laborable"),
            Line2D([0], [0], marker="o", color="none", markerfacecolor=ORO,
                   markeredgecolor="none", markersize=7, label="Fin de semana"),
        ],
        title="Tipo de dia",
        loc="upper right",
    )
    ax.grid(axis="y", alpha=0.2)
    guardar(fig, "puntos_ventas_tipo_dia")

    valores = ventas["ventas"]
    limites = (float(valores.min()), float(valores.max()))
    media = float(valores.mean())
    mediana = float(valores.median())

    for bins in (10, 20, 40):
        fig, ax = plt.subplots(figsize=(7, 4.2))
        ax.hist(valores, bins=bins, range=limites, color=AZUL,
                edgecolor="white")
        ax.set_title(f"Distribucion de ventas diarias ({bins} intervalos)")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_ylabel("Dias")
        ax.set_xlim(0, 4000)
        ax.grid(axis="y", alpha=0.2)
        guardar(fig, f"hist_bins{bins}")

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.hist(valores, bins=20, range=limites, color=AZUL,
            edgecolor="white")
    ax.axvline(media, color=ORO, linewidth=2,
               label=f"Media: {media:.0f} USD")
    ax.axvline(mediana, color=ORO, linewidth=2, linestyle="--",
               label=f"Mediana: {mediana:.0f} USD")
    ax.set_title("Ventas diarias; 20 intervalos elegidos")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Dias")
    ax.set_xlim(0, 4000)
    ax.legend(title="Linea central")
    ax.grid(axis="y", alpha=0.2)
    guardar(fig, "hist_bins20")

    medianas_tipo = (
        ventas.groupby("tipo_dia")["ventas"]
        .median()
        .to_dict()
    )
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4),
                             sharex=True, sharey=True)
    for ax, tipo in zip(axes, ("Laborable", "Fin de semana")):
        datos = ventas.loc[ventas["tipo_dia"] == tipo, "ventas"]
        color = AZUL if tipo == "Laborable" else ORO
        ax.hist(datos, bins=20, range=limites, color=color,
                edgecolor="white")
        ax.axvline(medianas_tipo[tipo], color="black",
                   linewidth=1.8, linestyle="--",
                   label=f"Mediana: {medianas_tipo[tipo]:.0f}")
        ax.set_title(f"{tipo} (n={len(datos)})")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_xlim(0, 4000)
        ax.set_ylim(0, 30)
        ax.legend(loc="upper right")
        ax.grid(axis="y", alpha=0.2)
    axes[0].set_ylabel("Dias")
    fig.suptitle("Distribucion de ventas por tipo de dia")
    guardar(fig, "hist_por_tipo_dia")

    print("\n=== Conteos por bin ===")
    for bins in (10, 20, 40):
        conteos, bordes = np.histogram(
            valores.to_numpy(), bins=bins, range=limites
        )
        print(f"\n{bins} bins:")
        print(conteos)

    print("\n=== Tres valores mas bajos ===")
    print(
        ventas.nsmallest(3, "ventas")[
            ["fecha", "dia_semana", "tienda", "tipo_dia", "ventas"]
        ].to_string(index=False)
    )
    print("\n=== Tres valores mas altos ===")
    print(
        ventas.nlargest(3, "ventas")[
            ["fecha", "dia_semana", "tienda", "tipo_dia", "ventas"]
        ].to_string(index=False)
    )
    print("\n=== Laborable mas alto ===")
    print(
        ventas.loc[ventas["tipo_dia"] == "Laborable"]
        .nlargest(1, "ventas")[
            ["fecha", "dia_semana", "tienda", "tipo_dia", "ventas"]
        ].to_string(index=False)
    )

    graficos = sorted(SALIDA.glob("*.png"))
    print(f"\nSe encontraron {len(graficos)} graficos en {SALIDA}/:")
    for grafico in graficos:
        print("-", grafico.name)
    print("\nListo: revisa los graficos en figuras/")


if __name__ == "__main__":
    main()
