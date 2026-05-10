# Pedimos un número al usuario
numero = float(input("Ingrese un número: "))

# Verificamos si el número es positivo
if numero > 0:
    # Mostramos mensaje
    print("El número es positivo")

# Verificamos si es negativo
elif numero < 0:
    # Mostramos mensaje
    print("El número es negativo")

# Si no es positivo ni negativo
else:
    # El número es igual a cero
    print("El número es cero")