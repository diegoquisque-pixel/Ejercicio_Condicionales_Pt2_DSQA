# Diego Quisque
# Condicionales en Python

# Realizo el codigo del ejercicio 7

# Le realizo una pregunta al usuario sobre la renta
renta = float(input("¿Cuál es tu renta anual? "))
# Creo la Condicional para determinar el tipo que queda dependiendo de la renta
if renta < 10000:
    tipo = 5
elif renta < 20000:
    tipo = 15
elif renta < 35000:
    tipo = 20
elif renta < 60000:
    tipo = 30
else:
    tipo = 45
# Muestro el resultado de la condicional por pantalla el producto de la renta por el tipo impositivo
print("Tienes que pagar ", renta * tipo / 100, "€", sep='')