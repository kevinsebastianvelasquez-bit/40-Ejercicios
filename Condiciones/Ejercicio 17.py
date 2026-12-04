num1 = float(input("Número 1: "))
num2 = float(input("Número 2: "))

print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")
operacion = int(input("Operación: "))

if operacion == 1:
    print(f"Resultado: {num1 + num2:g}")
elif operacion == 2:
    print(f"Resultado: {num1 - num2:g}")
elif operacion == 3:
    print(f"Resultado: {num1 * num2:g}")
elif operacion == 4:
    if num2 != 0:
        print(f"Resultado: {num1 / num2:g}")
    else:
        print("Error: no se puede dividir entre cero.")
else:
    print("Operación no válida.")