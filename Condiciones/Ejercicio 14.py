edad = int(input("Edad: "))

if edad < 0:
    print("Edad no válida.")
elif edad <= 12:
    print("Clasificación: Niño")
elif edad <= 17:
    print("Clasificación: Adolescente")
elif edad <= 59:
    print("Clasificación: Adulto")
else:
    print("Clasificación: Adulto mayor")