"""
Orquestador del ETL de natalidad (INEGI · Jalisco).

Uso:
    # Extraer en vivo de la API del INEGI (requiere INEGI_TOKEN en .env):
    python -m src.main --source inegi --charts

    # Reconstruir el dataset desde un Excel ancho ya descargado (sin API):
    python -m src.main --source excel --excel-path data/natalidad_jalisco.xlsx --charts
"""
import argparse
import logging
import os

from . import config as cfg, inegi_client, transform, visualize

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger("etl")

TREND_PNG = "docs/nacimientos_jalisco_tendencia.png"
TOP_PNG = "docs/top_municipios.png"


def run(source: str, excel_path: str, charts: bool) -> None:
    if source == "inegi":
        logger.info("Extrayendo de la API del INEGI (%s municipios)...", cfg.N_MUNICIPIOS)
        df = transform.clean(inegi_client.extract_all())
    else:
        logger.info("Reconstruyendo desde Excel: %s", excel_path)
        df = transform.from_wide_excel(excel_path)

    os.makedirs(os.path.dirname(cfg.OUTPUT_CSV), exist_ok=True)
    df.to_csv(cfg.OUTPUT_CSV, index=False)
    logger.info(
        "Guardadas %d filas (%d municipios × %d años) en %s",
        len(df),
        df["municipio"].nunique(),
        df["anio"].nunique(),
        cfg.OUTPUT_CSV,
    )

    if charts:
        os.makedirs("docs", exist_ok=True)
        visualize.generate_all(cfg.OUTPUT_CSV, TREND_PNG, TOP_PNG)


def main() -> None:
    parser = argparse.ArgumentParser(description="ETL natalidad INEGI · Jalisco")
    parser.add_argument("--source", choices=["inegi", "excel"], default="inegi")
    parser.add_argument("--excel-path", default="data/natalidad_jalisco.xlsx")
    parser.add_argument("--charts", action="store_true", help="Generar gráficas PNG.")
    args = parser.parse_args()
    run(args.source, args.excel_path, args.charts)


if __name__ == "__main__":
    main()
