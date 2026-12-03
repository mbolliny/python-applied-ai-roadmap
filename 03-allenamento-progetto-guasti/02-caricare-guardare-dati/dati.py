import random
random.seed(42)

with open("sensori_lungo.csv", "w") as f:
    f.write("tempo,temperatura,pressione,guasto\n")
    for t in range(1000):
        guasto = 1 if t >= 600 else 0
        deriva = (t - 600) if guasto else 0
        temperatura = 120 + random.gauss(0, 0.3) + 0.02 * deriva
        pressione = 2705 + random.gauss(0, 4) + 0.5 * deriva
        f.write(f"{t},{temperatura:.1f},{pressione:.0f},{guasto}\n")
