import React, { useState } from 'react';
import { useForm } from 'react-hook-form';
import axios from 'axios';
import './CreditRiskForm.css';

const CreditRiskForm = () => {
  const { register, handleSubmit, formState: { errors }, reset } = useForm();
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const onSubmit = async (data) => {
    setIsLoading(true);
    setError(null);
    setResult(null);

    try {

      const formattedData = {
        Age: parseInt(data.age),
        Sex: data.sex,
        Job: parseInt(data.job),
        Housing: data.housing,
        Saving_accounts: data.saving_accounts,
        Checking_account: data.checking_account,
        Credit_amount: parseInt(data.credit_amount),
        Duration: parseInt(data.duration),
        Purpose: data.purpose
      };

      const response = await axios.post('/api/predict', formattedData, {
        headers: {
          'Content-Type': 'application/json',
        },
      });

      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.message || 'Erreur lors du traitement de la demande');
      console.error('Error:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleReset = () => {
    reset();
    setResult(null);
    setError(null);
  };

  return (
    <div className="credit-form-container">
      <div className="form-card">
        <h2>Formulaire d'Évaluation de Crédit - MGL7320</h2>
        <p className="form-description">
          Veuillez remplir les informations suivantes pour évaluer le risque de crédit
        </p>

        <form onSubmit={handleSubmit(onSubmit)} className="credit-form">
          {/* Informations personnelles */}
          <fieldset className="form-section">
            <legend>Informations Personnelles</legend>
            
            <div className="form-group">
              <label htmlFor="age">Âge *</label>
              <input
                type="number"
                id="age"
                min="18"
                max="100"
                {...register('age', { 
                  required: 'L\'âge est requis',
                  min: { value: 18, message: 'Doit être âgé de plus de 18 ans' },
                  max: { value: 100, message: 'Âge maximum 100 ans' }
                })}
                className={errors.age ? 'error' : ''}
              />
              {errors.age && <span className="error-message">{errors.age.message}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="sex">Sexe *</label>
              <select
                id="sex"
                {...register('sex', { required: 'Veuillez sélectionner le sexe' })}
                className={errors.sex ? 'error' : ''}
              >
                <option value="">Sélectionner...</option>
                <option value="male">Masculin</option>
                <option value="female">Féminin</option>
              </select>
              {errors.sex && <span className="error-message">{errors.sex.message}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="job">Catégorie Professionnelle *</label>
              <select
                id="job"
                {...register('job', { required: 'Veuillez sélectionner la catégorie professionnelle' })}
                className={errors.job ? 'error' : ''}
              >
                <option value="">Sélectionner...</option>
                <option value="0">Sans emploi/Non qualifié</option>
                <option value="1">Travailleur non qualifié - résident</option>
                <option value="2">Travailleur qualifié</option>
                <option value="3">Direction/Professionnel</option>
              </select>
              {errors.job && <span className="error-message">{errors.job.message}</span>}
            </div>
          </fieldset>

          {/* Informations Financières */}
          <fieldset className="form-section">
            <legend>Informations Financières</legend>
            
            <div className="form-group">
              <label htmlFor="credit_amount">Montant du Crédit (€) *</label>
              <input
                type="number"
                id="credit_amount"
                min="250"
                max="50000"
                step="50"
                {...register('credit_amount', { 
                  required: 'Le montant du crédit est requis',
                  min: { value: 250, message: 'Montant minimum €250' },
                  max: { value: 50000, message: 'Montant maximum €50,000' }
                })}
                className={errors.credit_amount ? 'error' : ''}
              />
              {errors.credit_amount && <span className="error-message">{errors.credit_amount.message}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="duration">Durée (mois) *</label>
              <input
                type="number"
                id="duration"
                min="6"
                max="72"
                {...register('duration', { 
                  required: 'La durée est requise',
                  min: { value: 6, message: 'Durée minimum 6 mois' },
                  max: { value: 72, message: 'Durée maximum 72 mois' }
                })}
                className={errors.duration ? 'error' : ''}
              />
              {errors.duration && <span className="error-message">{errors.duration.message}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="purpose">Objectif du Crédit *</label>
              <select
                id="purpose"
                {...register('purpose', { required: 'Veuillez sélectionner l\'objectif' })}
                className={errors.purpose ? 'error' : ''}
              >
                <option value="">Sélectionner...</option>
                <option value="car">Automobile (neuve)</option>
                <option value="car (used)">Automobile (d'occasion)</option>
                <option value="furniture/equipment">Meubles/Équipement</option>
                <option value="radio/TV">Radio/TV</option>
                <option value="domestic appliances">Électroménager</option>
                <option value="repairs">Réparations</option>
                <option value="education">Éducation</option>
                <option value="vacation">Vacances</option>
                <option value="retraining">Reconversion</option>
                <option value="business">Entreprise</option>
                <option value="others">Autres</option>
              </select>
              {errors.purpose && <span className="error-message">{errors.purpose.message}</span>}
            </div>
          </fieldset>

          {/* Informations Bancaires */}
          <fieldset className="form-section">
            <legend>Informations Bancaires</legend>
            
            <div className="form-group">
              <label htmlFor="housing">Situation de Logement *</label>
              <select
                id="housing"
                {...register('housing', { required: 'Veuillez sélectionner la situation de logement' })}
                className={errors.housing ? 'error' : ''}
              >
                <option value="">Sélectionner...</option>
                <option value="own">Propriétaire</option>
                <option value="rent">Locataire</option>
                <option value="free">Hébergé gratuitement</option>
              </select>
              {errors.housing && <span className="error-message">{errors.housing.message}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="saving_accounts">Compte d'Épargne</label>
              <select
                id="saving_accounts"
                {...register('saving_accounts')}
              >
                <option value="unknown">Inconnu</option>
                <option value="little">Peu (&lt; 100 DM)</option>
                <option value="moderate">Modéré (100-500 DM)</option>
                <option value="quite rich">Confortable (500-1000 DM)</option>
                <option value="rich">Riche (&gt; 1000 DM)</option>
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="checking_account">Compte Courant</label>
              <select
                id="checking_account"
                {...register('checking_account')}
              >
                <option value="unknown">Inconnu</option>
                <option value="little">Découvert (&lt; 0 DM)</option>
                <option value="moderate">Modéré (0-200 DM)</option>
                <option value="rich">Confortable (&gt; 200 DM)</option>
              </select>
            </div>
          </fieldset>

          {/* Boutons */}
          <div className="form-actions">
            <button 
              type="button" 
              onClick={handleReset}
              className="btn-secondary"
              disabled={isLoading}
            >
              Effacer
            </button>
            <button 
              type="submit" 
              className="btn-primary"
              disabled={isLoading}
            >
              {isLoading ? 'Évaluation...' : 'Évaluer le Risque'}
            </button>
          </div>
        </form>

        {/* Résultats */}
        {result && (
          <div className="result-container">
            <h3>Résultat de l'Évaluation</h3>
            <div className={`result-card ${result.prediction === 'good' ? 'good-risk' : 'bad-risk'}`}>
              <div className="result-header">
                <span className="result-label">Classification du Risque :</span>
                <span className="result-value">
                  {result.prediction === 'good' ? 'RISQUE FAIBLE' : 'RISQUE ÉLEVÉ'}
                </span>
              </div>
              
              {/* Informations sur le modèle utilisé */}
              {result.model_info && (
                <div className="model-info">
                  <h4>Modèle Utilisé</h4>
                  <div className="model-details">
                    <span><strong>Version:</strong> {result.model_info.version}</span>
                    <span><strong>Nom:</strong> {result.model_info.model_name}</span>
                    <span><strong>Type:</strong> {result.model_info.type}</span>
                  </div>
                </div>
              )}
              
              {result.confidence && (
                <div className="confidence-info">
                  <span>Confiance : {(result.confidence * 100).toFixed(1)}%</span>
                </div>
              )}
              
              {result.latency_ms && (
                <div className="performance-info">
                  <span>Temps de traitement : {result.latency_ms} ms</span>
                </div>
              )}
              
              <div className="result-explanation">
                {result.prediction === 'good' 
                  ? 'Le client présente des caractéristiques favorables pour l\'octroi du crédit.'
                  : 'Le client présente des caractéristiques suggérant un risque de crédit plus élevé. Une évaluation supplémentaire est recommandée.'
                }
              </div>
            </div>
          </div>
        )}

        {/* Erreurs */}
        {error && (
          <div className="error-container">
            <h3>Erreur</h3>
            <p>{error}</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default CreditRiskForm;