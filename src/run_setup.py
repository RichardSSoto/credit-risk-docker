import logging
import sys
import os


# Ajouter la racine du projet au chemin Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from src.setup.data_ingestion import ingest_data_pipeline


# Configuration du logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    """
    Point d'entrée principal pour exécuter la configuration initiale du projet.
    Cela inclut l'ingestion des données et peut inclure la validation initiale de la base de données.
    """
    try:
        # Appelle la fonction de pipeline du service d'ingestion
        ingest_data_pipeline()

        # D'autres tâches de configuration pourraient être ajoutées ici, par exemple :
        # validate_database_schema()
        # load_initial_model_config()

        logging.info("🎉 Configuration initiale du projet terminée avec succès.")

    except ConnectionError as e:
        logging.critical(f"ERREUR CRITIQUE : Impossible de se connecter à MongoDB. Assurez-vous que le conteneur est en cours d'exécution. Détail : {e}")
    except FileNotFoundError:
        logging.critical(f"ERREUR CRITIQUE : Fichier de données introuvable dans {ingest_data_pipeline.FILE_PATH}")
    except Exception as e:
        logging.critical(f"Une erreur inattendue est survenue lors de l'ingestion : {e}")

if __name__ == "__main__":
    main()