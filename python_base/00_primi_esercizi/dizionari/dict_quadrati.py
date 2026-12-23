'''
Scrivete una funzione dict_quadrati(n) che:

si aspetti come argomento un numero intero non negativo
- sollevi un'eccezione TypeError se l’argomento non è un intero;
- sollevi un'eccezione ValueError se l’argomento è negativo;

crei e restituisca un dict che ha come chiavi gli interi da 1 a n (inclusi),
in cui alla chiave i è associato il valore i^2, per i che va da 1 a n.

d = dict_quadrati(4) deve assegnare a d il dict {1: 1, 2: 4, 3: 9, 4: 16}.

Se l’argomento è 0 deve essere restituito il dict vuoto.

d = dict_quadrati(4)
print(d)
d = dict_quadrati(10)
print(d)
{1: 1, 2: 4, 3: 9, 4: 16}
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 10: 100}
'''

dict = {}
n = int(input("Inserire numero di valori: "))

for i in range(1, n+1):
    dict[str(i)] = pow(i,2)

# print("dizionario", dict)

for (chiave, valore) in dict.items():
    print(chiave, ":", valore)

