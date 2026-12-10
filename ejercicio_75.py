def EscribirCentrado(texto):
    espacios = (80 - len(texto)) // 2

    print(" " * espacios + texto)
    print(" " * espacios + "=" * len(texto))


mensaje = input("Introduce un texto: ")

EscribirCentrado(mensaje)
