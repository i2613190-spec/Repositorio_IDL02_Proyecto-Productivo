#1 Declaración de variables
capital: float  # dinero que invierte el individuo
tasa_mensual: int = 2 # 2% mensual del banco (constante)
meses: int = 12 # 12 meses (constante)
interes_mensual: float  # interes que gana cada mes
ganancia_anual: float  # total ganado en 12 meses
total_final: float  # capital + ganancia_anual

#2 Entrada de datos
# solo pedimos el capital; tasa y meses ya estan declarados

capital = float(input("Ingrese el capital a invertir: S/. "))

#3 proceso
# como tasa_mensual = 2, dividimos entre 100 para obtener el porcentaje

interes_mensual = capital * tasa_mensual / 100  # capital × 2 ÷ 100
ganancia_anual = interes_mensual * meses # interés × 12
total_final = capital + ganancia_anual # lo que retira al año

#4 Salida de datos

print(f" REPORTE DE INVERSIÓN BANCARIA")
print(f"Capital invertido : S/. {capital:.2f}")
print(f"Tasa mensual : {tasa_mensual}%")
print(f"Plazo : {meses} meses")
print(f"Interés por mes : S/. {interes_mensual:.2f}")
print(f"Ganancia en el año : S/. {ganancia_anual:.2f}")
print(f"TOTAL A RETIRAR : S/. {total_final:.2f}")