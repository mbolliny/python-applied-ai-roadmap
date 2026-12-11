"""Passo 5, esplorazione 2 - grafici del confronto tra modelli.

Stessi modelli e stessi dati di esplora_2_battere_baseline.py, ma stampati in due grafici:
  1. train contro validazione per ogni modello, con la linea della baseline;
  2. i pesi della regressione logistica, uno per sensore.
Si lancia da terminale:  python3 grafici_esplora_2.py
I grafici vanno in risultati/ (aprili con:  open risultati/confronto_modelli.png).
"""
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.tree import DecisionTreeClassifier

from baseline import accuracy_baseline
from pronti import SENSORI, dati_pronti

warnings.filterwarnings("ignore", category=ConvergenceWarning)
CARTELLA_RISULTATI = Path(__file__).parent / "risultati"

X_train, X_val, y_train, y_val = dati_pronti()
acc_baseline = accuracy_baseline(X_train, y_train, X_val, y_val)

candidati = {
    "logistica": LogisticRegression(),
    "albero 3": DecisionTreeClassifier(max_depth=3, random_state=0),
    "albero libero": DecisionTreeClassifier(max_depth=None, random_state=0),
    "rete 32": MLPClassifier(hidden_layer_sizes=(32,), max_iter=3000, random_state=0),
    "rete 64+64": MLPClassifier(hidden_layer_sizes=(64, 64), max_iter=3000, random_state=0),
}
acc_train, acc_val = [], []
for modello in candidati.values():
    modello.fit(X_train, y_train)
    acc_train.append(modello.score(X_train, y_train))
    acc_val.append(modello.score(X_val, y_val))

CARTELLA_RISULTATI.mkdir(exist_ok=True)

# Grafico 1: train contro validazione, con la baseline come riferimento.
nomi = list(candidati)
x = np.arange(len(nomi))
larghezza = 0.38
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(x - larghezza / 2, acc_train, larghezza, label="allenamento (già visti)", color="#9bb7d4")
ax.bar(x + larghezza / 2, acc_val, larghezza, label="validazione (nuovi)", color="#1f4e79")
ax.axhline(acc_baseline, color="firebrick", linestyle="--", label=f"baseline ({acc_baseline:.3f})")
for i, v in enumerate(acc_val):
    ax.text(x[i] + larghezza / 2, v + 0.01, f"{v:.3f}", ha="center", fontsize=8)
ax.set_xticks(x, nomi)
ax.set_ylim(0.5, 1.05)
ax.set_ylabel("accuracy")
ax.set_title("Quale modello batte la baseline sui dati nuovi?")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, fontsize=8, frameon=False)
fig.tight_layout()
fig.savefig(CARTELLA_RISULTATI / "confronto_modelli.png", dpi=150)

# Grafico 2: pesi della logistica, con il segno (sopra zero spinge verso "guasto").
pesi = candidati["logistica"].coef_[0]
fig, ax = plt.subplots(figsize=(6.5, 3.8))
colori = ["#1f4e79" if p > 0 else "#b5543c" for p in pesi]
ax.barh(SENSORI, pesi, color=colori)
ax.axvline(0, color="black", linewidth=0.8)
for i, p in enumerate(pesi):
    ax.text(p + (0.03 if p >= 0 else -0.03), i, f"{p:+.2f}", va="center",
            ha="left" if p >= 0 else "right", fontsize=9)
ax.set_xlabel("peso nella somma (positivo = spinge verso guasto)")
ax.set_title("Quali sensori contano per la logistica")
ax.set_xlim(min(pesi.min(), 0) - 0.4, max(pesi.max(), 0) + 0.4)
fig.tight_layout()
fig.savefig(CARTELLA_RISULTATI / "pesi_logistica.png", dpi=150)

print("grafici salvati in", CARTELLA_RISULTATI)
