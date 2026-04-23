# Diego Quisque
# Condicionales en Python

# Realizo el codigo del ejercicio 5

# Creo el codigo y las variables
edad = int(input("¿Cuál es tu edad? "))
ingresosM = float(input("¿Cuales son tus ingresos mensuales?"))
# creo la condicion
if edad > 16 and ingresosM >= 1000:
    print("Tienes que cotizar")
else:
    print("No tienes que cotizar")