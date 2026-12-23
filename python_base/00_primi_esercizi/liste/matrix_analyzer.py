'''
Matrice = [
    [1, 0, 3, 8],
    [2, 4, 0, 9],
    [5, 2, 0, 0],
        ]

'''

'''
# simmetrica
Matrice = [
    [1, 2, 3, 8],
    [2, 4, 5, 9],
    [3, 5, 6, 1],
    [8, 9, 1, 7]
        ]

'''
# Matrice identità 3x3
Matrice = [
    [5, 0, 0, 0],
    [0, 2, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 6],
]


'''
# identità
Matrice = [
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 1],
]
'''

trasposta = Matrice

# è quadrata?
def quadrata(matrice):
    if len(matrice) == len(matrice[0]):
        return True

    return False

# è simmetrica?
def simmetrica(matrice):

    n = len(matrice)

    for i in range(n):
        for j in range(n):
            elemento = matrice[i][j]
            trasposto = matrice[j][i]

            # print(f"Confronto A[{i}][{j}] = {elemento} con A[{j}][{i}] = {trasposto}")

            if elemento != trasposto:
                print("la matrice NON e' simmetrica")
                return False

    return True

def triangolareSUP(matrice):
    n = len(matrice)
    for i in range(n):
        for j in range(i):  # Elementi sotto la diagonale
            if matrice[i][j] != 0:
                return False
    return True

def triangolareINF(matrice):
    n = len(matrice)
    for i in range(n):
        for j in range(i + 1, n):  # Elementi sopra la diagonale
            if matrice[i][j] != 0:
                return False
    return True

def identita(Matrice):

    n = len(Matrice)

    for i in range(n):
        if Matrice[i][i] != 1:
            return False

    return True


def trasposta(matrice):
    r = len(matrice)
    c = len(matrice[0])


    riga = []
    trasposta = []

    # per ogni colonna devo prende
    for j in range(c):
        for i in range(r):
            riga.append(matrice[i][j])

        # print("riga", riga)
        trasposta.append(riga)
        riga = []

    # stampa
    print("trasposta:")
    for riga in trasposta:
        print(riga)

# trasposta
result = trasposta(Matrice)

# è quadrata?
if(quadrata(Matrice)):
    print("la matrice e' quadrata")

    # è simmetrica?
    if(simmetrica(Matrice)):
        print("la matrice e' simmetrica")
    else:
        print("la matrice NON e' simmetrica")

    # è triangolare?
    sup = triangolareSUP(Matrice)
    inf = triangolareINF(Matrice)
    
    if(sup):
        print("la matrice e' triangolare SUP")
    else:
        print("la matrice NON e' triangolare SUP")

    if(inf):
        print("la matrice e' triangolare INF")
    else:
        print("la matrice NON e' triangolare INF")
        
    if sup & inf:
        print("E' una matrice diagonale")

        if identita(Matrice):
            print("la matrice e' anche identita")

else:
    print("la matrice NON e' quadrata")

