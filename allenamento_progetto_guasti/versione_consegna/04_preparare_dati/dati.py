"""Da file di sensori a X e y controllati (al posto dell'esercizio 2 del passo 3, già scritto).

Uso:
    from dati import unisci
    X_train, y_train = unisci(["palestra-dati-p4/d00.dat", "palestra-dati-p4/d05.dat"])
"""
import numpy as np
import pandas as pd

from etichette import etichette


def carica_x_y(percorso):
    """Legge un file senza intestazione, separato da spazi; restituisce X (righe, sensori) e y."""
    X = pd.read_csv(percorso, sep=r"\s+", header=None).to_numpy()
    y = etichette(percorso, len(X))
    return X, y


def unisci(percorsi):
    """Carica più file e li impila nello stesso ordine in X e in y; restituisce X e y controllati."""
    coppie = [carica_x_y(p) for p in percorsi]
    X = np.vstack([X_file for X_file, _ in coppie])
    y = np.concatenate([y_file for _, y_file in coppie])
    controlla_x_y(X, y)
    return X, y


def controlla_x_y(X, y):
    """Si ferma con un ValueError chiaro se X e y non hanno la forma giusta."""
    if X.ndim != 2:
        raise ValueError(f"X deve avere 2 dimensioni, ne ha {X.ndim}")
    if y.ndim != 1:
        raise ValueError(f"y deve avere 1 dimensione, ne ha {y.ndim}")
    if len(X) != len(y):
        raise ValueError(f"X ha {len(X)} righe ma y ne ha {len(y)}")
    valori = set(np.unique(y).tolist())
    if not valori <= {0, 1}:
        raise ValueError(f"y contiene valori diversi da 0 e 1: {sorted(valori - {0, 1})}")
