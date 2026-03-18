#Cine: entrada según edad
#El precio de la entrada cambia así:
# niños menores de 12 → 8000
# adultos de 12 a 59 → 12000
# mayores de 60 → 9000
#Pide la edad del cliente y muestra cuánto debe pagar.
#Practica: condicionales.
print("Bienvenido a CINERIWI")
rangos= [
    (0,11, 8000),
    (12,59,12000),
    (60,100,900)
]

edad= int(input("Ingrese edad: "))

for minimo, maximo, precio in rangos:
    if minimo <= edad <= maximo:
        print(f"Valor de su entrada: {precio}")