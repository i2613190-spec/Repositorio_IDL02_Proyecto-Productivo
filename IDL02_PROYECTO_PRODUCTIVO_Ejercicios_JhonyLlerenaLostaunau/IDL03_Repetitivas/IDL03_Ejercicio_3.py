#1. Declarar variables
 
n : int = 0 # cantidad de números a ingresar
x : float = 0.0 # número de referencia
numero : float = 0.0 # número ingresado en cada vuelta del bucle
cont_menores : int = 0 # contador de números menores que x
cont_mayores : int = 0 # contador de números mayores que x
cont_iguales : int = 0 # contador de números iguales a x
cont_entre : int = 0 # contador entre 1 y x (sin incluir x)
cont_ninguna : int = 0 # contador que no cumple ninguna
porc_menores : float = 0.0 # porcentaje de menores
porc_mayores : float = 0.0 # porcentaje de mayores
porc_iguales : float = 0.0 # porcentaje de iguales
porc_entre : float = 0.0 # porcentaje entre 1 y x
porc_ninguna : float = 0.0 # porcentaje que no cumple ninguna

#2 Entrada de datos
n = int(input("¿Cuántos números desea ingresar (N)? "))
x = float(input("Ingrese el número de referencia (X): "))

#3 Proceso
# el for repite el bloque N veces, una por cada número
 
for i in range(n):
    numero = float(input(f"Ingrese el número {i+1}: "))

    if numero < x:
        cont_menores += 1

    if numero > x:
        cont_mayores += 1

    if numero == x:
        cont_iguales += 1

    if 1 <= numero < x:
        cont_entre += 1

    if not (numero < x or numero > x or numero == x):
        cont_ninguna += 1
 
 # calcular porcentajes (fuera del for, una sola vez)
porc_menores = (cont_menores / n) * 100
porc_mayores = (cont_mayores / n) * 100
porc_iguales = (cont_iguales / n) * 100
porc_entre = (cont_entre / n) * 100
porc_ninguna = (cont_ninguna / n) * 100

#4 Salida de datos
print(f" REPORTE DE PORCENTAJES (N={n}, X={x:.0f})")
print(f"Menores que X : {porc_menores:.2f}% ({cont_menores} números)")
print(f"Mayores que X : {porc_mayores:.2f}% ({cont_mayores} números)")
print(f"Iguales a X : {porc_iguales:.2f}% ({cont_iguales} números)")
print(f"Entre 1 y X : {porc_entre:.2f}% ({cont_entre} números)")
print(f"Ninguna condición : {porc_ninguna:.2f}% ({cont_ninguna} números)")

