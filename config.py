import os
from dotenv import load_dotenv

load_dotenv() # Charge les variables du fichier .env (utile pour les identifiants)

# --- Configuration de MongoDB ---
# On utilise 'mongodb' comme nom d'hôte car c'est le nom du service dans docker-compose
# En production (EC2), cela changera pour une URL RDS/DocumentDB ou l'IP d'un autre conteneur.
MONGO_HOST = os.getenv("MONGO_HOST", "localhost")
MONGO_PORT = os.getenv("MONGO_PORT", "27017")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "credit_db")
MONGO_URI = f"mongodb://{MONGO_HOST}:{MONGO_PORT}/"

# --- Noms des collections ---
COLLECTION_CREDIT_DATA = "credit_data"
COLLECTION_MODEL_METADATA = "model_metadata"
COLLECTION_MODEL_LOGS = "model_logs"

# --- Version du modèle ---
MODEL_VERSION = "v1.0"