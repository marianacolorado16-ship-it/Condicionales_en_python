# Pedimos un número al usuario
numero = int(input("Ingrese un número: "))

# Verificamos si el número es divisible entre 2
if numero % 2 == 0:
    # Si el residuo es 0 es par
    print("El número es par")

# Si no es divisible entre 2
else:
    # El número es impar
    print("El número es impar")