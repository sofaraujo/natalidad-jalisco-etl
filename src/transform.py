"""
Capa de TRANSFORMACIÓN: limpieza y reestructuración a formato tidy (largo).

El formato tidy (una fila por municipio-año) es más fácil de analizar, graficar
y cargar a una base de datos o herramienta de BI que la tabla ancha original
(municipios × años).
"""
import pandas as pd


def clean(df_long: pd.DataFrame) -> pd.DataFrame:
    """Valida tipos, ordena y elimina filas inválidas del DataFrame tidy."""
    df = df_long.copy()
    df["anio"] = pd.to_numeric(df["anio"], errors="coerce").astype("Int64")
    df["nacimientos"] = pd.to_numeric(df["nacimientos"], errors="coerce")
    df = df.dropna(subset=["municipio", "anio", "nacimientos"])
    df = df.sort_values(["municipio", "anio"]).reset_index(drop=True)
    return df


def from_wide_excel(path: str) -> pd.DataFrame:
    """
    Convierte la tabla ANCHA (municipios × años) al formato tidy.

    Útil para reconstruir el dataset a partir del Excel histórico sin volver a
    consultar la API. La primera columna debe ser 'Municipio' y el resto, años.

    Returns:
        DataFrame con columnas ['municipio', 'anio', 'nacimientos'].
    """
    df_wide = pd.read_excel(path)
    year_cols = [c for c in df_wide.columns if c != "Municipio"]
    df_long = df_wide.melt(
        id_vars="Municipio",
        value_vars=year_cols,
        var_name="anio",
        value_name="nacimientos",
    ).rename(columns={"Municipio": "municipio"})
    df_long["municipio"] = df_long["municipio"].astype(str)
    return clean(df_long)
