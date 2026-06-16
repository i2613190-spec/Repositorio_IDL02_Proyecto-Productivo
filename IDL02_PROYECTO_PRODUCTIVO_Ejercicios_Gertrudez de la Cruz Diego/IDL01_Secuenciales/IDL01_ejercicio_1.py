#declaracion de variables

velocidadInicial: float  #o
aceleracion :float       # 0.8
tiempo:float             # 30 segundos    
resultado:float

#entrada de datos

VelocidadInicial= float (input("ingresa la velocidad inicial en m/s:  "))
Aceleracion= float(input("ingresa la aceleracion en m/s^2:  "))
Tiempo= float(input("ingresa el tiempo en segundos:"))

#proceso
resultado= VelocidadInicial + Aceleracion * Tiempo

#salida

print(f'la velocidad final es : {resultado}')