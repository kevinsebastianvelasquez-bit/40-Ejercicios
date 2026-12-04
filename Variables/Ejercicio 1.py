nombre = input("Nombre: ")
horas_trabajadas = float(input("Horas trabajadas: "))
valor_hora = float(input("Valor por hora: "))

salario_total = horas_trabajadas * valor_hora

print(f"Empleado: {nombre}")
print(f"Horas trabajadas: {horas_trabajadas:}")
print(f"Valor por hora: ${valor_hora:}")
print(f"Salario total: ${salario_total:}")