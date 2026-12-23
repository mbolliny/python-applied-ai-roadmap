from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Caricamento dati
cartella_progetto = Path(__file__).parent
percorso_sano = cartella_progetto / "dati/impianto.dat"
SENSORI = ["temp_reattore", "press_reattore", "livello_separatore", "portata_alimentazione"]

df = pd.read_csv(percorso_sano, sep=r"\s+", header=None, names=SENSORI)
df["ore"] = df.index * 3 / 60
df["guasto"] = (df.index >= 160).astype(int)  # 0 prima delle 8h, 1 dopo le 8h

cartella_risultati = cartella_progetto / "risultati"
cartella_risultati.mkdir(exist_ok=True)

# 2. Generazione grafici diagnostici
for colonna in SENSORI:
    # Due riquadri impilati (sopra il sensore, sotto lo scalino del guasto)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True, gridspec_kw={"height_ratios": [3, 1]})

    # --- RIQUADRO SUPERIORE: Segnale, Media Mobile, Canale Min/Max ---
    # Grezzo in trasparenza per vedere il rumore
    ax1.plot(df["ore"], df[colonna], color="steelblue", alpha=0.35, label="Segnale grezzo")

    # Media mobile (rolling window di 15 campioni = 45 min) -> pulisce il rumore e mostra il trend
    media_mobile = df[colonna].rolling(window=15, min_periods=1).mean()
    ax1.plot(df["ore"], media_mobile, color="navy", linewidth=2, label="Media mobile (45 min)")

    # Canale di oscillazione (Min e Max mobili su 45 min)
    rolling_min = df[colonna].rolling(window=15, min_periods=1).min()
    rolling_max = df[colonna].rolling(window=15, min_periods=1).max()
    ax1.fill_between(df["ore"], rolling_min, rolling_max, color="steelblue", alpha=0.15, label="Canale Min-Max")

    # Baseline sana (media calcolata SOLO sulle prime 8 ore) e soglia massima sana
    sano = df.loc[df["guasto"] == 0, colonna]
    ax1.axhline(sano.mean(), color="green", linestyle=":", linewidth=1.5, label=f"Media sana ({sano.mean():.2f})")
    ax1.axhline(sano.max(), color="orange", linestyle="-.", linewidth=1.2, label=f"Max sano ({sano.max():.2f})")

    ax1.axvline(8.0, linestyle="--", color="red")
    ax1.set_ylabel(colonna)
    ax1.set_title(f"Diagnostica ML: {colonna}")
    ax1.legend(loc="upper left", fontsize=8, ncol=2)

    # --- RIQUADRO INFERIORE: Target binario (0 / 1) ---
    ax2.step(df["ore"], df["guasto"], where="post", color="red", linewidth=2, label="Target guasto (0=Sano, 1=Guasto)")
    ax2.fill_between(df["ore"], df["guasto"], step="post", color="red", alpha=0.15)
    ax2.axvline(8.0, linestyle="--", color="red")
    ax2.set_yticks([0, 1])
    ax2.set_ylabel("Stato")
    ax2.set_xlabel("Tempo (ore)")
    ax2.legend(loc="upper left", fontsize=8)

    fig.tight_layout()
    fig.savefig(cartella_risultati / f"diagnostica_{colonna}.png", dpi=150)
    plt.close(fig)
