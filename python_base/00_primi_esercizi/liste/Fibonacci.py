n = int(input("n: "))
lista = [0, 1]

for i in range(n-1):
    # aggiungo in lista
    lista.append(lista[i] + lista[i+1])

print("lista:", lista)