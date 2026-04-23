# Diego Quisque
# Condicionales en Python

# Realizo el codigo del ejercicio 9
# creo una variable que almacene la edad y luego solicito la edad
edad = int(input("Introduce tu edad: "))
# Creo la condicional para que tome una Decisión del precio en función de la edad
if edad < 4:
    precio = 0
elif edad <= 18:
    precio = 4
else:
    precio = 10
# Mostrar Resultado de precio
print("El precio de la entrada es", precio, "€.")