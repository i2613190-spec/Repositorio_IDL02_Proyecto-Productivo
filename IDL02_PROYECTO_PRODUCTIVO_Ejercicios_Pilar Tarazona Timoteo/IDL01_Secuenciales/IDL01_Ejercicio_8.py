# Área del terreno

A = float(input("Ingrese el lado A: "))
B = float(input("Ingrese el lado B: "))
C = float(input("Ingrese el lado C: "))

area = (B * C) + ((B * (A - C)) / 2)

print("Área del terreno =", area)