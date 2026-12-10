alumnos = {}

cantidad = int(input("Cuantos alumnos quieres introducir? "))

for i in range(cantidad):
    nombre = input("Introduce el nombre del alumno: ")

    if nombre in alumnos:
        print("El alumno ya existe")
    else:
        notas = []

        nota = float(input("Introduce una nota: "))

        while nota >= 0:
            notas.append(nota)
            nota = float(input("Introduce otra nota: "))

        alumnos[nombre] = notas

for nombre in alumnos:
    if len(alumnos[nombre]) > 0:
        media = sum(alumnos[nombre]) / len(alumnos[nombre])
        print(nombre, "Nota media:", media)
    else:
        print(nombre, "No tiene notas")
