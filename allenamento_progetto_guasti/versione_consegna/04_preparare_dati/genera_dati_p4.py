# Genera i dati di allenamento del passo 4 (dati inventati, con la stessa forma di quelli veri).
# Si lancia una volta sola: python3 genera_dati_p4.py
from pathlib import Path

import numpy as np

CARTELLA = Path("palestra-dati-p4")
MEDIE = np.array([120.4, 2705.0, 50.0, 0.25])   # temperatura, pressione, livello, portata
DEV = np.array([0.5, 25.0, 3.0, 0.02])          # il rumore normale di ogni sensore
SENSORE_GUASTO = 1                              # solo la pressione cambia quando c'è il guasto
SALTO_GUASTO = 1.5                              # di quanto sale, in dev. standard del suo rumore

rng = np.random.default_rng(0)


def scrivi(nome, n_righe, inizio_guasto=None):
    """Scrive un file senza intestazione, valori separati da spazi."""
    dati = rng.normal(loc=MEDIE, scale=DEV, size=(n_righe, len(MEDIE)))
    if inizio_guasto is not None:
        dati[inizio_guasto:, SENSORE_GUASTO] += SALTO_GUASTO * DEV[SENSORE_GUASTO]
    np.savetxt(CARTELLA / nome, dati, fmt="%.4f")


CARTELLA.mkdir(exist_ok=True)
scrivi("d00.dat", 500)                        # allenamento, normale
scrivi("d05.dat", 500, inizio_guasto=0)       # allenamento, guasto 5 dalla prima riga
scrivi("d00_te.dat", 960)                     # test, normale
scrivi("d05_te.dat", 960, inizio_guasto=160)  # test, guasto 5 dal campione 160
print("Scritti 4 file in", CARTELLA)
