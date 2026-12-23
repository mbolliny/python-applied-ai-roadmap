"""Passo 5, blocco 1 di 2: scegliere lo studente (modello + valori) sulla VALIDAZIONE.

Cosa fa, in ordine:
  1. carica i dati già pronti (train e validazione; il TEST non entra qui);
  2. costruisce la griglia: tanti "studenti" = tipo di modello + il valore della sua manopola;
  3. allena ogni studente SOLO sul train e misura accuracy su train e su validazione;
  4. applica la regola di scelta (scritta qui sotto, prima di guardare i risultati);
  5. stampa la tabella, salva il vincitore in risultati/scelta.json e un grafico.

Si lancia da terminale, dalla cartella del passo:  python3 scegli.py
(Prima, una volta sola:  python3 genera_dati_p5.py)

Nel progetto vero cambia solo carica_dati(): al posto di dati_pronti() si leggono i file
normalizzati (allenamento e validazione) e si separano X e y.
"""
import json
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.tree import DecisionTreeClassifier

from baseline import accuracy_baseline
from pronti import dati_pronti

warnings.filterwarnings("ignore", category=ConvergenceWarning)  # la rete grande avvisa che non ha finito

# ---------------------------------------------------------------------------
# DECISIONI TUE (le scrivi prima di guardare la tabella; vanno anche in decisioni.md)
# ---------------------------------------------------------------------------
MARGINE_BASELINE = 0.03   # filtro 1: la validazione deve superare la baseline di almeno 3 punti
SOGLIA_DIVARIO = 0.10     # filtro 2: train meno validazione al massimo 10 punti (allarme overfitting)
PARITA = 0.03             # classifica: entro 3 punti dal migliore si considera parità -> vince il più semplice

# La griglia: per ogni tipo, i valori della sua manopola, dal più semplice al più complesso.
# albero: profondità (None = nessun limite); rete: neuroni in un solo strato; logistica: niente.
GRIGLIA = {
    "logistica": [None],
    "albero": [1, 2, 3, 5, 8, None],
    "rete": [8, 16, 32, 64, 128],
}
SEME = 0
MAX_EPOCHE = 3000
ORDINE_TIPI = ["logistica", "albero", "rete"]   # dal più semplice al più complesso

CARTELLA_RISULTATI = Path(__file__).parent / "risultati"


def carica_dati():
    """Restituisce X_train, X_val, y_train, y_val (il test resta chiuso)."""
    return dati_pronti()


def crea_modello(tipo, valore):
    """Un modello NON allenato, con il valore della manopola e il resto fisso."""
    if tipo == "logistica":
        return LogisticRegression()
    if tipo == "albero":
        return DecisionTreeClassifier(max_depth=valore, random_state=SEME)
    if tipo == "rete":
        return MLPClassifier(hidden_layer_sizes=(valore,), max_iter=MAX_EPOCHE, random_state=SEME)
    raise ValueError(f"tipo di modello sconosciuto: {tipo}")


def nome(tipo, valore):
    """Nome leggibile per la tabella, per esempio 'albero 3' o 'rete 32'."""
    return tipo if valore is None and tipo == "logistica" else f"{tipo} {valore if valore is not None else 'libero'}"


def semplicita(studente):
    """Chiave per ordinare dal più semplice al più complesso: prima il tipo, poi la posizione nella griglia."""
    return (ORDINE_TIPI.index(studente["tipo"]), GRIGLIA[studente["tipo"]].index(studente["valore"]))


def allena_tutti(X_train, X_val, y_train, y_val):
    """Per ogni studente: fit sul TRAIN, score su train e su validazione."""
    studenti = []
    for tipo, valori in GRIGLIA.items():
        for valore in valori:
            modello = crea_modello(tipo, valore)
            modello.fit(X_train, y_train)                       # allenare SOLO sul train
            studenti.append({
                "nome": nome(tipo, valore), "tipo": tipo, "valore": valore,
                "train": modello.score(X_train, y_train),       # sugli esercizi già visti
                "val": modello.score(X_val, y_val),             # su esercizi nuovi: è il voto
            })
    return studenti


# ---------------------------------------------------------------------------
# LA REGOLA DI SCELTA (tua): due filtri e una classifica
# ---------------------------------------------------------------------------
def scegli(studenti, acc_baseline):
    """Segna per ogni studente se passa i filtri, e restituisce il vincitore (o None)."""
    for s in studenti:
        s["divario"] = s["train"] - s["val"]
        s["passa_baseline"] = s["val"] >= acc_baseline + MARGINE_BASELINE   # filtro 1
        s["passa_divario"] = s["divario"] <= SOGLIA_DIVARIO                 # filtro 2
        s["resta"] = s["passa_baseline"] and s["passa_divario"]

    rimasti = [s for s in studenti if s["resta"]]
    if not rimasti:
        return None

    migliore = max(s["val"] for s in rimasti)                               # classifica: validazione più alta
    a_pari = [s for s in rimasti if s["val"] >= migliore - PARITA]          # chi è entro la parità
    return min(a_pari, key=semplicita)                                      # tra loro, il più semplice


# ---------------------------------------------------------------------------
# Tabella e grafico (contorno)
# ---------------------------------------------------------------------------
def tabella(studenti, acc_baseline, vincitore):
    righe = [f"baseline (validazione): {acc_baseline:.3f}",
             f"filtro 1: val >= baseline + {MARGINE_BASELINE}   filtro 2: divario <= {SOGLIA_DIVARIO}   parità: {PARITA}",
             "",
             f"{'studente':16s} {'train':>6s} {'val':>6s} {'divario':>8s}  esito"]
    for s in studenti:
        if not s["passa_baseline"]:
            esito = "fuori: non batte la baseline di abbastanza"
        elif not s["passa_divario"]:
            esito = "fuori: divario troppo grande (overfitting)"
        elif vincitore is not None and s["nome"] == vincitore["nome"]:
            esito = "VINCITORE"
        else:
            esito = "resta, ma non vince"
        righe.append(f"{s['nome']:16s} {s['train']:6.3f} {s['val']:6.3f} {s['divario']:+8.3f}  {esito}")
    return "\n".join(righe)


def grafico(studenti, acc_baseline, vincitore, percorso):
    nomi = [s["nome"] for s in studenti]
    x = np.arange(len(studenti))
    colori = []
    for s in studenti:
        if vincitore is not None and s["nome"] == vincitore["nome"]:
            colori.append("#2e8b57")
        elif s["resta"]:
            colori.append("#1f4e79")
        else:
            colori.append("#a0a0a0")
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(x - 0.2, [s["train"] for s in studenti], 0.4, color="#cfdcec", label="allenamento (già visti)")
    ax.bar(x + 0.2, [s["val"] for s in studenti], 0.4, color=colori)
    ax.axhline(acc_baseline, color="firebrick", linestyle="--", label=f"baseline ({acc_baseline:.3f})")
    ax.axhline(acc_baseline + MARGINE_BASELINE, color="firebrick", linestyle=":", alpha=0.6,
               label="baseline + margine")
    ax.set_xticks(x, nomi, rotation=45, ha="right")
    ax.set_ylim(0.5, 1.05)
    ax.set_ylabel("accuracy")
    ax.set_title("Validazione: verde = vincitore, blu = resta, grigio = fuori")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=3, fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(percorso, dpi=150)


def main():
    X_train, X_val, y_train, y_val = carica_dati()
    acc_baseline = accuracy_baseline(X_train, y_train, X_val, y_val)

    studenti = allena_tutti(X_train, X_val, y_train, y_val)
    vincitore = scegli(studenti, acc_baseline)

    CARTELLA_RISULTATI.mkdir(exist_ok=True)
    testo = tabella(studenti, acc_baseline, vincitore)
    print(testo)
    (CARTELLA_RISULTATI / "scelta.txt").write_text(testo + "\n")
    grafico(studenti, acc_baseline, vincitore, CARTELLA_RISULTATI / "scelta.png")

    if vincitore is None:
        print("\nNessuno studente passa i filtri: è un risultato, da scrivere in decisioni.md.")
        return
    scelta = {k: vincitore[k] for k in ("tipo", "valore", "train", "val")}
    scelta["baseline"] = acc_baseline
    (CARTELLA_RISULTATI / "scelta.json").write_text(json.dumps(scelta, indent=2))
    print(f"\nVincitore: {vincitore['nome']}  (val {vincitore['val']:.3f}). Salvato in risultati/scelta.json")


if __name__ == "__main__":
    main()
