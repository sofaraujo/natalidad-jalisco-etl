"""
Genera gráficas a partir del dataset tidy de natalidad.

Produce dos PNG en docs/:
  1. Tendencia del total de nacimientos en Jalisco (1994-2024).
  2. Top 15 municipios por nacimientos acumulados.
"""
import matplotlib

matplotlib.use("Agg")  # backend sin ventana, para guardar a archivo
import matplotlib.pyplot as plt
import pandas as pd

# Nombres verificados (el resto se etiqueta por clave para no inventar).
NAME_MAP = {"14039": "Guadalajara", "14120": "Zapopan"}


def _label(codigo: str) -> str:
    return f"{NAME_MAP[codigo]} ({codigo})" if codigo in NAME_MAP else codigo


def plot_state_trend(df: pd.DataFrame, out_path: str) -> None:
    """Total de nacimientos en el estado por año."""
    serie = df.groupby("anio")["nacimientos"].sum()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(serie.index, serie.values, marker="o", color="#b5179e", linewidth=2)
    ax.set_title("Nacimientos registrados en Jalisco por año (1994-2024)", fontsize=13)
    ax.set_xlabel("Año")
    ax.set_ylabel("Nacimientos")
    ax.grid(True, alpha=0.3)
    ax.ticklabel_format(style="plain", axis="y")
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)


def plot_top_municipios(df: pd.DataFrame, out_path: str, top_n: int = 15) -> None:
    """Top N municipios por nacimientos acumulados en todo el periodo."""
    totales = (
        df.groupby("municipio")["nacimientos"].sum().sort_values(ascending=True).tail(top_n)
    )
    labels = [_label(c) for c in totales.index]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(labels, totales.values, color="#4361ee")
    ax.set_title(f"Top {top_n} municipios de Jalisco por nacimientos (1994-2024)", fontsize=13)
    ax.set_xlabel("Nacimientos acumulados")
    ax.grid(True, axis="x", alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)


def generate_all(csv_path: str, trend_path: str, top_path: str) -> None:
    """Lee el CSV tidy y genera ambas gráficas."""
    df = pd.read_csv(csv_path, dtype={"municipio": str})
    plot_state_trend(df, trend_path)
    plot_top_municipios(df, top_path)
    print(f"Gráficas guardadas en {trend_path} y {top_path}")
