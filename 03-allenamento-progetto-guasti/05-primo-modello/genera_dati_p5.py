# Genera i dati di allenamento del passo 5 (dati inventati, con la stessa forma di quelli veri).
# Differenza dal passo 4: il guasto sposta DUE sensori (temperatura e pressione), ciascuno di poco.
# Guardando un sensore solo il guasto si vede male; guardandoli insieme si vede meglio.
# Si lancia una volta sola, dalla cartella del passo: python3 genera_dati_p5.py
from pathlib import Path

import numpy as np

CARTELLA = Path(__file__).parent / "palestra-dati-p5"
MEDIE = np.array([120.4, 2705.0, 50.0, 0.25])   # temperatura, pressione, livello, portata
DEV = np.array([0.5, 25.0, 3.0, 0.02])          # il rumore normale di ogni sensore
SALTO_GUASTO = np.array([1.2, 1.2, 0.0, 0.0])   # di quanto sale ogni sensore nel guasto, in dev. standard

rng = np.random.default_rng(5)


def scrivi(nome, n_righe, inizio_guasto=None):
    """Scrive un file senza intestazione, valori separati da spazi."""
    dati = rng.normal(loc=MEDIE, scale=DEV, size=(n_righe, len(MEDIE)))
    if inizio_guasto is not None:
        dati[inizio_guasto:] += SALTO_GUASTO * DEV
    np.savetxt(CARTELLA / nome, dati, fmt="%.4f")


CARTELLA.mkdir(exist_ok=True)
scrivi("d00.dat", 500)                        # allenamento, normale
scrivi("d05.dat", 500, inizio_guasto=0)       # allenamento, guasto 5 dalla prima riga
scrivi("d00_te.dat", 960)                     # test, normale (si apre nel passo 6)
scrivi("d05_te.dat", 960, inizio_guasto=160)  # test, guasto 5 dal campione 160 (passo 6)
print("Scritti 4 file in", CARTELLA)
