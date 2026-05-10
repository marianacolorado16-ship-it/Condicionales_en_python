# Pedimos el nombre del empleado
nombre = input("Ingrese el nombre del empleado: ")

# Pedimos la cantidad de horas trabajadas
horas_trabajadas = int(input("Ingrese las horas trabajadas: "))

# Pedimos el valor de la hora
valor_hora = float(input("Ingrese el valor de la hora: "))

# Verificamos si trabajó más de 40 horas
if horas_trabajadas > 40:

    # Calculamos horas normales
    horas_normales = 40

    # Calculamos horas extras
    horas_extras = horas_trabajadas - 40

    # Calculamos pago normal
    pago_normal = horas_normales * valor_hora

    # Calculamos pago extra (al doble)
    pago_extra = horas_extras * (valor_hora * 2)

    # Calculamos salario total
    salario_total = pago_normal + pago_extra

# Si no trabajó horas extras
else:

    # Calculamos salario normal
    salario_total = horas_trabajadas * valor_hora

# Mostramos resultados
print("Nombre del empleado:", nombre)
print("Horas trabajadas:", horas_trabajadas)
print("Salario total:", salario_total)