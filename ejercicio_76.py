def EsMultiplo(numero1, numero2):
    if numero2 != 0:
        if numero1 % numero2 == 0:
            return True

    return False


numero1 = int(input("Introduce el primer numero: "))
numero2 = int(input("Introduce el segundo numero: "))

if EsMultiplo(numero1, numero2):
    print(numero1, "es multiplo de", numero2)

elif EsMultiplo(numero2, numero1):
    print(numero2, "es multiplo de", numero1)

else:
    print("No son multiplos")
