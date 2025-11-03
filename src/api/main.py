from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from src.model.predictor import CreditRiskPredictor
from src.api.schemas import CreditApplication
from src.db.db_operations import log_prediction
from config import MODEL_VERSION
import time
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

# Inicialización de FastAPI
app = FastAPI(
    title="Credit Risk Classifier MGL7320",
    description="API pour la prédiction du risque de crédit (MLOps).",
    version="1.0"
)

# Configuration de CORS pour autoriser les requêtes du frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://credit-risk-frontend"],  # URLs du frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialiser le prédicteur (charge le modèle une seule fois)
try:
    predictor = CreditRiskPredictor()
except Exception as e:
    logging.critical(f"Échec de l'initialisation du prédicteur : {e}")
    predictor = None

# --- Routes de l'API ---

@app.get("/")
def health_check():
    """Endpoint de santé pour vérifier que le service est actif."""
    model_info = predictor.get_model_info() if predictor else {"version": "unknown", "model_name": "unknown", "type": "unknown"}
    return {
        "status": "ok", 
        "model_version": MODEL_VERSION, 
        "loaded_model": model_info,
        "message": "L'API est prête à recevoir des prédictions."
    }

@app.get("/model-info")
def get_model_info():
    """Endpoint pour obtenir les informations détaillées du modèle chargé."""
    if predictor is None:
        return {"error": "Le prédicteur n'est pas initialisé"}
    
    model_info = predictor.get_model_info()
    return {
        "model_info": model_info,
        "api_version": MODEL_VERSION,
        "status": "loaded" if predictor._model else "error"
    }

@app.post("/predict")
def predict_credit_risk(application: CreditApplication):
    """
    Effectue une prédiction de risque de crédit (good/bad) et enregistre la transaction.
    """
    if predictor is None or predictor._model is None:
        raise HTTPException(status_code=503, detail="Le modèle n'est pas chargé ou le service Prédicteur a échoué.")
    
    start_time = time.time()
    
    # 1. Convertir le schéma Pydantic (entrée) en dictionnaire pour le prédicteur
    input_dict = application.dict(by_alias=True)
    
    # 2. Prédire le risque (predictor.py s'occupe de la transformation)
    risk_prediction = predictor.predict(input_dict)
    
    end_time = time.time()
    
    # 3. Enregistrer la transaction (Model Monitoring)
    log_record = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "model_version": MODEL_VERSION,
        "prediction": risk_prediction,
        "input_data": input_dict,
        "latency_ms": (end_time - start_time) * 1000
    }
    log_prediction(log_record) # Appelle la couche DAO pour sauvegarder dans MongoDB
    
    # 4. Obtenir les informations du modèle
    model_info = predictor.get_model_info()
    
    # 5. Réponse au client
    return {
        "prediction": risk_prediction,
        "model_version": MODEL_VERSION,
        "model_info": model_info,
        "latency_ms": f"{(end_time - start_time) * 1000:.2f}",
        "confidence": 0.85  # Valeur par défaut, à calculer selon le modèle si disponible
    }