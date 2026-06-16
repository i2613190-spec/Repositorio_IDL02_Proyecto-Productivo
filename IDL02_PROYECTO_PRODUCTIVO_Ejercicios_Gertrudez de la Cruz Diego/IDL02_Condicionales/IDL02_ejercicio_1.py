#CONDICIONALES COMPUESTAS

#declaracion de variables 

cantidad:int

# Entrada de datos
cantidad=int(input('¿cuantas llantas vaz a comprar?: '))

#condicicion
if cantidad >=5:
    precio_unitario=120
else:
    precio_unitario=150

#cantidad total a pagar
precio_total=cantidad*precio_unitario

#salida
print(f'El precio por llanta es : {precio_unitario}')
print(f'El precio total a pagar por las  {cantidad} llantas es: {precio_total:.2f}')