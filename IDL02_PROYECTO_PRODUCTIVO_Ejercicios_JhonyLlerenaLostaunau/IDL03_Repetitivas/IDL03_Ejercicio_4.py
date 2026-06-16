#1 Declaración de variables

n: int =  0  
numero: float = 0.0  
maximo: float = 0.0  
minimo: float = 0.0  

#2 Entrada de datos

n = int(input("Ingrese la cantidad de números: "))

# Leer el primer número
numero = float(input("Ingrese el número 1: "))

# Inicializar máximo y mínimo
maximo = numero
minimo = numero

#3 Proceso

for i in range(1, n):
    numero = float(input(f"Ingrese el número {i+1}: "))

    if numero > maximo:
        maximo = numero

    if numero < minimo:
        minimo = numero

#4 Salida de datos

print("\nRESULTADOS")
print("Número máximo:", maximo)
print("Número mínimo:", minimo)