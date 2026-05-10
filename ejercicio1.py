# Pedimos al usuario que ingrese un número
numero = float(input("Ingrese un número: "))

# Verificamos si el número es positivo
if numero > 0:
    # Mostramos el mensaje en pantalla
    print("El número es positivo")

# Si no es positivo, verificamos si es negativo
elif numero < 0:
    # Mostramos el mensaje en pantalla
    print("El número es negativo")

# Si no es positivo ni negativo, entonces es cero
else:
    # Mostramos el mensaje
    print("El número es cero")