from dati import unisci
import numpy as np
from sklearn.model_selection import train_test_split

SEME = 10
X, y = unisci(["palestra-dati-p4/d00.dat", "palestra-dati-p4/d05.dat"])
print(y.sum())

# divisione di un array
X_train, X_val, y_train, y_val = train_test_split(
    X, y,
    test_size=0.2,
    random_state=SEME,
    stratify=y
)


from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
scaler.fit(X_train)

X_train_norm = scaler.transform(X_train)
X_val_norm = scaler.transform(X_val)

print(X_train_norm[:3])
print(X_val_norm[:3])
