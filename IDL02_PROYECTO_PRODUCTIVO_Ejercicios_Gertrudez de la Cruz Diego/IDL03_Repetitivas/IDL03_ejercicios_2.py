# =====================================================================
# Objetivo: Categorizar 10 números ingresados por el usuario
# ==================================================================

# --- 1. DECLARAR VARIABLES ---
numero : float = 0.0 # número ingresado en cada vuelta
cont_pares : int = 0 # cuenta números pares
cont_impares : int = 0 # cuenta números impares
cont_positivos : int = 0 # cuenta números mayores que 0
cont_neutros : int = 0 # cuenta números iguales a 0
cont_negativos : int = 0 # cuenta números menores que 0

# --- 2. ENTRADA DE DATOS --- (dentro del bucle)

# --- 3. PROCESO ---
# dos clasificaciones por separado en cada vuelta:
# 1ra: ¿es par o impar? 2da: ¿es positivo, neutro o negativo?


# 2. Bucle Controlado: Se repite exactamente 10 veces
for i in range(10):
    # Solicitamos el número en cada vuelta (mostramos el número de intento)
    numero = int(input(f"Ingrese el número {i+1}:"))
    
    
    # Primera evaluación: Paridad
    if numero % 2 == 0:
        pares += 1       # Es lo mismo que: pares = pares + 1
    else:
        impares += 1
    #Proce de variables
        
    # Segunda evaluación: Signo (Estructura anidada/relativo a cero)
    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        neutros += 1

# 3. Reporte totalizador final

print(f"Cantidad de números Pares:     {pares}")
print(f"Cantidad de números Impares:   {impares}")
print(f"Cantidad de números Positivos: {positivos}")
print(f"Cantidad de números Negativos: {negativos}")
print(f"Cantidad de números Neutros:   {neutros}")
