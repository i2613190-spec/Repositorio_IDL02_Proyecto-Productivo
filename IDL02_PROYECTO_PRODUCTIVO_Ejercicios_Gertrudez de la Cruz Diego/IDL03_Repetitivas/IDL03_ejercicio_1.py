# --- EJERCICIO 1: Pares e Impares de 1 a N ---

print("--- Ejercicio 1: Suma y Promedio (1 a N) ---")

# DECLARACION DE VARIABLES:

# Variables para los pares
suma_pares = 0
contador_pares = 0

# Variables para los impares
suma_impares = 0
contador_impares = 0

#ENTRADA DE DATOS
N = int(input("Ingresa el valor de N: "))

#PROCESO DE DATOS

# Bucle del 1 al N
for i in range(1, N + 1):
    if i % 2 == 0:
        suma_pares += i
        contador_pares += 1
    else:
        suma_impares += i
        contador_impares += 1

# Calcular promedios (evitando dividir por cero si contador es 0)

promedio_pares = suma_pares / contador_pares if contador_pares > 0 else 0
promedio_impares = suma_impares / contador_impares if contador_impares > 0 else 0


# Mostrar resultados
print(f"--- Resultados para PARES ---")
print(f"Suma: {suma_pares}")
print(f"Promedio: {promedio_pares:.2f}")

print(f"--- Resultados para IMPARES ---")
print(f"Suma: {suma_impares}")
print(f"Promedio: {promedio_impares:.2f}\n")