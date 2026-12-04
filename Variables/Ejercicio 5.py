a = int(input("Número A: "))
b = int(input("Número B: "))

aux = a
a = b
b = aux

print("Después del intercambio:")
print(f"Número A: {a}")
print(f"Número B: {b}")