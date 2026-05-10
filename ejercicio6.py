# Pedimos el primer número
numero1 = float(input("Ingrese el primer número: "))

# Pedimos el segundo número
numero2 = float(input("Ingrese el segundo número: "))

# Pedimos el tercer número
numero3 = float(input("Ingrese el tercer número: "))

# Verificamos si el primer número es el mayor
if numero1 > numero2 and numero1 > numero3:
    # Mostramos el número mayor
    print("El número mayor es:", numero1)

# Verificamos si el segundo número es el mayor
elif numero2 > numero1 and numero2 > numero3:
    # Mostramos el número mayor
    print("El número mayor es:", numero2)

# Si no se cumplen las condiciones anteriores
else:
    # El tercer número es el mayor
    print("El número mayor es:", numero3)