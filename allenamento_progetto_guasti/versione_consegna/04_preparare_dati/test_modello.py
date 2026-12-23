import numpy as np
from sklearn.preprocessing import StandardScaler

X_train = np.array([[10.0], [20.0]])
X_test = np.array([[1000.0], [2000.0]])

# 1. Modo sbagliato: fit su train + test insieme, poi trasformo X_train
tutto = np.vstack([X_train, X_test])
scaler_sbagliato = StandardScaler().fit(tutto)
X_train_leak = scaler_sbagliato.transform(X_train)
print("Con trapelamento -> media X_train:", X_train_leak.mean().round(4))

# 2. Modo giusto: fit SOLO su X_train, poi trasformo X_train
scaler_giusto = StandardScaler().fit(X_train)
X_train_pulito = scaler_giusto.transform(X_train)
print("Senza trapelamento -> media X_train:", X_train_pulito.mean().round(4))
