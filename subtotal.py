def calcular_subtotal(precio, cantidad):
    calcular_subtotal = precio * cantidad
    return calcular_subtotal

def agradecimiento(gracias):
    print("Gracias por su compra")

total = 0
opcion = "S"

while opcion.upper() == "S":
    producto = input("Ingrese el nombre del producto: ")
    cantidad = float(input("Ingrese la cantidad de productos: "))
    precio = float(input("Ingrese el precio del producto: "))

    subtotal = calcular_subtotal(precio, cantidad)
    print(f"{producto} x{cantidad} = ${subtotal}")
    total += subtotal

    opcion = input("¿Registrar otra venta? (S/N): ")

print(f"Total del día: ${total}")
agradecimiento("gracias")