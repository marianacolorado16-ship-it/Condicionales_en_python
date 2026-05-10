# Definimos usuario y contraseña correctos
usuario_correcto = "admin"
contrasena_correcta = "12345"

# Creamos variable para contar intentos
intentos = 0

# Creamos un ciclo para permitir máximo 3 intentos
while intentos < 3:

    # Pedimos el usuario
    usuario = input("Ingrese el usuario: ")

    # Pedimos la contraseña
    contrasena = input("Ingrese la contraseña: ")

    # Verificamos si los datos son correctos
    if usuario == usuario_correcto and contrasena == contrasena_correcta:

        # Mostramos mensaje de bienvenida
        print("Bienvenido al sistema")

        # Terminamos el programa
        break

    # Si los datos son incorrectos
    else:
        # Aumentamos el contador de intentos
        intentos += 1

        # Mostramos mensaje
        print("Datos incorrectos")

        # Mostramos intentos restantes
        print("Intentos restantes:", 3 - intentos)

# Si se terminan los intentos
if intentos == 3:
    # Mostramos mensaje
    print("Usuario bloqueado")