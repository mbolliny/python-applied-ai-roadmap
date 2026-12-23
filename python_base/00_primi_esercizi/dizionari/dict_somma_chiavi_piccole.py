'''
Scrivi una funzione dict_somma_chiavi_piccole(d, soglia) che:

accetti come argomenti un dizionario d con valori numerici e una chiave soglia;
restituisca la somma di tutti i valori associati a chiavi minori di soglia.
Si può assumere che i valori nel dizionario siano tutti numerici.
Se il dizionario è vuoto o non contiene chiavi minori di soglia la funzione deve restituire 0.

Per esempio:

d = {"Mario": 1000, "Gianna" : 8000, "Alberto": 4000}

print(dict_somma_chiavi_piccole(d, "Lucia"))
12000
'''

def dict_somma_chiavi_piccole(d, soglia):
    new_d = {}

    # verifico che la lista non sia vuota
    if not d:
        print("Il dizionario è vuoto")
        return False

    # scorrere dizionario
    for (chiave,valore) in d.items():
        print(chiave, ":", valore)

        # minore del rifermineto? -> aggiunto in nuovo dizionario
        if(valore <= soglia):
            new_d[chiave] = valore

    return new_d

d = {"Mario": 1000, "Gianna" : 8000, "Alberto": 4000}
print("dizionario iniziale", d)
soglia = 5000

d = dict_somma_chiavi_piccole(d, soglia)
print("dizionario finale", d)

