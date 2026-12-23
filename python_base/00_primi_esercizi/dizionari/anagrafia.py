'''
Creare tre liste che rappresentino tre elenchi di nomi, cognomi ed età.
Ad esempio nomi: Tom, Mario, Luisa; cognomi: Rossi, Verdi, Gialli; eta: 22, 23, 21
Creare una nuova lista dove ogni elemento è rappresentato del tipo {‘nome’: nome, ‘cognome’: cognome, ‘eta’: eta}.
 Gli elementi devono essere accoppiati in base all’ordine.
'''

# liste
names = ['Tom','Mario','Luisa']
surnames = ['Rossi', 'Verdi', 'Gialli']
ages = [22,21,23]
lista = [names,surnames,ages]
dizionario = {}

# per ogni lista devo prendere valore e asociarlo a dizionario
for i in range(len(names)):
   print("ciclo: ", i)
   print("info: ", names[i], surnames[i], ages[i])

   dizionario["nome" + str(i)] = names[i]
   dizionario["cognone" + str(i)] = surnames[i]
   dizionario["eta'" + str(i)] = ages[i]

print(dizionario)
