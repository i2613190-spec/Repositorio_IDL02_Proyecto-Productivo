#declaracion de variables

primeraNota: int  
segundaNota :int       
terceraNota:int            
cuartaNota:int
resultado:float

#entrada de datos

primeraNota= int (input('Ingresa la primera Nota: '))
segundaNota= int(input('Ingresa la segunda Nota :'))
terceraNota= int(input('Ingresa la tercera Nota :'))
cuartaNota=int(input('ingresa la cuarta Nota: '))

#proceso
resultado= (primeraNota + segundaNota + terceraNota + cuartaNota)/4

#salida

print(f'El promedio  es : {resultado:.2f}')

#definir si aprueva o desaprueva

if resultado >= 13:
    print('!felicidade aprovaste¡') 
else:
    print('usted esta desaprovado')

