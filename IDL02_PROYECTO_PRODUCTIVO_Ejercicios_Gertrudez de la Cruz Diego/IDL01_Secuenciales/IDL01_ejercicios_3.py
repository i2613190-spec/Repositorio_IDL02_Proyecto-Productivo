#declaracion de variables

primerapersona: float  
segundapersona :float       
tercerapersona :float            
resultado:float

#entrada de datos

primerapersona= float (input("1°persona $:  "))
segundapersona= float(input("2°persona $:  "))
tercerapersona= float(input("3°persona $: "))

#proceso
resultado= primerapersona + segundapersona + tercerapersona

#calcular porcentaje 
porcentaje1=(primerapersona/resultado)*100
porcentaje2=(segundapersona/resultado)*100
porcentaje3=(tercerapersona/resultado)*100

#salida
print(f'Monto total es : {resultado}')
print(f'1°persona : {porcentaje1:.2f}%')
print(f'2°perona : {porcentaje2:.2f}%')
print(f'3°persona: {porcentaje3:.2f}%')