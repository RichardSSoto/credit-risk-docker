import joblib
import pandas as pd
import logging
import time
import os
from typing import Dict, Any, Union
from src.model.version_manager import model_version_manager

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

class CreditRiskPredictor:
    """
    Classe Singleton pour charger le modèle entraîné et effectuer des prédictions.
    Assure que le modèle est chargé une seule fois au démarrage du service API.
    """
    _instance = None
    _model = None
    _model_info = None

    def __new__(cls):
        """Implémente le patron Singleton."""
        if cls._instance is None:
            cls._instance = super(CreditRiskPredictor, cls).__new__(cls)
            cls._instance._load_model()
        return cls._instance

    def _load_model(self):
        """Charge automatiquement le dernier modèle disponible avec versioning."""
        start_time = time.time()
        try:
            # PRIORIDAD 1: Buscar el modelo versionado más reciente (credit_risk_model_v*.pkl)
            latest_model_path = model_version_manager.get_latest_model_path()
            
            if latest_model_path and os.path.exists(latest_model_path):
                try:
                    # Cargar el modelo versionado más reciente
                    self._model = joblib.load(latest_model_path)
                    latest_version = model_version_manager.get_latest_version()
                    self._model_info = {
                        "version": latest_version,
                        "path": latest_model_path,
                        "type": "versioned",
                        "model_name": f"credit_risk_model_{latest_version}.pkl"
                    }
                    logging.info(f"✅ Prédicteur : Modelo versionado {latest_version} cargado desde {latest_model_path}")
                    
                except Exception as e:
                    logging.warning(f"⚠️ Error cargando modelo versionado {latest_model_path}: {e}")
                    # Continuar con fallback si hay error
                    pass
            
            # PRIORIDAD 2: Si no hay modelos versionados, buscar pipelines completos como fallback
            if self._model is None:
                model_dir = "/app/model_artifacts"
                pipeline_files = ['final_model.pkl', 'model_pipeline.pkl', 'complete_model.pkl']
                
                for filename in pipeline_files:
                    pipeline_path = os.path.join(model_dir, filename)
                    if os.path.exists(pipeline_path):
                        try:
                            test_model = joblib.load(pipeline_path)
                            # Verificar si es un pipeline completo
                            if hasattr(test_model, 'predict'):
                                self._model = test_model
                                # Determinar si es un pipeline o modelo simple
                                model_type = str(type(test_model))
                                if 'Pipeline' in model_type:
                                    self._model_info = {
                                        "version": "pipeline",
                                        "path": pipeline_path,
                                        "type": "complete_pipeline",
                                        "model_name": filename
                                    }
                                    logging.info(f"⚠️ Prédicteur : Pipeline fallback cargado desde {pipeline_path}")
                                else:
                                    self._model_info = {
                                        "version": "standalone",
                                        "path": pipeline_path,
                                        "type": "standalone_model",
                                        "model_name": filename
                                    }
                                    logging.info(f"⚠️ Prédicteur : Modelo standalone fallback cargado desde {pipeline_path}")
                                break
                        except Exception as e:
                            logging.warning(f"Error cargando pipeline {pipeline_path}: {e}")
                            continue
            
            # PRIORIDAD 3: Último fallback si nada funciona
            if self._model is None:
                # Fallback: chercher des modèles existants
                model_dir = "/app/model_artifacts"
                fallback_files = ['final_model.pkl', 'credit_risk_model.pkl', 'model.pkl']
                
                model_loaded = False
                for filename in fallback_files:
                    fallback_path = os.path.join(model_dir, filename)
                    if os.path.exists(fallback_path):
                        self._model = joblib.load(fallback_path)
                        self._model_info = {
                            "version": "fallback",
                            "path": fallback_path,
                            "type": "fallback",
                            "model_name": filename
                        }
                        logging.info(f"Prédicteur : Modèle de fallback chargé depuis {fallback_path}")
                        model_loaded = True
                        break
                
                if not model_loaded:
                    # Buscar cualquier archivo .pkl en el directorio
                    pkl_files = [f for f in os.listdir(model_dir) if f.endswith('.pkl')]
                    if pkl_files:
                        fallback_path = os.path.join(model_dir, pkl_files[0])
                        self._model = joblib.load(fallback_path)
                        self._model_info = {
                            "version": "unknown",
                            "path": fallback_path,
                            "type": "auto-detected",
                            "model_name": pkl_files[0]
                        }
                        logging.info(f"Prédicteur : Modèle encontrado {fallback_path}")
                    else:
                        logging.critical("ERREUR CRITIQUE : Aucun modèle trouvé dans model_artifacts/")
                        self._model = None
                        return
            
            logging.info(f"Temps de chargement : {time.time() - start_time:.4f} secondes.")
            
        except FileNotFoundError as e:
            logging.critical(f"ERREUR CRITIQUE : Fichier modèle introuvable : {e}")
            self._model = None
        except Exception as e:
            logging.critical(f"ERREUR CRITIQUE : Échec lors du chargement du modèle : {e}")
            self._model = None

    def predict(self, input_data: Dict[str, Union[str, int]]) -> str:
        """
        Effectue une prédiction sur les données d'entrée avec fallback automático.

        Args:
            input_data : Dictionnaire avec les caractéristiques du client.

        Returns:
            'good' ou 'bad' (risque).
        """
        if self._model is None:
            return "Erreur : Modèle non chargé"

        try:
            # 1. Convertir l'entrée JSON en DataFrame Pandas (format attendu par le Pipeline)
            df_input = pd.DataFrame([input_data])

            # Normaliser les noms de colonnes pour correspondre aux attentes du modèle
            column_mapping = {
                "Credit_amount": "Credit amount",
                "Checking_account": "Checking account",
                "Saving_accounts": "Saving accounts"
            }
            df_input.rename(columns=column_mapping, inplace=True)

            # Ajouter les colonnes manquantes avec des valeurs par défaut
            expected_columns = {"Credit amount": 0, "Checking account": "unknown", "Saving accounts": "unknown"}
            for col, default in expected_columns.items():
                if col not in df_input.columns:
                    df_input[col] = default

            # 2. Intentar predicción con modelo actual
            prediction = self._model.predict(df_input)[0]

            # 3. Mapper le résultat binaire (0 ou 1) à l'étiquette de risque
            risk_label = 'good' if prediction == 1 else 'bad'

            return risk_label
            
        except (ValueError, TypeError) as e:
            # Si el modelo versionado falla (requiere preprocesamiento), usar fallback
            if 'convert string to float' in str(e) or 'could not convert' in str(e):
                logging.warning(f"⚠️ Modelo {self._model_info.get('version', 'unknown')} requiere preprocesamiento. Usando fallback...")
                return self._predict_with_fallback(input_data)
            else:
                # Error diferente, propagar  
                raise e

    def _predict_with_fallback(self, input_data: Dict[str, Union[str, int]]) -> str:
        """
        Predicción de fallback usando final_model.pkl si el modelo versionado falla.
        """
        try:
            # Cargar final_model.pkl como fallback
            fallback_path = "/app/model_artifacts/final_model.pkl"
            if os.path.exists(fallback_path):
                fallback_model = joblib.load(fallback_path)
                
                # Preparar datos para el modelo fallback
                df_input = pd.DataFrame([input_data])
                column_mapping = {
                    "Credit_amount": "Credit amount",
                    "Checking_account": "Checking account", 
                    "Saving_accounts": "Saving accounts"
                }
                df_input.rename(columns=column_mapping, inplace=True)
                
                expected_columns = {"Credit amount": 0, "Checking account": "unknown", "Saving accounts": "unknown"}
                for col, default in expected_columns.items():
                    if col not in df_input.columns:
                        df_input[col] = default
                
                # Usar el modelo fallback
                prediction = fallback_model.predict(df_input)[0]
                risk_label = 'good' if prediction == 1 else 'bad'
                
                logging.info(f"✅ Predicción exitosa con fallback model")
                # Actualizar la info del modelo para reflejar que se usó fallback
                self._model_info["fallback_used"] = True
                return risk_label
            else:
                raise RuntimeError("Modelo fallback no disponible")
                
        except Exception as fallback_error:
            logging.error(f"❌ Error en fallback: {fallback_error}")
            raise RuntimeError(f"Fallo en predicción: {fallback_error}")

    def get_model_info(self) -> Dict[str, str]:
        """
        Retourne les informations sur le modèle actuellement chargé.
        
        Returns:
            Dictionnaire avec les informations du modèle (version, path, type, nom).
        """
        if self._model_info is None:
            return {
                "version": "unknown",
                "path": "unknown",
                "type": "unknown",
                "model_name": "unknown"
            }
        return self._model_info