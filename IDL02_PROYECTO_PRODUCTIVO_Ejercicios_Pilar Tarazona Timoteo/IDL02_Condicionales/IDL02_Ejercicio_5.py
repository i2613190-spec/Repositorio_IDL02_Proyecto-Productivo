import math

a = float(input("Lado 1: "))
b = float(input("Lado 2: "))
c = float(input("Lado 3: "))

if a == b and b == c:
    perimetro = a + b + c
    print("Triángulo Equilátero")
    print("Perímetro =", perimetro)

elif a == b or a == c or b == c:
    print("Triángulo Isósceles")

    if a == b:
        print("Lados iguales: A y B")
    elif a == c:
        print("Lados iguales: A y C")
    else:
        print("Lados iguales: B y C")

else:
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    print("Triángulo Escaleno")
    print("Área =", round(area, 2))