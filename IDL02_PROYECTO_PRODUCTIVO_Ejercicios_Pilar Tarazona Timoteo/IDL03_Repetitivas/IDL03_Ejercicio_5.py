# Programa para calcular el ahorro anual

print("====================================")
print(" CONTROL DE AHORRO ANUAL ")
print("====================================")

ahorro = 0

for mes in range(1, 13):

    deposito = float(input(f"\nIngrese el depósito del mes {mes}: S/ "))

    ahorro += deposito

    print(f"Ahorro acumulado hasta el mes {mes}: S/ {ahorro:.2f}")

print("\n====================================")
print(f"AHORRO TOTAL DEL AÑO: S/ {ahorro:.2f}")
print("====================================")