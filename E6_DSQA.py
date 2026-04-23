# Diego Quisque
# Condicionales en Python

# Realizo el codigo del ejercicio 6

# Creo las variables para luego crear la logica
Nombre = input("¿Cómo te llamas? ")
genero = input("¿Cuál es tu sexo (Mujer o Hombre)? ")
if genero == "M":
    if Nombre.lower() < "m":
        group = "A"
    else:
        group = "B"
else:
    if Nombre.lower() > "n":
        group = "A"
    else:
        group = "B"
print("Tu grupo es " + group)