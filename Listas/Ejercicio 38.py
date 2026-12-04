cantidad = int(input("Cantidad de elementos: "))

lista1 = []
print("\nLista 1:")
for _ in range(cantidad):
    lista1.append(int(input()))

lista2 = []
print("\nLista 2:")
for _ in range(cantidad):
    lista2.append(int(input()))

combinada = lista1 + lista2

print("\nLista combinada:\n")
for num in combinada:
    print(num)