precio = float(input("Precio: "))
porcentaje_descuento = float(input("Descuento: "))

valor_descuento = precio * (porcentaje_descuento / 100)
precio_final = precio - valor_descuento

print(f"Precio original: ${precio:}")
print(f"Descuento aplicado: ${valor_descuento:}")
print(f"Precio final: ${precio_final:}")