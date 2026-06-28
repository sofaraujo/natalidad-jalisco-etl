"""
Capa de EXTRACCIÓN: consume la API de indicadores del INEGI (BISE 2.0).

Recorre los 125 municipios de Jalisco (claves 14001…14125), obtiene la serie
histórica de nacimientos de cada uno y devuelve un único DataFrame en formato
tidy (una fila por municipio-año).
"""
import time

import pandas as pd
import requests

from . import config as cfg

REQUEST_TIMEOUT = 15
SLEEP_BETWEEN = 0.2  # cortesía con la API


def _build_url(codigo_geo: str) -> str:
    """Construye la URL del indicador para una clave geográfica dada."""
    return (
        f"{cfg.BASE_URL}/{cfg.INDICATOR}/es/{codigo_geo}/false/BISE/2.0/"
        f"{cfg.INEGI_TOKEN}?type=json"
    )


def fetch_municipio(codigo_geo: str) -> list[dict]:
    """
    Descarga las observaciones (año, valor) de un municipio.

    Returns:
        Lista de dicts con 'TIME_PERIOD' y 'OBS_VALUE'. Lista vacía si falla.
    """
    response = requests.get(_build_url(codigo_geo), timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    observations = response.json()["Series"][0]["OBSERVATIONS"]
    return [
        {"TIME_PERIOD": obs["TIME_PERIOD"], "OBS_VALUE": obs["OBS_VALUE"]}
        for obs in observations
    ]


def extract_all() -> pd.DataFrame:
    """
    Recorre los N municipios de la entidad y consolida en un DataFrame tidy.

    Returns:
        DataFrame con columnas ['municipio', 'anio', 'nacimientos'].
    """
    if not cfg.INEGI_TOKEN:
        raise RuntimeError(
            "Falta INEGI_TOKEN. Copia .env.example a .env y agrega tu token del INEGI."
        )

    records: list[dict] = []
    for i in range(1, cfg.N_MUNICIPIOS + 1):
        codigo_geo = f"{cfg.STATE_CODE}{i:03d}"
        try:
            for obs in fetch_municipio(codigo_geo):
                records.append(
                    {
                        "municipio": codigo_geo,
                        "anio": int(obs["TIME_PERIOD"]),
                        "nacimientos": pd.to_numeric(obs["OBS_VALUE"]),
                    }
                )
            print(f"Procesado: {codigo_geo}")
        except Exception as exc:  # noqa: BLE001 - log y continúa con el siguiente
            print(f"Error en {codigo_geo}: {exc}")
        time.sleep(SLEEP_BETWEEN)

    return pd.DataFrame(records)
