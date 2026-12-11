"""Divide i dati per il modello: allenamento, validazione e test.

Entrano i file etichettati (data/processed). Escono tre file in data/divisi,
da cui leggono la baseline e il modello: cosi' tutti lavorano sugli stessi dati.

La divisione e' PER SIMULAZIONE, non per riga: le righe della stessa
simulazione sono quasi uguali tra loro, quindi spezzarle tra allenamento e
validazione gonfierebbe i risultati della validazione (trapelamento).
Il test arriva gia' separato dal dataset: qui non si divide, si filtra soltanto.
"""

from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

# Percorsi calcolati dalla posizione dello script (src/02_preprocessing/prepara.py).
PROGETTO = Path(__file__).resolve().parent.parent.parent
PROCESSED = PROGETTO / "data" / "processed"
DIVISI = PROGETTO / "data" / "divisi"
FILE_TRAINING = PROCESSED / "tep_training_etichettato.csv.gz"
FILE_TEST = PROCESSED / "tep_test_etichettato.csv.gz"

# Scelte da motivare in decisioni.md: si cambiano solo qui.
GUASTI = [0, 1, 4, 5, 7]
SENSORI = ["xmeas_1", "xmv_3", "xmv_4", "xmv_10", "xmv_11"]  # xmv_3 serve alla baseline
QUOTA_VALIDAZIONE = 0.2   # un quinto delle simulazioni di ogni guasto
SEME = 42                 # fissato: la divisione deve essere sempre la stessa
N_SIMULAZIONI = None      # None = tutte. Un numero (es. 5) per provare in fretta.


def carica_dati(file_di_lavoro):
    """Apre il file etichettato e restituisce il dataframe."""
    # se il file manca (non e' su Git, va generato con gli script di preparazione) mi fermo subito
    if not file_di_lavoro.is_file():
        raise FileNotFoundError(f"file {file_di_lavoro.name} non trovato")

    return pd.read_csv(file_di_lavoro)


def filtra_guasto(dataframe, guasto):
    """Restituisce tutte le corse (simulazioni) relative a un singolo guasto."""
    maschera = dataframe["faultNumber"] == guasto
    dati_guasto = dataframe[maschera].copy()

    if dati_guasto.empty:
        raise ValueError(f"Nessuna riga trovata per il guasto {guasto}")

    return dati_guasto


def filtra_sensori(dataframe):
    """Restituisce il dataset mantenendo solo le colonne base e i sensori scelti."""
    colonne_base = ["faultNumber", "simulationRun", "sample", "guasto"]
    colonne_da_tenere = colonne_base + SENSORI

    return dataframe[colonne_da_tenere].copy()


def prepara_guasto(dataframe, guasto):
    """Un guasto, solo i sensori scelti, al massimo N_SIMULAZIONI simulazioni."""
    df_sensori = filtra_sensori(filtra_guasto(dataframe, guasto))
    if N_SIMULAZIONI is not None:
        # le simulazioni sono numerate da 1: tengo le prime N, per le prove veloci
        df_sensori = df_sensori[df_sensori["simulationRun"] <= N_SIMULAZIONI]
    return df_sensori


def dividi(dati_guasto):
    """Divide un guasto in allenamento e validazione, per simulazione."""
    # si dividono i NUMERI delle simulazioni, non le righe
    simulazioni = dati_guasto["simulationRun"].unique()
    sim_allenamento, sim_validazione = train_test_split(
        simulazioni, test_size=QUOTA_VALIDAZIONE, random_state=SEME
    )

    # isin: riporta le righe di ogni simulazione dalla parte dove e' finita
    allenamento = dati_guasto[dati_guasto["simulationRun"].isin(sim_allenamento)]
    validazione = dati_guasto[dati_guasto["simulationRun"].isin(sim_validazione)]

    # controllo sulle righe vere: nessuna simulazione in tutti e due gli insiemi
    in_comune = set(allenamento["simulationRun"]) & set(validazione["simulationRun"])
    if in_comune:
        raise ValueError(f"Simulazioni in allenamento e validazione insieme: {sorted(in_comune)}")

    return allenamento, validazione


def salva(dataframe, nome_file):
    """Salva un insieme in data/divisi."""
    DIVISI.mkdir(parents=True, exist_ok=True)
    dataframe.to_csv(DIVISI / nome_file, index=False)


def stampa_riassunto(nome, dataframe):
    """Una riga per insieme: righe e quota di guasti."""
    quota_guasti = dataframe["guasto"].mean()
    print(f"{nome}: {len(dataframe)} righe, {quota_guasti:.1%} di guasti")


def main():
    # carico i dati
    training = carica_dati(FILE_TRAINING)
    test = carica_dati(FILE_TEST)

    parti_allenamento = []
    parti_validazione = []
    parti_test = []

    # scorro ogni guasto: divido il training, tengo il test cosi' com'e'
    for guasto in GUASTI:
        allenamento, validazione = dividi(prepara_guasto(training, guasto))
        parti_allenamento.append(allenamento)
        parti_validazione.append(validazione)
        parti_test.append(prepara_guasto(test, guasto))

    # rimetto i guasti uno sotto l'altro
    allenamento = pd.concat(parti_allenamento, ignore_index=True)
    validazione = pd.concat(parti_validazione, ignore_index=True)
    test = pd.concat(parti_test, ignore_index=True)

    salva(allenamento, "tep_allenamento.csv.gz")
    salva(validazione, "tep_validazione.csv.gz")
    salva(test, "tep_test.csv.gz")

    print(f"Guasti: {GUASTI}   Sensori: {SENSORI}")
    print(f"Quota validazione: {QUOTA_VALIDAZIONE}   Seme: {SEME}\n")
    stampa_riassunto("allenamento", allenamento)
    stampa_riassunto("validazione", validazione)
    stampa_riassunto("test", test)
    print(f"\nSalvati in {DIVISI}")


if __name__ == "__main__":
    main()
