"""Baseline a soglia (scritta dal tutor, perché il passo 3 è stato saltato).

La regola di una persona: "se la pressione supera la soglia, è guasto".
La soglia si sceglie sull'allenamento; qui si misura sulla validazione.

Uso:
    from baseline import accuracy_baseline
    acc = accuracy_baseline(X_train, y_train, X_val, y_val)
"""
import numpy as np

COLONNA_PRESSIONE = 1  # la pressione è la seconda colonna di X


def prevedi_soglia(X, soglia):
    """1 (guasto) se la pressione supera la soglia, altrimenti 0."""
    return (X[:, COLONNA_PRESSIONE] > soglia).astype(int)


def scegli_soglia(X_train, y_train):
    """Prova 200 soglie sull'allenamento e tiene quella con l'accuracy più alta."""
    candidate = np.linspace(X_train[:, COLONNA_PRESSIONE].min(), X_train[:, COLONNA_PRESSIONE].max(), 200)
    accuratezze = [np.mean(prevedi_soglia(X_train, s) == y_train) for s in candidate]
    return candidate[int(np.argmax(accuratezze))]


def accuracy_baseline(X_train, y_train, X_val, y_val):
    """Sceglie la soglia sul train e restituisce l'accuracy sulla validazione."""
    soglia = scegli_soglia(X_train, y_train)
    return float(np.mean(prevedi_soglia(X_val, soglia) == y_val))
