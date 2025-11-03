from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.pipeline import Pipeline
from .preprocessor import get_full_preprocessor

def get_candidate_pipelines(X_columns):
    """
    Retourne un dictionnaire de modèles candidats prêts à être entraînés.
    Chaque modèle est un Pipeline qui inclut le préprocesseur.
    """
    preprocessor = get_full_preprocessor(X_columns)

    # Remarque : On utilise class_weight='balanced' pour atténuer le déséquilibre des classes.

    # --- Modèle 1 : Régression Logistique (Baseline) ---
    lr_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', LogisticRegression(
            solver='liblinear', random_state=42, class_weight='balanced'
        ))
    ])

    # --- Modèle 2 : Random Forest ---
    rf_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(
            n_estimators=100, random_state=42, class_weight='balanced'
        ))
    ])

    # --- Modèle 3 : XGBoost (Haute performance) ---
    xgb_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', XGBClassifier(
            n_estimators=100, random_state=42, use_label_encoder=False, eval_metric='logloss', scale_pos_weight=700/300 # Ajustement manuel du déséquilibre 70/30
        ))
    ])

    # Dictionnaire de candidats pour l'itération
    candidates = {
        "LogisticRegression": lr_pipeline,
        "RandomForest": rf_pipeline,
        "XGBoost": xgb_pipeline
    }
    return candidates