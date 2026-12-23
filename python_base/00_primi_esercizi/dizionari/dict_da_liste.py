'''
Scrivi una funzione dict_da_liste(k_list, v_list) che:

accetti come argomenti due liste k_list e v_list di uguale lunghezza;
restituisca un dict le cui chiavi sono prese dagli elementi di k_list e i cui valori sono presi dagli elementi di v_list.
L’elemento v_list[0] sarò associato alla chiave k_list[0],l’elemento v_list[1] sarà associato alla chiave k_list[1] e così via.
Per esempio:

print(dict_da_liste(["cat", "dog", "mouse"],
                    ["gatto", "cane", "topo"]))
{'cat': 'gatto', 'dog': 'cane', 'mouse': 'topo'}

'''

def dict_da_liste(k_list, v_list):
    diz = {}

    for i in range(len(k_list)):
        chiave = k_list[i]
        valore = v_list[i]
        diz[chiave] = valore

    return diz

k_list = ["cat", "dog", "mouse"]
v_list = ["gatto", "cane", "topo"]
dizionario = dict_da_liste(k_list, v_list)
print(dizionario)




