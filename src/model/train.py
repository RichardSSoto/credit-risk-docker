import sys
import os

# Add the project root to the Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if project_root not in sys.path:
    sys.path.append(project_root)


import pandas as pd
import numpy as np
import joblib
import time
import logging
import re

from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score, roc_auc_score, classification_report
from src.db.db_operations import fetch_training_data, save_model_metadata
from src.model.model_candidates import get_candidate_pipelines
from src.model.version_manager import model_version_manager

 # --- Configuration et constantes ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

# Le versioning est maintenant géré par ModelVersionManager
MODEL_VERSION = time.strftime("%Y%m%d_%H%M%S") # Version basée sur le timestamp pour les métadonnées

def train_pipeline():
    """
    Orchestration du flux complet de Machine Learning :
    1. Chargement des données depuis MongoDB.
    2. Séparation des données.
    3. Itération, entraînement et évaluation des modèles candidats.
    4. Sélection du meilleur modèle (basé sur le F1-Score).
    5. Persistance du modèle gagnant et de ses métadonnées dans MongoDB.
    """
    logging.info("--- Démarrage du pipeline d'entraînement modulaire (sélection des modèles) ---")
    start_time = time.time()
    best_f1_score = -1
    best_model_name = ""
    best_model_pipeline = None

    try:
        # 1. Chargement des données (séparation des responsabilités : DAO)
        df = fetch_training_data()
        if df.empty:
            logging.error("Aucune donnée disponible dans MongoDB. Fin de l'entraînement.")
            return

        # 2. Préparation des variables et séparation
        X = df.drop('Risk', axis=1)
        # Transformer 'Risk' (cible) en binaire : 0 (bad) et 1 (good)
        y = df['Risk'].apply(lambda x: 1 if x == 'good' else 0)

        # Séparation stratifiée (conserve la proportion de la classe 'Risk')
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        # 3. Obtenir les candidats (séparation des responsabilités : modèles)
        candidate_pipelines = get_candidate_pipelines(X.columns)

        # 4. Itération et évaluation
        for name, pipeline in candidate_pipelines.items():
            logging.info(f"\nEntraînement du modèle : {name}...")

            # Entraînement
            pipeline.fit(X_train, y_train)

            # Prédiction et métriques
            y_pred = pipeline.predict(X_test)
            y_proba = pipeline.predict_proba(X_test)[:, 1] # Probabilité de la classe positive (1)

            f1 = f1_score(y_test, y_pred)
            roc_auc = roc_auc_score(y_test, y_proba)
            accuracy = pipeline.score(X_test, y_test)

            logging.info(f" {name} - F1-Score : {f1:.4f} | ROC AUC : {roc_auc:.4f} | Accuracy : {accuracy:.4f}")

            # 5. Sélection du meilleur modèle (basé sur le F1-Score)
            if f1 > best_f1_score:
                best_f1_score = f1
                best_model_name = name
                best_model_pipeline = pipeline

        # --- 6. Persistance du gagnant avec versioning automatique ---
        if best_model_pipeline:
            logging.info(f"\n🏆 Modèle gagnant sélectionné : {best_model_name} avec un F1-Score de {best_f1_score:.4f}")

            # Sauvegarder le pipeline complet avec versioning automatique
            model_path = model_version_manager.save_model_with_version(best_model_pipeline)
            
            # Extraire la version du chemin sauvegardé
            version_match = re.search(r'model_(v\d+)\.pkl', model_path)
            model_version_saved = version_match.group(1) if version_match else "unknown"
            
            logging.info(f"Modèle sauvegardé avec succès : {model_path}")

            # Sauvegarder les métadonnées dans MongoDB pour l'audit
            final_metrics = {
                "model_version": model_version_saved,
                "model_name": best_model_name,
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "metrics": {"f1_score": best_f1_score, "roc_auc": roc_auc, "accuracy": accuracy},
                "hyperparameters": best_model_pipeline.get_params()['classifier'],
                "artifact_path": model_path
            }
            save_model_metadata(final_metrics) # Utilise la fonction du DAO

            # Affiche le rapport final du modèle gagnant
            logging.info("\n--- Rapport final du modèle gagnant ---")
            print(classification_report(y_test, y_pred))

        else:
            logging.warning("Impossible de sélectionner un modèle gagnant.")

    except Exception as e:
        logging.critical(f"ÉCHEC CRITIQUE dans le pipeline d'entraînement : {e}", exc_info=True)

    finally:
        end_time = time.time()
        logging.info(f"--- Pipeline d'entraînement terminé en {end_time - start_time:.2f} secondes ---")


if __name__ == "__main__":
    train_pipeline()