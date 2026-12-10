agenda = {}

opcion = ""

while opcion != "5":
    print("Menu de opciones")
    print("1. Añadir o modificar contacto")
    print("2. Buscar contacto")
    print("3. Borrar contacto")
    print("4. Listar contactos")
    print("5. Salir")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        nombre = input("Introduce el nombre: ")

        if nombre in agenda:
            print("Telefono:", agenda[nombre])

            modificar = input("Quieres modificarlo? si/no: ")

            if modificar == "si":
                telefono = input("Introduce el nuevo telefono: ")
                agenda[nombre] = telefono
        else:
            telefono = input("Introduce el telefono: ")
            agenda[nombre] = telefono

    elif opcion == "2":
        buscar = input("Introduce el nombre o parte del nombre: ")

        for nombre in agenda:
            if nombre.startswith(buscar):
                print(nombre, agenda[nombre])

    elif opcion == "3":
        nombre = input("Introduce el nombre: ")

        if nombre in agenda:
            borrar = input("Quieres borrarlo? si/no: ")

            if borrar == "si":
                del agenda[nombre]
                print("Contacto borrado")
        else:
            print("El contacto no existe")

    elif opcion == "4":
        for nombre in agenda:
            print(nombre, agenda[nombre])

    elif opcion == "5":
        print("Adios")

    else:
        print("Opcion no valida")
