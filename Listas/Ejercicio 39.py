cantidad = int(input("Cantidad de números: "))
lista = []

print("\nLista:")
for _ in range(cantidad):
    lista.append(int(input()))

unicos = []
for num in lista:
    if num not in unicos:
        unicos.append(num)

if len(unicos) < 2:
    print("No hay suficientes números distintos para determinar el segundo mayor.")
else:
    mayor = unicos[0]
    segundo_mayor = unicos[1]
    if segundo_mayor > mayor:
        mayor, segundo_mayor = segundo_mayor, mayor

    for num in unicos[2:]:
        if num > mayor:
            segundo_mayor = mayor
            mayor = num
        elif num > segundo_mayor:
            segundo_mayor = num

    print(f"El segundo número mayor es: {segundo_mayor}")