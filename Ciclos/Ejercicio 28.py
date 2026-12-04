texto = input("Palabra: ")

vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
contador = 0

for caracter in texto:
    if caracter in vocales:
        contador += 1

print(f"La palabra contiene {contador} vocales.")