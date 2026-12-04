import sys
from pathlib import Path
import pandas as pd

# input
cartella_progetto = Path(__file__).parent
percorso_file = cartella_progetto / "dati/impianto.dat"
# percorso_file = cartella_progetto / "dati/impianto_rotto.dat"

# Lettura e ispezione struttura
SENSORI = ["temp_reattore", "press_reattore", "livello_separatore", "portata_alimentazione"]

'''# Lettura e ispezione struttura + aggiunta degli identifiatori di colonna
data_frame = pd.read_csv(percorso_file, sep=r"\s+", header=None, names=SENSORI)
print(f"Forma dataset: {data_frame.shape}")
print(f"Colonne presenti: {list(data_frame.columns)}")
print(f"Tipi di dato:\n{data_frame.dtypes}")
print(f"Prime 5 righe:\n{data_frame.head(5)}")

# identiifo buchi
print(f"Numero di Nan: \n{data_frame.isna().sum()}")
'''

df_sano = pd.read_csv("dati/impianto.dat", sep=r"\s+", header=None, names=SENSORI)
print("Mancanti file sano:\n", df_sano.isna().sum())

df_rotto = pd.read_csv("dati/impianto_rotto.dat", sep=r"\s+", header=None, names=SENSORI)
print("\nMancanti file rotto:\n", df_rotto.isna().sum())
