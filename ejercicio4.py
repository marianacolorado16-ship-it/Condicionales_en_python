# Pedimos el primer número
numero1 = float(input("Ingrese el primer número: "))

# Pedimos el segundo número
numero2 = float(input("Ingrese el segundo número: "))

# Verificamos cuál número es mayor
if numero1 > numero2:
    # Mostramos el número mayor
    print("El número mayor es:", numero1)

# Verificamos si el segundo número es mayor
elif numero2 > numero1:
    # Mostramos el número mayor
    print("El número mayor es:", numero2)

# Si son iguales
else:
    # Mostramos mensaje
    print("Los dos números son iguales")