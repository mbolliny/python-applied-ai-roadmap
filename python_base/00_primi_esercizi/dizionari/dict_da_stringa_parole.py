'''Scrivete una funzione dict_da_stringa_parole(stringa) che:

si aspetti come argomento una stringa costituita da un numero pari di parole, separate da spazi;
crei e restituisca un dict, ottenuto prendendo le parole di posto pari (iniziando da 0) come chiavi, e le parole di posto dispari come valori.
Una stringa s può essere spezzata in porzioni in corrispondenza degli spazi attraverso il metodo s.split(), che restituisce una lista in cui ciascun elemento è una delle porzioni della stringa s delimitate da spazi.

Ad esempio, l’istruzione

s = dict_da_stringa_parole("dog cane cat gatto mouse topo") deve assegnare a s il dict {'dog': 'cane', 'cat': 'gatto', 'mouse': 'topo'}.

Se la stringa non contiene alcuna parola la funzione deve restituire un dict vuoto.

d = dict_da_stringa_parole("dog cane cat gatto mouse topo")
print(d)
d = dict_da_stringa_parole("123 numero_grande 8 numero_piccolo")
print(d)
{'dog': 'cane', 'cat': 'gatto', 'mouse': 'topo'}
{'123': 'numero_grande', '8': 'numero_piccolo'}
'''

def dict_da_stringa_parole(parole):
    # divido elementi pari e dispari
    i = 0

    for parola in parole:

        # verifico pari o dispari
        if i % 2 == 0:
            chiave = parola
            diz[chiave] = None
        else:
            valore = parola
            diz[chiave] = valore

        i += 1  # aumento contatore

    return diz


# MAIN
stringa = "dog cane cat gatto mouse topo"
diz = {}

# separo le parole
parole = stringa.split()
print("stringa spezzata:", parole)

# verifico sia vuoto
if parole:
    diz = dict_da_stringa_parole(parole)
    print("dizionario", diz)
else:
   print("dizionario vuoto", diz)






