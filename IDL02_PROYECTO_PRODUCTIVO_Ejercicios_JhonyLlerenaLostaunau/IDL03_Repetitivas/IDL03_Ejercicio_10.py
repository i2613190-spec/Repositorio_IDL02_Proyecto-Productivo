#1 Declaracion de variables
n: int = 0 #Cantidad de estudiantes (entre 5 y 20).
nota: int = 0 #Nota ingresada de cada estudiante.

mayor: int = 0 #Almacena la mayor nota encontrada.
menor: int = 0 #Almacena la menor nota encontrada.

cont_mayor: int = 0 #Cuenta cuántos alumnos obtuvieron la mayor nota.
cont_menor: int = 0 #Cuenta cuántos alumnos obtuvieron la menor nota.

suma: int = 0 #Acumula la suma de todas las notas.

pares: int = 0 #Cuenta la cantidad de notas pares.
impares: int = 0 #Cuenta la cantidad de notas impares.

aprobados: int = 0 #Cuenta la cantidad de alumnos aprobados (nota ≥ 13).
desaprobados: int = 0 #Cuenta la cantidad de alumnos desaprobados (nota < 13).

promedio: float = 0.0 #Almacena el promedio de notas del salón.

porc_aprobados: float = 0.0 #Almacena el porcentaje de alumnos aprobados.
porc_desaprobados: float = 0.0 #Almacena el porcentaje de alumnos desaprobados.

#2 Entrada de datos

while True:
    n = int(input("Ingrese cantidad de alumnos (5-20): "))
    if 5 <= n <= 20:
        break
    print("Error. Debe estar entre 5 y 20.")

# Leer primera nota

nota = int(input("Ingrese nota del alumno 1: "))

while nota < 0 or nota > 20:
    nota = int(input("Error. Ingrese nota entre 0 y 20: "))

mayor = nota
menor = nota

cont_mayor = 1
cont_menor = 1

suma = nota

pares = 0
impares = 0

aprobados = 0
desaprobados = 0

# Procesar primera nota

if nota % 2 == 0:
    pares += 1
else:
    impares += 1

if nota >= 13:
    aprobados += 1
else:
    desaprobados += 1

# Leer las demás notas

for i in range(2, n + 1):

    nota = int(input(f"Ingrese nota del alumno {i}: "))

    while nota < 0 or nota > 20:
        nota = int(input("Error. Ingrese nota entre 0 y 20: "))

    suma += nota

    # Mayor nota

    if nota > mayor:
        mayor = nota
        cont_mayor = 1

    elif nota == mayor:
        cont_mayor += 1

    # Menor nota

    if nota < menor:
        menor = nota
        cont_menor = 1

    elif nota == menor:
        cont_menor += 1

    # Pares e impares

    if nota % 2 == 0:
        pares += 1
    else:
        impares += 1

    # Aprobados y desaprobados

    if nota >= 13:
        aprobados += 1
    else:
        desaprobados += 1

# Cálculos finales

promedio = suma / n

porc_aprobados = (aprobados / n) * 100
porc_desaprobados = (desaprobados / n) * 100

# Salida

print("\n===== REPORTE FINAL =====")

print("Mayor nota:", mayor)
print("Menor nota:", menor)

print("Cantidad con mayor nota:", cont_mayor)
print("Cantidad con menor nota:", cont_menor)

print("Promedio del salón:", round(promedio, 2))

print("Notas pares:", pares)
print("Notas impares:", impares)

print("Aprobados:", aprobados)
print("Desaprobados:", desaprobados)

print("Porcentaje aprobados:", round(porc_aprobados, 2), "%")
print("Porcentaje desaprobados:", round(porc_desaprobados, 2), "%")