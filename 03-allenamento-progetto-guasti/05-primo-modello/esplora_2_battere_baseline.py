"""Passo 5, esplorazione 2: allenare più modelli e confrontarli con la baseline.

Prima, una volta sola:  python3 genera_dati_p5.py
Poi:                    python3 esplora_2_battere_baseline.py
Non c'è niente da completare: leggi la tabella e fai le PROVE in fondo.
"""
import warnings

from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.tree import DecisionTreeClassifier

from baseline import accuracy_baseline
from pronti import SENSORI, dati_pronti

warnings.filterwarnings("ignore", category=ConvergenceWarning)  # la rete grande avvisa che non ha finito

# Il passo 4 è già fatto: dati divisi (stratificati) e normalizzati con lo scaler allenato solo sul train.
X_train, X_val, y_train, y_val = dati_pronti()
print("forme:", X_train.shape, X_val.shape)

# Il rivale da battere: soglia sulla pressione, scelta sul train, misurata sulla validazione.
acc_baseline = accuracy_baseline(X_train, y_train, X_val, y_val)
print(f"{'baseline':16s} val {acc_baseline:.3f}\n")

# I candidati: un dizionario "nome leggibile -> modello non ancora allenato".
# Cambia solo questa riga di creazione; fit e score sono uguali per tutti.
candidati = {
    "logistica": LogisticRegression(),
    "albero 3": DecisionTreeClassifier(max_depth=3, random_state=0),
    "albero libero": DecisionTreeClassifier(max_depth=None, random_state=0),
    "rete 32": MLPClassifier(hidden_layer_sizes=(32,), max_iter=3000, random_state=0),
    "rete 64+64": MLPClassifier(hidden_layer_sizes=(64, 64), max_iter=3000, random_state=0),
}

for nome, modello in candidati.items():
    modello.fit(X_train, y_train)              # allenare SOLO sull'allenamento
    acc_train = modello.score(X_train, y_train)  # accuracy sugli esempi già visti
    acc_val = modello.score(X_val, y_val)        # accuracy su esempi nuovi: è questa che conta
    print(f"{nome:16s} train {acc_train:.3f}   val {acc_val:.3f}   batte la baseline: {acc_val > acc_baseline}")

# Dentro la regressione logistica: un peso per sensore (esiste solo dopo fit).
print("\npesi della logistica (più è alto, più quel sensore spinge verso 'guasto'):")
for sensore, peso in zip(SENSORI, candidati["logistica"].coef_[0]):
    print(f"  {sensore:12s} {peso:+.2f}")

# ---------------------------------------------------------------------------
# PROVE
#
# PROVA A - la scelta (1-2 righe, scrivile qui sotto in un commento).
#   Guarda la tabella con queste 4 domande:
#   1. chi batte la baseline sulla VALIDAZIONE (non sull'allenamento)?
#   2. di quanto? con 200 righe di validazione, 1-2 punti sono rumore;
#   3. a parità, il più semplice e spiegabile;
#   4. la forma del confine va d'accordo col problema (retta contro gradini contro curve)?
#   Scelta e motivo:
#
# PROVA B - solo la pressione.
#   Sotto "for nome, modello" aggiungi per la logistica:
#       m = LogisticRegression().fit(X_train[:, [1]], y_train)
#       print(m.score(X_val[:, [1]], y_val))
#   (le doppie parentesi tengono X a 2 dimensioni). Il vantaggio sulla baseline quasi sparisce:
#   il modello vince perché combina i sensori.
#
# PROVA C - la rete.
#   Cambia hidden_layer_sizes in "rete 32" (per esempio (8,), (200,), (32, 32, 32))
#   e guarda come si muovono train e val: più neuroni = più capacità di imparare a memoria.
