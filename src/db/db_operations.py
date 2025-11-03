import pandas as pd
from typing import List, Dict, Any, Optional
from pymongo.errors import ConfigurationError
from src.db.db_connector import get_database
from config import COLLECTION_CREDIT_DATA, COLLECTION_MODEL_METADATA, COLLECTION_MODEL_LOGS
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def fetch_training_data(collection_name: str = COLLECTION_CREDIT_DATA) -> pd.DataFrame:
    """
    Récupère tous les documents d'une collection et les retourne sous forme de DataFrame Pandas.
    Utilisé par le script d'entraînement (train.py).
    """
    db = get_database()
    if db is None:
        raise ConfigurationError("Impossible d'établir la connexion à la base de données pour obtenir les données.")

    try:
        collection = db[collection_name]

        # Requête de tous les documents et conversion du curseur en liste
        data_list: List[Dict[str, Any]] = list(collection.find({}))

        if not data_list:
            logging.warning(f"La collection '{collection_name}' est vide.")
            return pd.DataFrame()

        df = pd.DataFrame(data_list)

        # Nettoyer le champ '_id' de MongoDB, car ce n'est pas une caractéristique de ML
        if '_id' in df.columns:
            df = df.drop(columns=['_id'])

        logging.info(f"DAO : {len(df)} enregistrements récupérés depuis '{collection_name}'.")
        return df

    except Exception as e:
        logging.error(f"DAO Erreur : Échec lors de la récupération des données de MongoDB : {e}")
        return pd.DataFrame()


def save_model_metadata(metadata: Dict[str, Any]):
    """
    Sauvegarde les métadonnées et les métriques du modèle entraîné dans la collection de métadonnées.
    Utilisé par le script d'entraînement (train.py).
    """
    db = get_database()
    if db is None:
        raise ConfigurationError("Impossible de se connecter à la base de données pour sauvegarder les métadonnées.")

    try:
        collection = db[COLLECTION_MODEL_METADATA]
        collection.insert_one(metadata)
        logging.info(f"DAO : Métadonnées du modèle ({metadata.get('model_version')}) sauvegardées avec succès.")
    except Exception as e:
        logging.error(f"DAO Erreur : Échec lors de la sauvegarde des métadonnées dans MongoDB : {e}")


def log_prediction(log_record: Dict[str, Any]):
    """
    Registra una solicitud de predicción y su resultado en la colección de logs.
    Usada por el servicio API (main.py).
    
    Args:
        log_record: Un diccionario que incluye la entrada del usuario, la predicción, el timestamp y la versión del modelo.
    """
    db = get_database()
    if db is None:
        logging.error("DAO Error: No se pudo conectar a la DB para registrar el log de predicción.")
        return

    try:
        collection = db[COLLECTION_MODEL_LOGS]
        collection.insert_one(log_record)
        logging.info("DAO: Log de predicción registrado exitosamente.")
    except Exception as e:
        logging.error(f"DAO Error: Fallo al registrar el log de predicción: {e}")