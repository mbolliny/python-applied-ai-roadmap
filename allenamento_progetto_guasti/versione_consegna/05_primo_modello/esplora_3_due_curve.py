"""Passo 5, esplorazione 3: overfitting, le due curve.

    python3 esplora_3_due_curve.py
Il grafico va in risultati/curve_overfitting.png  (aprilo con:  open risultati/curve_overfitting.png)
Non c'è niente da completare: guarda il grafico e fai le PROVE in fondo.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.tree import DecisionTreeClassifier

from pronti import dati_pronti

CARTELLA_RISULTATI = Path(__file__).parent / "risultati"
PROFONDITA = list(range(1, 16))   # la manopola della complessità: da 1 a 15 domande in fila

X_train, X_val, y_train, y_val = dati_pronti()

errori_train = []
errori_val = []
for profondita in PROFONDITA:
    # Un albero nuovo per ogni profondità: lo creo, lo alleno, misuro i due errori.
    # errore = 1 - accuracy, cioè la frazione di righe sbagliate.
    albero = DecisionTreeClassifier(max_depth=profondita, random_state=0)
    albero.fit(X_train, y_train)
    errori_train.append(1 - albero.score(X_train, y_train))   # sugli esempi già visti
    errori_val.append(1 - albero.score(X_val, y_val))         # su esempi nuovi

migliore = PROFONDITA[int(np.argmin(errori_val))]
print(f"errore di validazione minimo: {min(errori_val):.3f} a profondità {migliore}")

# Il grafico (foglio e riquadro come nel passo 2, niente plt.show()).
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(PROFONDITA, errori_train, marker="o", label="allenamento")
ax.plot(PROFONDITA, errori_val, marker="o", label="validazione")
ax.axvline(migliore, linestyle="--", color="grey", label=f"minimo validazione ({migliore})")
ax.set_xlabel("profondità dell'albero (complessità)")
ax.set_ylabel("errore (1 - accuracy)")
ax.set_title("Overfitting: errore di allenamento e di validazione")
ax.legend()
CARTELLA_RISULTATI.mkdir(exist_ok=True)
fig.savefig(CARTELLA_RISULTATI / "curve_overfitting.png", dpi=150, bbox_inches="tight")
print("grafico salvato in", CARTELLA_RISULTATI / "curve_overfitting.png")

# ---------------------------------------------------------------------------
# PROVE
#
# PROVA A - leggere il grafico (2 righe, scrivile qui sotto in un commento).
#   L'errore di allenamento scende fino a 0; quello di validazione tocca il minimo a bassa
#   profondità e poi risale. Dove le due curve si allontanano comincia l'overfitting.
#   Profondità scelta e perché:
#
# PROVA B - meno dati.
#   Subito dopo dati_pronti() aggiungi:  X_train, y_train = X_train[:150], y_train[:150]
#   Rilancia: le curve si separano prima e di più (con pochi dati imparare a memoria è facile).
#   Poi togli la riga.
#
# PROVA C - la rete al posto dell'albero (stessa idea, altra manopola).
#   Sostituisci l'albero con MLPClassifier(hidden_layer_sizes=(n,), max_iter=3000, random_state=0)
#   e fai variare n tra 1 e 100 (importa MLPClassifier da sklearn.neural_network).
#   Sull'asse orizzontale ci sono i neuroni invece della profondità: il grafico si legge uguale.
