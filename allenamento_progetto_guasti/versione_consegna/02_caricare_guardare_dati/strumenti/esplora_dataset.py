"""Mostra le caratteristiche principali di un file del Tennessee Eastman.

Uso, da terminale:
    python3 esplora_dataset.py percorso/del/file

Funziona con i formati più diffusi del dataset:
- file .dat del benchmark classico: numeri separati da spazi, senza intestazione;
- file .csv con intestazione (per esempio la versione su Kaggle, con le colonne
  faultNumber, simulationRun, sample, xmeas_1 ... xmv_11).

Non modifica il file: lo legge e basta.
"""

import os
import sys

import pandas as pd

# Nel Tennessee Eastman ci sono 41 misure (XMEAS) e 11 variabili manipolate (XMV).
N_MISURE = 41
N_MANIPOLATE = 11
NOMI_STANDARD = [f"xmeas_{i}" for i in range(1, N_MISURE + 1)] + [
    f"xmv_{i}" for i in range(1, N_MANIPOLATE + 1)
]
# Nomi tipici delle colonne che non sono sensori ma etichette o contatori.
COLONNE_ETICHETTA = ["faultnumber", "fault", "guasto", "label", "classe"]
RIGHE_DA_MOSTRARE = 5


def titolo(testo):
    print(f"\n=== {testo} ===")


def guarda_righe_grezze(percorso, n=3):
    """Restituisce le prime n righe del file così come sono scritte (come head)."""
    righe = []
    with open(percorso, encoding="utf-8", errors="replace") as f:
        for _ in range(n):
            riga = f.readline()
            if not riga:
                break
            righe.append(riga.rstrip("\n"))
    return righe


def capisci_formato(prima_riga):
    """Dalla prima riga deduce separatore e presenza dell'intestazione."""
    separatore = "," if "," in prima_riga else r"\s+"
    # Se nella prima riga ci sono lettere (a parte la 'e' dei numeri tipo 1e-3),
    # quasi sicuramente sono i nomi delle colonne.
    senza_numeri = prima_riga.lower().replace("e-", "").replace("e+", "").replace("nan", "")
    ha_intestazione = any(c.isalpha() for c in senza_numeri)
    return separatore, ha_intestazione


def carica(percorso):
    """Carica il file con i parametri dedotti dalla prima riga."""
    prima = guarda_righe_grezze(percorso, 1)
    if not prima:
        raise ValueError(f"Il file {percorso} è vuoto.")
    separatore, ha_intestazione = capisci_formato(prima[0])
    df = pd.read_csv(percorso, sep=separatore, header=0 if ha_intestazione else None)
    # Senza intestazione e con 52 colonne: sono quasi certamente le 52 variabili standard.
    if not ha_intestazione and df.shape[1] == len(NOMI_STANDARD):
        df.columns = NOMI_STANDARD
    return df, separatore, ha_intestazione


def colonne_etichetta(df):
    """Le colonne che sembrano etichette o contatori, non sensori."""
    trovate = []
    for col in df.columns:
        nome = str(col).lower()
        if any(chiave in nome for chiave in COLONNE_ETICHETTA + ["simulationrun", "sample"]):
            trovate.append(col)
    return trovate


def main():
    if len(sys.argv) != 2:
        print("Uso: python3 esplora_dataset.py percorso/del/file")
        sys.exit(1)
    percorso = sys.argv[1]
    if not os.path.exists(percorso):
        print(f"Il file non esiste: {percorso}")
        sys.exit(1)
    if percorso.lower().endswith((".rdata", ".rda")):
        print("È un file R (.RData): pandas non lo legge. Va convertito prima in CSV "
              "(per esempio con la libreria pyreadr).")
        sys.exit(1)

    titolo("File")
    print(f"Percorso: {percorso}")
    print(f"Dimensione: {os.path.getsize(percorso) / 1_000_000:.1f} MB")
    print("Prime righe così come sono scritte:")
    for riga in guarda_righe_grezze(percorso):
        print("   ", riga[:120] + (" ..." if len(riga) > 120 else ""))

    df, separatore, ha_intestazione = carica(percorso)

    titolo("Formato dedotto")
    print(f"Separatore: {'virgola' if separatore == ',' else 'spazi'}")
    print(f"Intestazione: {'sì' if ha_intestazione else 'no (nomi assegnati dallo script se le colonne sono 52)'}")

    titolo("Forma")
    righe, colonne = df.shape
    print(f"Righe: {righe}   Colonne: {colonne}")
    if righe < colonne:
        print("ATTENZIONE: ci sono più colonne che righe. Il file potrebbe essere "
              "trasposto (sensori sulle righe invece che sulle colonne).")
    if colonne == 52:
        print("52 colonne: probabilmente 41 misure (xmeas) e 11 manipolate (xmv).")
    contatore = next((c for c in df.columns if str(c).lower() == "sample"), None)
    if contatore is not None:
        # Più simulazioni una dopo l'altra: la durata va contata per simulazione.
        print(f"Durata di una simulazione (un campione ogni 3 minuti): "
              f"{df[contatore].max() * 3 / 60:.1f} ore")
    else:
        print(f"Durata, se è un campione ogni 3 minuti: {righe * 3 / 60:.1f} ore")

    titolo("Colonne")
    nomi = [str(c) for c in df.columns]
    if len(nomi) > 12:
        print(", ".join(nomi[:6]) + ", ..., " + ", ".join(nomi[-6:]))
    else:
        print(", ".join(nomi))
    print("Tipi:", df.dtypes.value_counts().to_dict())

    titolo("Valori mancanti")
    mancanti = df.isna().sum()
    if mancanti.sum() == 0:
        print("Nessuno.")
    else:
        print(mancanti[mancanti > 0].sort_values(ascending=False).head(10).to_string())

    titolo("Etichette e contatori")
    speciali = colonne_etichetta(df)
    if not speciali:
        print("Nessuna colonna di etichetta: il tipo di guasto probabilmente "
              "si capisce dal nome del file (per esempio d01 = guasto 1).")
    for col in speciali:
        valori = df[col].nunique()
        print(f"{col}: {valori} valori diversi, da {df[col].min()} a {df[col].max()}")
        if valori <= 25:
            print(df[col].value_counts().sort_index().to_string())

    titolo(f"Prime {RIGHE_DA_MOSTRARE} righe (prime 6 colonne)")
    print(df.iloc[:RIGHE_DA_MOSTRARE, :6].to_string())

    titolo("Statistiche dei primi 5 sensori")
    sensori = [c for c in df.columns if c not in speciali]
    print(df[sensori[:5]].describe().round(3).to_string())


if __name__ == "__main__":
    main()
