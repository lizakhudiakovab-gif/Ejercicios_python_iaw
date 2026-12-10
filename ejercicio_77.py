def Login(usuario, contraseña, intentos):
    if usuario == "usuario1" and contraseña == "asdasd":
        return True, intentos
    else:
        intentos += 1
        return False, intentos


intentos = 0
correcto = False

while intentos < 3 and correcto == False:
    usuario = input("Introduce el usuario: ")
    contraseña = input("Introduce la contraseña: ")

    correcto, intentos = Login(usuario, contraseña, intentos)

    if correcto:
        print("Acceso correcto")
    else:
        print("Usuario o contraseña incorrectos")
        print("Intentos restantes:", 3 - intentos)

if correcto == False:
    print("Acceso denegado")
