hh = int(input("Horas: "))
mm = int(input("Minutos: "))
ss = int(input("Segundos: "))
n = int(input("Segundos a sumar: "))

total = hh * 3600 + mm * 60 + ss

total += n

hh = (total // 3600) % 24
mm = (total % 3600) // 60
ss = total % 60

print(f"{hh:02}:{mm:02}:{ss:02}")