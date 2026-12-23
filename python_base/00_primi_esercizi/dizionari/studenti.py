'''
Creare un dizionario di partenza che contenga un nome ed un cognome.
Dopo inserier la matricola, chiedendola in input e aggiungere poi gli esami stostenuti
con il nome della materia ed il voto ottenuto.
'''
contacts = {'name':'Tom','surname':'Verdi'}

contacts['matricola'] = input('Inserisci il numero della matricola: ')
contacts['esami'] = []

n = int(input('Quante materie aggiungere?'))

for i in range(1, n + 1):
  materia = input('Inserisci la materia')
  voto = int(input('Inserisci il voto'))
  contacts['esami'] +=  [{'materia': materia,'voto': voto}]

print (contacts)