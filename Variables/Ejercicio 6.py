segundos = int(input("Segundos: "))

horas = segundos // 3600
resto = segundos % 3600
minutos = resto // 60
segundos_restantes = resto % 60

print(f"{segundos} segundos equivalen a:")
print(f"{horas} hora(s)")
print(f"{minutos} minuto(s)")
print(f"{segundos_restantes} segundo(s)")