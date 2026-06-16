# Cobro de estacionamiento

horas = int(input("Ingrese las horas utilizadas: "))
minutos = int(input("Ingrese los minutos restantes: "))

cobro_horas = horas * 5
cobro_minutos = minutos * 0.10

total = cobro_horas + cobro_minutos

print("Total a pagar: S/", round(total, 2))