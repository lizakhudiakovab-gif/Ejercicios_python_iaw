numero = int(input("Introduce un numero: "))

diccionario = {}

for i in range(1, numero + 1):
    diccionario[i] = i ** 2

print(diccionario)
