# Natalidad por municipio en Jalisco · ETL INEGI

Pipeline en Python que **extrae** la serie histórica de nacimientos de los 125
municipios de Jalisco desde la **API de indicadores del INEGI**, la **transforma**
a un formato tidy (una fila por municipio-año) y **visualiza** las tendencias
demográficas.

## ¿Qué demuestra este proyecto?

- **ETL de una fuente oficial** (INEGI BISE 2.0): consumo de API REST, recorrido de 125 claves geográficas, consolidación y manejo de errores.
- **Buen modelado de datos**: reestructuración de tabla ancha (municipios × años) a formato **tidy**, listo para análisis y BI.
- **Análisis y visualización** con resultados reales.
- **Buenas prácticas**: el token del INEGI se lee de variable de entorno, nunca se hardcodea.

## Resultados

![Nacimientos en Jalisco por año](docs/nacimientos_jalisco_tendencia.png)

Hallazgos sobre los datos (1994-2024):

- Los nacimientos registrados en Jalisco **cayeron 35.2%**: de **177,038 en 1994**
  (máximo de la serie) a **114,784 en 2024** (mínimo histórico).
- Caída pronunciada en **2020** (119,577), coincidiendo con la pandemia, con un
  repunte parcial en 2021-2022 y descenso posterior.
- Dos municipios concentran la mayor parte de los nacimientos: **Guadalajara** y
  **Zapopan** (zona metropolitana).

![Top municipios](docs/top_municipios.png)

## Stack

Python 3.10+ · `requests` · `pandas` · `matplotlib` · `python-dotenv`

## Estructura

```
natalidad-jalisco-etl/
├── src/
│   ├── config.py          # Token (env), indicador, entidad
│   ├── inegi_client.py    # EXTRACT: API del INEGI (125 municipios)
│   ├── transform.py       # TRANSFORM: a formato tidy + limpieza
│   ├── visualize.py       # Gráficas (PNG)
│   └── main.py            # Orquestador / CLI
├── data/
│   └── natalidad_jalisco_tidy.csv   # Dataset procesado (3,875 filas)
├── docs/                  # Gráficas generadas
├── .env.example
└── requirements.txt
```

## Cómo correrlo

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate  |  Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

**Opción A — extraer en vivo del INEGI** (requiere token gratuito):

```bash
cp .env.example .env     # y agrega tu INEGI_TOKEN
python -m src.main --source inegi --charts
```

**Opción B — reconstruir desde un Excel ya descargado** (sin API):

```bash
python -m src.main --source excel --excel-path data/natalidad_jalisco.xlsx --charts
```

## Dataset

`data/natalidad_jalisco_tidy.csv` — **3,875 filas** (125 municipios × 31 años,
1994-2024). Columnas: `municipio` (clave INEGI, ej. 14039 = Guadalajara), `anio`,
`nacimientos`.

**Fuente:** INEGI, Banco de Indicadores (BISE), indicador `1002000026`
(nacimientos registrados). Datos públicos.

## Autor

**Sofía Araujo** — Analista de datos · ETL / análisis cuantitativo
[LinkedIn](https://www.linkedin.com/in/sofia-araujo-blockchain/) · [GitHub](https://github.com/Sofaraujo)
