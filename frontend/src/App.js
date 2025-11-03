import React from 'react';
import CreditRiskForm from './components/CreditRiskForm';
import './styles/App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>Évaluation de Risque de Crédit</h1>
        <p>Système de prédiction de risque de crédit</p>
      </header>
      <main className="App-main">
        <CreditRiskForm />
      </main>
      <footer className="App-footer">
        <p>&copy; 2025 Richard Day Santiago Soto - UQAM MGL7320</p>
      </footer>
    </div>
  );
}

export default App;