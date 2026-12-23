
lista = []

val = int(input("val: "))
max = 0
min = 1000

while(val != 0):
    lista.append(val)
    val = int(input("val: "))

print("lista", lista)

for elemento in lista:
    if(elemento > max):
        max = elemento
    elif(elemento < min):
        min = elemento

print("valore max:", max)
print("valore min:", min)