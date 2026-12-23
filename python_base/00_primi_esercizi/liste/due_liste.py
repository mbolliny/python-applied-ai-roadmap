'''
date due liste di interi A e B, con len(A) ≥ len(B), verificare se la sequenza B compare in A,
e in caso positivo indicare in quale posizione. Ad esempio, la sequenza B = 3, 2, 10
compare nella sequenza A = 12, 2, 3, 2, 8, 3, 2, 10, 4, 2 in posizione 5
'''

A = [12, 2, 3, 2, 8, 3, 2, 10, 4, 2, 3, 2, 10]
B = [3, 2, 10]
count = 0
j = 0

for i in range(len(A)):

    # print("A:", A[i], " - B:", B[j])
    if A[i] == B[j]:
        count += 1
        j += 1

    else:
        count = 0;
        j = 0;


    # print("count:", count)

    if(count == 1):
        inizio = i

    if(count == len(B)):
        count = 0
        j = 0
        print("la lista B compare in A a partire da indice A[i] = ", inizio)