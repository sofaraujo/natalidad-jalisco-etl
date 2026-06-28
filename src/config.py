"""
Configuración del pipeline de natalidad (INEGI · Jalisco).

El token del INEGI se lee de una variable de entorno; nunca se hardcodea.
Consigue uno gratis en https://www.inegi.org.mx/servicios/api_indicadores.html
y guárdalo en un archivo .env (copia .env.example).
"""
import os

from dotenv import load_dotenv

load_dotenv()

# Token de desarrollador del INEGI (obligatorio para --source inegi).
INEGI_TOKEN = os.getenv("INEGI_TOKEN", "")

# Indicador BISE 1002000026 = nacimientos registrados.
INDICATOR = os.getenv("INEGI_INDICATOR", "1002000026")

# Entidad federativa 14 = Jalisco; sus municipios van del 001 al 125.
STATE_CODE = os.getenv("STATE_CODE", "14")
N_MUNICIPIOS = int(os.getenv("N_MUNICIPIOS", "125"))

# Endpoint base de la API de indicadores del INEGI (BISE 2.0, formato JSON).
BASE_URL = "https://www.inegi.org.mx/app/api/indicadores/desarrolladores/jsonxml/INDICATOR"

# Salida.
OUTPUT_CSV = os.getenv("OUTPUT_CSV", "data/natalidad_jalisco_tidy.csv")
