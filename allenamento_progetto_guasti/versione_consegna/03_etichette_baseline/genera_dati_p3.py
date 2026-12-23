# Genera i dati di allenamento del passo 3 (dati inventati, con la stessa forma di quelli veri).
# Si lancia una volta sola: python3 genera_dati_p3.py
from pathlib import Path

import numpy as np

CARTELLA = Path("palestra-dati")
N_SENSORI = 6
SENSORE_GUASTO = 2      # solo questo sensore cambia quando c'è il guasto
SALTO_GUASTO = 4.0      # di quanto sale (il rumore normale è 2.0: la differenza è piccola apposta)

rng = np.random.default_rng(0)


def scrivi(nome, n_righe, inizio_guasto=None):
    """Scrive un file senza intestazione, valori separati da spazi."""
    dati = rng.normal(loc=100.0, scale=2.0, size=(n_righe, N_SENSORI))
    if inizio_guasto is not None:
        dati[inizio_guasto:, SENSORE_GUASTO] += SALTO_GUASTO
    np.savetxt(CARTELLA / nome, dati, fmt="%.4f")


CARTELLA.mkdir(exist_ok=True)
scrivi("d00.dat", 500)                      # allenamento, normale
scrivi("d05.dat", 500, inizio_guasto=0)     # allenamento, guasto 5 dalla prima riga
scrivi("d00_te.dat", 960)                   # test, normale
scrivi("d05_te.dat", 960, inizio_guasto=160)  # test, guasto 5 dal campione 160
print("Scritti 4 file in", CARTELLA)
