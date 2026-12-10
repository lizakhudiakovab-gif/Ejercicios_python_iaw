def convertir_segundos(horas, minutos, segundos):
    total = horas * 3600 + minutos * 60 + segundos
    return total


def convertir_horas(total):
    horas = total // 3600
    minutos = (total % 3600) // 60
    segundos = total % 60

    return horas, minutos, segundos


opcion = ""

while opcion != "3":
    print("Menu de opciones")
    print("1. Convertir a segundos")
    print("2. Convertir a horas, minutos y segundos")
    print("3. Salir")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        horas = int(input("Introduce las horas: "))
        minutos = int(input("Introduce los minutos: "))
        segundos = int(input("Introduce los segundos: "))

        total = convertir_segundos(horas, minutos, segundos)

        print("Total de segundos:", total)

    elif opcion == "2":
        total = int(input("Introduce los segundos: "))

        horas, minutos, segundos = convertir_horas(total)

        print("Horas:", horas)
        print("Minutos:", minutos)
        print("Segundos:", segundos)

    elif opcion == "3":
        print("Adios")

    else:
        print("Opcion no valida")
