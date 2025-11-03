from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer

def get_full_preprocessor(df_columns):
    """
    Définit et retourne le ColumnTransformer complet pour le prétraitement.

    Args:
        df_columns : Liste des noms de colonnes du DataFrame (pour la séparation).
    """
    numerical_features = ['Age', 'Credit amount', 'Duration']
    # Identifier les colonnes catégorielles en excluant les numériques
    categorical_features = [col for col in df_columns if col not in numerical_features and col != 'Risk']

    # 1. Pipeline pour les caractéristiques numériques (imputation par la moyenne, standardisation)
    numerical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='mean')),
        ('scaler', StandardScaler())
    ])

    # 2. Pipeline pour les caractéristiques catégorielles (imputation par valeur constante, One-Hot Encoding)
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='constant', fill_value='unknown')),
        ('onehot', OneHotEncoder(handle_unknown='ignore')) # gère les catégories inconnues en production
    ])

    # 3. Combinaison des transformateurs
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_features),
            ('cat', categorical_transformer, categorical_features)
        ],
        remainder='passthrough'
    )
    return preprocessor