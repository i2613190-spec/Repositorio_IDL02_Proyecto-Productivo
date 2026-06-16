#1 Declarar variables

edad : int   # edad del usuario en años
ingresos : float   # ingresos mensuales en soles
tasa_impuesto : int = 5  # tasa fija del 5% (constante)
monto_impuesto : float   # monto a pagar de impuesto

#2 Entrada de datos

edad = int(input("Ingrese su edad: "))
ingresos = float(input("Ingrese sus ingresos mensuales: S/. "))

#3 Proceso
# condición doble: debe cumplir LAS DOS a la vez (and)

if edad > 18 and ingresos >= 3000:
# solo calcula si cumple ambas condiciones
    monto_impuesto = ingresos * tasa_impuesto / 100

#4 Salida de datos
# dentro del if: SÍ tributa

    print(f" RESULTADO DE TRIBUTACIÓN")
    print(f"Edad : {edad} años")
    print(f"Ingresos : S/. {ingresos:.2f}")
    print(f"Estado : SÍ DEBE TRIBUTAR")
    print(f"Tasa : {tasa_impuesto}%")
    print(f"Monto a pagar : S/. {monto_impuesto:.2f}")

else:
# dentro del else: NO tributa
    print(f" RESULTADO DE TRIBUTACIÓN")
    print(f"Edad : {edad} años")
    print(f"Ingresos : S/. {ingresos:.2f}")
    print(f"Estado : NO DEBE TRIBUTAR")

    
