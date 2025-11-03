
from pymongo import MongoClient
from pymongo.errors import ConfigurationError
from config import MONGO_URI, MONGO_DB_NAME
import logging

# Configuration basique du logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class MongoDBSingleton:
    """Implémente le patron Singleton pour la connexion à MongoDB."""

    _instance = None # Stocke l'unique instance de la classe
    _client = None   # Stocke le client PyMongo

    def __new__(cls):
        """Assure qu'une seule instance est créée."""
        if cls._instance is None:
            cls._instance = super(MongoDBSingleton, cls).__new__(cls)
            try:
                # 1. Tenter la connexion
                cls._client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
                # 2. Vérifier la connexion
                cls._client.admin.command('ping')
                logging.info(f"Connexion à MongoDB réussie sur : {MONGO_URI}")
            except ConfigurationError as e:
                logging.error(f"Erreur de connexion à MongoDB : {e}")
                cls._client = None # Assure que l'instance est nulle en cas d'erreur
        return cls._instance

    def get_client(self):
        """Retourne le client PyMongo."""
        return self._client

    def get_db(self):
        """Retourne la base de données principale du projet."""
        if self._client:
            return self._client[MONGO_DB_NAME]
        return None

# Fonction utilitaire pour obtenir la connexion
def get_database():
    """Patrón Fachada: Simplifica el acceso a la DB desde otros módulos."""
    return MongoDBSingleton().get_db()