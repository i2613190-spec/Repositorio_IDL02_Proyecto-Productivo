minutos = int(input("Duración de la llamada (min): "))
dia = input("Día: ").lower()
turno = input("Turno (diurno/nocturno): ").lower()

if minutos <= 5:
    pago = minutos * 1.00

elif minutos <= 8:
    pago = 5 + (minutos - 5) * 0.80

elif minutos <= 10:
    pago = 5 + 2.40 + (minutos - 8) * 0.70

else:
    pago = 5 + 2.40 + 1.40 + (minutos - 10) * 0.50

if dia == "domingo":
    if turno == "diurno":
        impuesto = pago * 0.03
    else:
        impuesto = pago * 0.05
else:
    impuesto = 0

total = pago + impuesto

print("Costo llamada : S/", round(pago, 2))
print("Impuesto      : S/", round(impuesto, 2))
print("Total a pagar : S/", round(total, 2))