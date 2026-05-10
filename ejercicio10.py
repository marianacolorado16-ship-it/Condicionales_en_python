# Paso 1: Definimos los datos correctos de acceso
usuario_correcto = "admin"
contrasena_correcta = 12345

# Paso 2: Pedimos los datos al usuario
usuario = input("Ingresa tu usuario: ")
contrasena = int(input("Ingresa tu contraseña: "))

# Paso 3: Comparamos los datos ingresados con los correctos
if usuario == usuario_correcto and contrasena == contrasena_correcta:
    # Si ambos datos coinciden, permitimos el acceso
    print("Acceso permitido")
else:
    # Si alguno no coincide, denegamos el acceso
    print("Usuario o contraseña incorrectos")