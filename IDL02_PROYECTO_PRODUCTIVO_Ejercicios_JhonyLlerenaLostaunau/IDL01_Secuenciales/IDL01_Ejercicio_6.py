#1 Declaración de variables
# sintaxis: nombre_variable : tipo = valor_inicial
edad : int     # años que tiene la persona
meses : int    # meses que ha vivido
semanas : int  # semanas que ha vivido
dias : int     # días que ha vivido
horas : int    # horas que ha vivido

#2 Entrada de datos
#  usamos int() porque la edad es un número entero

edad = int(input("Ingrese su edad en años: "))

#3 Proceso
meses = edad * 12  # 1 año = 12 meses
semanas = edad * 52  # 1 año = 52 semanas
dias = edad * 365  # 1 año = 365 días
horas = dias * 24  # 1 día = 24 horas

#3 Salida de datos

print(f" TIEMPO DE VIDA APROXIMADO")
print(f"Edad ingresada : {edad} años")
print(f"Ha vivido aproximadamente:")
print(f" Meses : {meses} meses")
print(f" Semanas : {semanas} semanas")
print(f" Días : {dias} días")
print(f" Horas : {horas} horas")