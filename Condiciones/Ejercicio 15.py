compra = float(input("Valor de la compra: "))

if compra > 500000:
    descuento = compra * 0.10
else:
    descuento = 0

total_pagar = compra - descuento

print(f"Descuento: ${descuento:g}")
print(f"Total a pagar: ${total_pagar:g}")