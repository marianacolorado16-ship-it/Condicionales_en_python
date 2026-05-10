# Pedimos un número del 1 al 7
numero = int(input("Ingrese un número del 1 al 7: "))

# Verificamos cada opción
if numero == 1:
    print("Lunes")

elif numero == 2:
    print("Martes")

elif numero == 3:
    print("Miércoles")

elif numero == 4:
    print("Jueves")

elif numero == 5:
    print("Viernes")

elif numero == 6:
    print("Sábado")

elif numero == 7:
    print("Domingo")

# Si el usuario ingresa otro número
else:
    print("Número inválido")