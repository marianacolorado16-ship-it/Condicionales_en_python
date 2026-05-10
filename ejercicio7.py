# Pedimos la nota al usuario
nota = float(input("Ingrese la nota del estudiante: "))

# Verificamos si la nota es menor a 3
if nota < 3:
    # Mostramos mensaje
    print("Reprobado")

# Verificamos si está entre 3 y 4
elif nota >= 3 and nota <= 4:
    # Mostramos mensaje
    print("Aprobado")

# Si es mayor a 4
else:
    # Mostramos mensaje
    print("Excelente")