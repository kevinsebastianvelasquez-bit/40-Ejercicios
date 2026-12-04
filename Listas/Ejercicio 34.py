cantidad = int(input("Cantidad de números: "))
lista = []

print("\nLista:")
for _ in range(cantidad):
    lista.append(int(input()))

buscar = int(input("\nNúmero a buscar: "))

posicion = -1
for i in range(len(lista)):
    if lista[i] == buscar:
        posicion = i
        break

if posicion != -1:
    print(f"El número {buscar} se encuentra en la posición {posicion}.")
else:
    print(f"El número {buscar} no se encuentra en la lista.")