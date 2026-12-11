"""Dati pronti per allenare (scritto dal tutor: è il passo 4 già fatto, chiuso in una funzione).

Uso:
    from pronti import dati_pronti
    X_train, X_val, y_train, y_val = dati_pronti()
"""
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from dati import unisci

CARTELLA_DATI = Path(__file__).parent / "palestra-dati-p5"  # funziona da qualsiasi cartella, anche col debugger
FILE_ALLENAMENTO = [CARTELLA_DATI / "d00.dat", CARTELLA_DATI / "d05.dat"]
SENSORI = ["temperatura", "pressione", "livello", "portata"]  # una colonna di X ciascuno
QUOTA_VALIDAZIONE = 0.2
SEME = 10


def dati_pronti():
    """Carica, divide (stratificato) e normalizza con lo scaler allenato solo sul train.

    Restituisce X_train, X_val, y_train, y_val. Il test (_te) resta chiuso fino al passo 6.
    """
    X, y = unisci(FILE_ALLENAMENTO)
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=QUOTA_VALIDAZIONE, random_state=SEME, stratify=y
    )
    scaler = StandardScaler().fit(X_train)
    return scaler.transform(X_train), scaler.transform(X_val), y_train, y_val
