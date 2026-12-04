cop = float(input("Pesos colombianos: "))

tasa_usd = 4000
tasa_eur = 4600

dolares = cop / tasa_usd
euros = cop / tasa_eur

print(f"Pesos colombianos: ${cop:}")
print(f"Dólares: ${dolares:} USD")
print(f"Euros: €{euros:} EUR")