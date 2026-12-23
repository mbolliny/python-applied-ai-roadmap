'''
Verifica se due dizionari contengono le stesse chiavi

Scrivete una funzione dict_stesse_chiavi(d1, d2) che:

si aspetti come argomenti due dizionari;
restituisca True se i due dizionari contengono esattamente le stesse chiavi, False altrimenti.
Ad esempio:

diz_a = {'xx': 22, 'yy': 33, 'zz': 22}
diz_b = {'xx': 18, 'zz': 45, 'yy': 22}
print(dict_stesse_chiavi(diz_a, diz_b))
True
'''

def dict_stesse_chiavi(diz_a, diz_b):
    # per ogni chiave nel dizionario A e nel dizionario B
    for chiaveA in diz_a.keys():
        print("chiave da cercarre in B:", chiaveA)

        if not chiaveA in diz_b:
            return False

    return True

diz_a = {'xx': 22, 'yy': 33, 'zz': 22}
diz_b = {'xx': 18, 'hh': 45, 'zz': 22}
print(dict_stesse_chiavi(diz_a, diz_b))