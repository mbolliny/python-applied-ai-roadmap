import sys
from pathlib import Path
import pandas as pd

# input
percorso_file = pd.read_csv(sys.argv[1])


# Lettura e ispezione struttura
data_frame = pd.read_csv(percorso_file)
print(f"Forma dataset: {data_frame.shape}")
print(f"Colonne presenti: {list(data_frame.columns)}")
print(f"Tipi di dato:\n{data_frame.dtypes}")
# print(f"Prime 5 righe:\n{data_frame.head(5)}")

# creazione maschera
maschera_guasto = (data_frame["guasto"] == 1)

# calcolo numero di divisione
n_guasti = data_frame["guasto"].sum()
n_senza_guasto = len(data_frame) - n_guasti
print(f"Numero di guasti: {n_guasti}")
print(f"Numero senza guasti: {n_senza_guasto}")

# somme
somma_con_guasto = data_frame.loc[maschera_guasto, 'temperatura'].sum()
somma_senza_guasto = data_frame.loc[~maschera_guasto, 'temperatura'].sum()

# medie
print(f"Media temperature CON guasto: {round(somma_con_guasto / n_guasti, 2)}")
print(f"Media temperature SENZA guasto: {round(somma_senza_guasto / n_senza_guasto, 2)}")

# temp massima
print(f"massimo tra ke temperature CON guasto: {data_frame.loc[~maschera_guasto, 'temperatura'].max()}")

# allarmi
print(f"Numero totale di superamenti soglia: {(data_frame['temperatura'] > 121).sum()}")
print(f"Numero di falsi allarmi: {((data_frame['temperatura'] > 121) & (~maschera_guasto)).sum()}")
print(f"Numero di guasti persi: {((data_frame['temperatura'] <= 121) & (maschera_guasto)).sum()}")
