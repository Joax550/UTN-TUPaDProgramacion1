#Ejercicio 1— “Caja del Kiosco”

nombre_cliente = input("Ingrese el nombre del cliente: ")
while not nombre_cliente.isalpha():
    print("El nombre del cliente debe contener solo letras. Por favor, intente nuevamente.")
    nombre_cliente = input("Ingrese el nombre del cliente: ")

cantidad_productos = input("Ingrese la cantidad de productos a comprar: ")
while not cantidad_productos.isdigit() or int(cantidad_productos) <= 0:
    print("La cantidad de productos debe ser un número entero positivo. Por favor, intente nuevamente.")
    cantidad_productos = input("Ingrese la cantidad de productos a comprar: ")
cantidad_productos = int(cantidad_productos)

total_sin_descuentos = 0
total_con_descuentos = 0

for i in range(cantidad_productos):
    precio = input(f"Ingrese el precio del producto {i+1}: ")
    while not precio.isdigit():
        print("El precio debe ser un número entero. Por favor, intente nuevamente.")
        precio = input(f"Ingrese el precio del producto {i+1}: ")
    precio = int(precio)
    
    descuento = input(f"¿El producto {i+1} tiene descuento? (S/N): ").lower()
    while descuento not in ['s', 'n']:
        print("Por favor, ingrese 'S' para sí o 'N' para no. Intente nuevamente.")
        descuento = input(f"¿El producto {i+1} tiene descuento? (S/N): ").lower()
    
    total_sin_descuentos += precio
    if descuento == 's':
        total_con_descuentos += precio * 0.9  # Aplicar 10% de descuento
    else:
        total_con_descuentos += precio

ahorro_total = total_sin_descuentos - total_con_descuentos
promedio_por_producto = total_con_descuentos / cantidad_productos if cantidad_productos > 0 else 0

print("\nDetalles de la compra:")

print(f"Cliente: {nombre_cliente.title()}")
print(f"Cantidad de productos: {cantidad_productos}")
print(f"Total sin descuentos: ${total_sin_descuentos:.2f}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio_por_producto:.2f}")
