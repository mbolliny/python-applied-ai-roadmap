"""Etichette dal nome del file (al posto dell'esercizio 1 del passo 3, già scritto).

d00 = normale, dXX = guasto XX. Nei file di allenamento il guasto c'è dalla prima riga;
nei file di test (_te) le prime 160 righe sono normali e il guasto parte dalla riga 160.
"""
from pathlib import Path

import numpy as np

INIZIO_GUASTO_TEST = 160  # nei file _te il guasto entra dopo le prime 160 righe


def etichette(nome_file, n_righe):
    """Restituisce un array di 0 (normale) e 1 (guasto) lungo n_righe, ricavato dal nome del file."""
    nome = Path(nome_file).stem          # "palestra-dati-p4/d05_te.dat" -> "d05_te"
    numero = nome[1:3]
    if not nome.startswith("d") or not numero.isdigit():
        raise ValueError(f"Nome file non riconosciuto: {nome_file} (atteso tipo d05.dat o d05_te.dat)")

    guasto = int(numero)
    di_test = nome.endswith("_te")

    if guasto == 0:
        return np.zeros(n_righe, dtype=int)
    if di_test:
        if n_righe <= INIZIO_GUASTO_TEST:
            raise ValueError(f"{nome_file}: {n_righe} righe, ne servono più di {INIZIO_GUASTO_TEST}")
        normali = np.zeros(INIZIO_GUASTO_TEST, dtype=int)
        guasti = np.ones(n_righe - INIZIO_GUASTO_TEST, dtype=int)
        return np.concatenate([normali, guasti])
    return np.ones(n_righe, dtype=int)
