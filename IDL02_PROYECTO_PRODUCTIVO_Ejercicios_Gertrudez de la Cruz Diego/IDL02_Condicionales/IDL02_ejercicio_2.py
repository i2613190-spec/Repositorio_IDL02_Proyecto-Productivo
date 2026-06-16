# difinicion
num1:int
num2:int
num3:int

#Entrada
num1=int(input('Numero 1: '))
num2=int(input('Numero 2:'))
num3=int(input('Numero 3: '))

#condicion y salida 
if num1 >= num2 and num1 >= num3:
    print('mayor= num1')
elif num2 >= num1 and num2 >= num3:
    print('mayor = num2')
else:
    print('mayor = num3')