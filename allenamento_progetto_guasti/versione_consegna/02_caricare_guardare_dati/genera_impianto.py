import random

random.seed(7)
INIZIO_GUASTO = 160  # guasto dopo 8 ore, un campione ogni 3 minuti
N_CAMPIONI = 480
BUCHI = {55, 56, 201, 333, 334, 335}  # campioni in cui la portata non risponde

def riga(t, sensori_attivi=4):
    dentro = t >= INIZIO_GUASTO
    d = (t - INIZIO_GUASTO) if dentro else 0
    temp = 120.4 + random.gauss(0, 0.05) + 0.004 * d
    press = 2705 + random.gauss(0, 5) + 0.15 * d
    livello = 50 + random.gauss(0, 1.0)
    portata = 0.25 + random.gauss(0, 0.01) - (0.0004 * d)
    valori = [
        f"{temp:.3f}",
        f"{press:.1f}",
        f"{livello:.2f}",
        "NaN" if t in BUCHI else f"{portata:.4f}"
    ]
    return " ".join(valori[:sensori_attivi]) + "\n"

with open("impianto.dat", "w") as f:
    for t in range(N_CAMPIONI):
        f.write(riga(t))

with open("impianto_rotto.dat", "w") as f:
    for t in range(N_CAMPIONI):
        f.write(riga(t, sensori_attivi=3))
