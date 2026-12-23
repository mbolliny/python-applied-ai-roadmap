'''
Popolare una lista di n elementi con i primi n multipli di 5 escludendo lo zero.
Dopo aver terminato l’inserimento visualizzare in output i valori della lista e il relativo indice.
'''

lista = []
n = 5
val = 4

for i in range(1, n, 1):
    multiplo = val * i
    lista.append(multiplo)

print(lista)