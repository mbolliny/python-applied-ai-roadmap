"""Passo 5, esplorazione 1: cosa vuol dire allenare.

Non c'è niente da completare: lancia il file e leggi l'output.
    python3 esplora_1_allenare.py
Poi fai le PROVE in fondo (cambi una cosa, rilanci, guardi).
"""
import numpy as np
from sklearn.tree import DecisionTreeClassifier, export_text

# I dati: 6 temperature inventate, con la risposta giusta (0 = normale, 1 = guasto).
# X ha 2 dimensioni anche con un solo sensore: 6 righe, 1 colonna.
X = np.array([[120.1], [120.3], [120.2], [121.4], [121.6], [121.5],[ 120.25]])
y = np.array([0, 0, 0, 1, 1, 1, 1])

# 1. CREARE: un albero che può fare al massimo UNA domanda (max_depth=1). Non sa ancora niente.
modello = DecisionTreeClassifier(max_depth=None)

# 2. ALLENARE: gli do gli esempi (X) e le risposte giuste (y).
#    L'albero cerca la domanda sì/no che sbaglia meno su questi esempi.
modello.fit(X, y)

# Cosa ha imparato? Stampa le domande che si è costruito.
print(export_text(modello, feature_names=["temperatura"]))

# 3. PREVEDERE: punti che non ha mai visto, senza risposta.
nuovi = np.array([[120.0], [120.26], [120.8], [120.9], [122.0]])
previsioni = modello.predict(nuovi)

for temperatura, previsione in zip(nuovi[:, 0], previsioni):
    print(f"{temperatura} gradi -> {'guasto' if previsione == 1 else 'normale'}")

# ---------------------------------------------------------------------------
# PROVE (una alla volta: modifichi, rilanci, guardi l'output)
#
# PROVA A - dentro il modello.
#   Metti un breakpoint (clic a sinistra del numero) sulla riga "print(export_text...",
#   avvia il debugger (F5, "Python Debugger: Current File") e apri `modello` in VARIABLES.
#   Gli attributi che finiscono con "_" (classes_, tree_...) li ha creati fit().
#   Prova a mettere il breakpoint PRIMA di modello.fit: quegli attributi non ci sono.
#
# PROVA B - un esempio sbagliato.
#   In X aggiungi  [120.25]  e in y aggiungi  1  (un'etichetta sbagliata: capita nei dati veri).
#   Poi cambia la riga 1 in  DecisionTreeClassifier(max_depth=None)  (nessun limite) e rilancia.
#   Guarda le domande stampate e la previsione per 120.26: l'albero si è costruito domande
#   apposta per quel punto solo. Rimetti max_depth=1 e l'errore sparisce. È l'overfitting.
