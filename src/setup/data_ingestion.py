import pandas as pd
import numpy as np
import logging
from src.db.db_connector import get_database
from config import COLLECTION_CREDIT_DATA

# Configuración de Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

FILE_PATH = "data/german_credit_data.csv"

def extract_and_transform(file_path):
    """
    Extrae datos del CSV y aplica transformaciones básicas.
    Retorna los registros en formato de lista de diccionarios.
    """
    # ... (El código de extracción y transformación es el mismo) ...
    
    df = pd.read_csv(file_path)
    if df.columns[0] == 'Unnamed: 0':
        df = df.drop(columns=[df.columns[0]])
    
    df['Saving accounts'] = df['Saving accounts'].fillna('unknown')
    df['Checking account'] = df['Checking account'].fillna('unknown')
    
    data_records = df.replace({np.nan: None}).to_dict('records')
    return data_records

def load_data_to_mongodb(data_records):
    """
    Carga los registros transformados en la colección MongoDB.
    """
    db = get_database()
    if db is None:
        raise ConnectionError("No se pudo obtener la conexión a la base de datos.")

    collection = db[COLLECTION_CREDIT_DATA]
    collection.delete_many({}) # Limpiar la colección antes de cargar
    
    collection.insert_many(data_records)
    return collection.count_documents({})

# -------------------------------------------------------------
# Nueva función de pipeline principal (el punto de entrada del servicio)
# -------------------------------------------------------------

def ingest_data_pipeline():
    """
    Orquesta el pipeline completo de ETL: E -> T -> L.
    """
    logging.info("--- ⚙️ Iniciando Pipeline de Ingesta de Datos (ETL) ---")
    
    # 1. Extraer y Transformar
    data_for_mongo = extract_and_transform(FILE_PATH)
    logging.info(f"Transformación completada. {len(data_for_mongo)} registros listos para cargar.")
    
    # 2. Cargar
    count = load_data_to_mongodb(data_for_mongo)
    
    logging.info(f"--- ✅ Carga de datos finalizada. Total de documentos: {count} ---")

    return True

# Nota: El bloque if __name__ == "__main__": se elimina aquí.