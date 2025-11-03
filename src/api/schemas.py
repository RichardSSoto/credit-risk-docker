from pydantic import BaseModel

# Schéma Pydantic pour valider les données d'entrée du client
# Assure que l'API reçoit les bons types de données
class CreditApplication(BaseModel):
    Age: int
    Sex: str
    Job: int
    Housing: str
    Saving_accounts: str
    Checking_account: str
    Credit_amount: int
    Duration: int
    Purpose: str
    # 'Risk' n'est pas inclus car c'est la variable à prédire