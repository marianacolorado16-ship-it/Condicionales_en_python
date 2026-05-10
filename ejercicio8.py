# Pedimos el precio del producto
precio = float(input("Ingrese el precio del producto: "))

# Verificamos si el precio es mayor a 100
if precio > 100:
    # Calculamos el descuento del 10%
    descuento = precio * 0.10

    # Calculamos el precio final
    precio_final = precio - descuento

    # Mostramos resultados
    print("Tiene descuento del 10%")
    print("Descuento:", descuento)
    print("Precio final:", precio_final)

# Si el producto no tiene descuento
else:
    # Mostramos mensaje
    print("El producto no tiene descuento")
    print("Precio a pagar:", precio)