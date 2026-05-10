# Pedimos la edad del usuario
edad = int(input("Ingrese su edad: "))

# Verificamos si es menor de 12 años
if edad < 12:
    # Mostramos mensaje
    print("Usted es un infante")

# Verificamos si tiene entre 12 y 17 años
elif edad >= 12 and edad <= 17:
    # Mostramos mensaje
    print("Usted es adolescente")

# Si tiene 18 años o más
else:
    # Mostramos mensaje
    print("Usted es adulto")