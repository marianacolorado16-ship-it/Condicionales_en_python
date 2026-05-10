# Pedimos los tres lados del triángulo
lado1 = float(input("Ingrese el primer lado: "))
lado2 = float(input("Ingrese el segundo lado: "))
lado3 = float(input("Ingrese el tercer lado: "))

# Verificamos si los lados pueden formar un triángulo
if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
    # Mostramos mensaje
    print("Los lados sí forman un triángulo")

# Si no cumplen la condición
else:
    # Mostramos mensaje
    print("Los lados no forman un triángulo")