"""Una regola banale a soglia su un sensore. La soglia viene presa dai dati di training e applicata ai dati di test.
I dati di test a quali è stata applicata la soglia vengono conforontati con gli stessi dati di test etichettati 
(src/00_dataload/etichette.py) per calcolare le metriche di classificazione.

MODIFICHE rispetto alla versione del chimico (Matteo, 10 dicembre), tutte segnate con "MODIFICA":
1. I file non sono piu' training e test interi: arrivano da src/02_preprocessing/prepara.py,
   che divide per simulazione in allenamento, validazione e test (cartella data/divisi).
2. Si legge anche la validazione e se ne stampano le metriche, accanto a training e test.
3. Il messaggio di errore del file mancante nomina prepara.py.
La logica della regola (limiti, K, sensore, metriche) NON e' cambiata."""

from pathlib import Path
import pandas as pd

# Percorsi calcolati dalla posizione dello script: funzionano su qualsiasi computer.
PROGETTO = Path(__file__).resolve().parent.parent.parent
# MODIFICA 1: i file vengono da prepara.py (data/divisi), gia' divisi per simulazione.
DIVISI = PROGETTO / "data" / "divisi"
FILE_TRAINING = DIVISI / "tep_allenamento.csv.gz"
FILE_VALIDAZIONE = DIVISI / "tep_validazione.csv.gz"  # MODIFICA 2: nuovo file
FILE_TEST = DIVISI / "tep_test.csv.gz"

#Scelte della baseline da motivare in decisioni.md: si cambiano solo qui.
GUASTI = [1, 4, 5, 7]  #Guasti fase binaria, 0 aggiunto dal filtro
SENSORE = "xmv_3"   #Scelto sul training, recall più alto e meno falsi allarmi di xmv_9.
K = 3     # limiti = media ± K deviazioni standard del normale
COLONNA_ETICHETTA = "guasto"  # 0 = normale, 1 = guasto
# Anche il sensore: un nome sbagliato in SENSORE si scopre subito, non a metà script.
COLONNE_NECESSARIE = ["faultNumber", SENSORE, COLONNA_ETICHETTA]

def carica(percorso: Path) -> pd.DataFrame:
    """Legge il file etichettato, errore se manca."""
    # I file etichettati non sono su Git: vanno generati con gli script di src/00_dataload.
    if not percorso.is_file():
        raise FileNotFoundError(
            f"{percorso.name} non trovato in {percorso.parent}. "
            "Generalo con prepara.py."  # MODIFICA 3: prima nominava preparazione_dati.py ed etichette.py
        )
    return pd.read_csv(percorso)


def verifica_colonne(dati: pd.DataFrame, colonne_necessarie: list[str]) -> None:
    """Verifica che il DataFrame abbia le colonne necessarie, errore se manca."""
    # Meglio un errore chiaro qui che un KeyError confuso più avanti.
    mancanti = set(colonne_necessarie) - set(dati.columns)  # insieme vuoto = False, pieno = True
    if mancanti:
        raise ValueError(f"Colonne mancanti nel file: {sorted(mancanti)}")


def filtra_guasti(dati: pd.DataFrame, guasti: list[int]) -> pd.DataFrame:
    """Tiene solo il normale (0) e i guasti scelti."""
    # Un guasto inesistente non dà errore nel filtro, solo meno righe: meglio fermarsi.
    guasti_inesistenti = set(guasti) - set(dati["faultNumber"].unique())
    if guasti_inesistenti:
        raise ValueError(f"Guasti richiesti non presenti nel file: {sorted(guasti_inesistenti)}")
    # Lo 0 serve sempre: senza normale non ci sono limiti né falsi allarmi.
    return dati[dati["faultNumber"].isin([0] + guasti)]

def calcola_limiti(training: pd.DataFrame, sensore: str, k: float, colonna_etichetta: str) -> tuple[float, float]:
    """Calcola i limiti di soglia sul sensore dai dati di training normali"""
    # Solo righe normali: i limiti descrivono l'impianto sano, il guasto è ciò che ne esce.
    dataframe_normale = training[training[colonna_etichetta] == 0]
    media = dataframe_normale[sensore].mean()
    std = dataframe_normale[sensore].std()
    # Due lati: un guasto può spostare il sensore in su o in giù (es. le oscillazioni del guasto 5).
    return media - k * std, media + k * std  # limite inferiore, limite superiore

def applica_regola(dati: pd.DataFrame, sensore: str, limiti: tuple[float, float]) -> pd.Series:
    """Confronta se i valori sono fuori dai limiti(1) o dentro(0)"""
    inferiore, superiore = limiti
    # astype(int): previsioni nello stesso formato 0/1 dell'etichetta, così si possono confrontare.
    return ((dati[sensore] < inferiore) | (dati[sensore] > superiore)).astype(int)  # 1 = guasto, 0 = normale   

def valuta(y_vero: pd.Series, y_previsto: pd.Series) -> dict[str, float]:
    """Conta falsi allarmi e guasti persi. Calcola accuracy, precision e recall"""
    # Conteggi a mano invece di sklearn: ogni numero si sa spiegare.
    guasti_presi = ((y_vero == 1) & (y_previsto == 1)).sum()
    normali_riconosciuti = ((y_vero == 0) & (y_previsto == 0)).sum()
    falsi_allarmi = ((y_vero == 0) & (y_previsto == 1)).sum()
    guasti_persi = ((y_vero == 1) & (y_previsto == 0)).sum()

    # Da sola inganna: con molte righe di guasto, "sempre guasto" ha già un'accuracy alta.
    accuracy = (guasti_presi + normali_riconosciuti) / len(y_vero)
    
    # Una regola che non dà mai allarmi non deve far fermare lo script con una divisione per zero.
    if guasti_presi + falsi_allarmi == 0:
        precision = 0.0
    else:
        precision = guasti_presi / (guasti_presi + falsi_allarmi)
    # Nessuna protezione: nei file ci sono sempre righe con guasto, quindi il denominatore non è mai 0.
    recall = guasti_presi / (guasti_presi + guasti_persi)

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "falsi_allarmi": falsi_allarmi,
        "guasti_persi": guasti_persi,
    }

def stampa_risultati(nome: str, risultati: dict[str, float]) -> None:
    """Stampa le metriche per training o test."""
    print(f"=== {nome} ===")
    print(f"  accuracy:      {risultati['accuracy']:.3f}")
    print(f"  precision:     {risultati['precision']:.3f}")
    print(f"  recall:        {risultati['recall']:.3f}")
    # :.0f perché sono conteggi di righe, non frazioni.
    print(f"  falsi allarmi: {risultati['falsi_allarmi']:.0f}")
    print(f"  guasti persi:  {risultati['guasti_persi']:.0f}\n")

def main():
    # carico e controllo
    training = carica(FILE_TRAINING)
    validazione = carica(FILE_VALIDAZIONE)  # MODIFICA 2
    test = carica(FILE_TEST)
    verifica_colonne(training, COLONNE_NECESSARIE)
    verifica_colonne(validazione, COLONNE_NECESSARIE)  # MODIFICA 2
    verifica_colonne(test, COLONNE_NECESSARIE)

    # tengo solo normale e guasti scelti
    training = filtra_guasti(training, GUASTI)
    validazione = filtra_guasti(validazione, GUASTI)  # MODIFICA 2
    test = filtra_guasti(test, GUASTI)

    # i limiti si imparano SOLO dal training
    limiti = calcola_limiti(training, SENSORE, K, COLONNA_ETICHETTA)

    # la regola guarda solo il sensore: l'etichetta non entra
    previsioni_training = applica_regola(training, SENSORE, limiti)
    previsioni_validazione = applica_regola(validazione, SENSORE, limiti)  # MODIFICA 2
    previsioni_test = applica_regola(test, SENSORE, limiti)

    # l'etichetta serve solo qui, per correggere
    metriche_training = valuta(training[COLONNA_ETICHETTA], previsioni_training)
    metriche_validazione = valuta(validazione[COLONNA_ETICHETTA], previsioni_validazione)  # MODIFICA 2
    metriche_test = valuta(test[COLONNA_ETICHETTA], previsioni_test)

    # riferimento: una "regola" che dice sempre guasto, per vedere quanto inganna l'accuracy
    sempre_guasto_test = valuta(test[COLONNA_ETICHETTA], pd.Series(1, index=test.index))

    # output: prima le scelte, poi i risultati
    print(f"Guasti: {GUASTI}   Sensore: {SENSORE}   K: {K}")
    print(f"Limiti dal training: {limiti[0]:.3f} - {limiti[1]:.3f}\n")
    stampa_risultati("training", metriche_training)
    stampa_risultati("validazione", metriche_validazione)  # MODIFICA 2
    stampa_risultati("test", metriche_test)
    stampa_risultati("test, sempre guasto (riferimento)", sempre_guasto_test)

if __name__ == "__main__":
    main()