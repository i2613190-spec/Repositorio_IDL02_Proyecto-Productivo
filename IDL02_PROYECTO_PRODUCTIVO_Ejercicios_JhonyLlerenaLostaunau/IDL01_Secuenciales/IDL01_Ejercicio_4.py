#1Declaración de variables
sueldoBase: float #sueldo fijo mensual
venta1: float # monto de la venta 1
venta2: float # monto de la venta 2
venta3: float # monto de la venta 3
comision1: float # 25% de la venta 1
comision2: float # 25% de la venta 2
comision3: float # 25% de la venta 3
totalComisiones: float # suma de las tres comisiones
totalSueldo: float # sueldoBase + totalComisiones

#2Entrada de Datos

sueldoBase = float(input("Ingrese el sueldo base: "))
venta1 = float(input("Ingrese el monto de la venta 1: "))
venta2 = float(input("Ingrese el monto de la venta 2: "))
venta3 = float(input("Ingrese el monto de la venta 3: "))

# Proceso

comision1 = venta1 * 0.25
comision2 = venta2 * 0.25
comision3 = venta3 * 0.25
totalComisiones = comision1 + comision2 + comision3
totalSueldo = sueldoBase + totalComisiones

# Salida

print(f" REPORTE DEL VENDEDOR")
print(f"Comisión venta 1 : S/. {comision1:.2f}")
print(f"Comisión venta 2 : S/. {comision2:.2f}")
print(f"Comisión venta 3 : S/. {comision3:.2f}")
print(f"Total comisiones : S/. {totalComisiones:.2f}")
print(f"Sueldo base : S/. {sueldoBase:.2f}")
print(f"TOTAL DEL MES : S/. {totalSueldo:.2f}")
