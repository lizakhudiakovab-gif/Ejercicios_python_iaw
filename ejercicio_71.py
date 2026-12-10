frutas = {
    "manzana": 3,
    "pera": 1,
    "naranja": 1.3,
    "mandarina": 1.5
}

opcion = "si"

while opcion == "si":
    fruta = input("Introduce el nombre de la fruta: ")

    if fruta in frutas:
        cantidad = float(input("Introduce la cantidad: "))
        precio = frutas[fruta] * cantidad
        print("Precio total:", precio, "euros")
    else:
        print("La fruta no existe")

    opcion = input("Quieres hacer otra consulta? si/no: ")
