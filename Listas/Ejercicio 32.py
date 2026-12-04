cantidad = int(input("Cantidad de calificaciones: "))
calificaciones = []

print("\nCalificaciones:")
for _ in range(cantidad):
    calificaciones.append(float(input()))

promedio = sum(calificaciones) / len(calificaciones)
print(f"Promedio: {promedio:.2f}")