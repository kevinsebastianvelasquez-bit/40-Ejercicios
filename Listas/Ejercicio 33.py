cantidad = int(input("Cantidad de números: "))
numeros = []

print("\nNúmeros:")
for _ in range(cantidad):
    numeros.append(int(input()))

pares = 0
impares = 0

for num in numeros:
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Pares: {pares}")
print(f"Impares: {impares}")