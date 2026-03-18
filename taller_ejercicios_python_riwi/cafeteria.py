#Cafetería: total de una compra sencilla
#En una cafetería venden:
# café = 4000
# té = 3500
# jugo = 5000
#Pide al usuario qué bebida quiere y cuántas unidades desea comprar.
#Luego muestra el total a pagar.
#Practica: condicionales, variables, multiplicación


menus = [
    {
        "name" : "cafe",
        "valor" : 4000
    },
    {
        "name" : "tè",
        "valor" : 3500
    },
    {
        "name" : "jugo",
        "valor": 5000
    }
]




print("*** Listado de productos ***\n")
num_opcion = 0
for menu in menus:
    print(f"opcion #{num_opcion + 1} {menu['name']}, valor:{menu['valor']}")
    num_opcion += 1

bebidas = int(input("\nElija su opciòn de bebida: "))
cantidad= int(input("Elija cantidad: "))

def operacion(menus, bebidas, cantidad):
    valor_pagar = menus[bebidas - 1]["valor"] * cantidad
    valor_pagar = float(valor_pagar)
    return valor_pagar

pagar = operacion(menus, bebidas, cantidad)


print("\n *** FACTURA ***\n")
print(f"Producto: {menus[bebidas - 1]['name']}")
print(f"Valor:  {menus[bebidas - 1]['valor']}")
print(f"Cantidad: {cantidad}")
print(f"Total a pagar: {pagar}")






