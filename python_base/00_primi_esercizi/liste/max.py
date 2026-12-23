'''
Scrivi un programma che chieda due numeri all'utente tramite la funzione input e mostri il più grande tra i due utilizzando la funzione print.
Per quanto Python disponga di una funzione max(), siete invitati ad utilizzare le istruzioni istruzioni if, elif ed else per la scrittura dell'algoritmo.
'''

# versione 1
val1 = input("val1: ")
val2 = input("val2: ")

if(val1 > val2):
	max = val1
else:
	max = val2

print("il massimo è:", max)

# versione 2
max = print(max(input("val1: "), input("val2: ") ) )