#Tienda de mascotas: alimento por tipo de animal
#Pide el tipo de mascota:
# perro
# gato
# conejo
#Luego muestra una recomendación de alimento según el animal.
#Practica: comparaciones con texto.
print("Bienvenido a TIENDA DE MASCOTA RIWI\n")

# mascotas = ["perro", "gato", "conejo"]
# print("Estos son los tipos de mascotas podemos recomendarle su alimentacion:")
# for mascota in mascotas:
#     print(mascota)
# tipo_mascota = input("Que tipo de mascota tiene: ")
# if tipo_mascota == "perro":
#     print("Su alimentacion recomendada es concentrado")
# elif tipo_mascota == "gato":
#     print("Su alimentacion recomendada es leche")
# else:
#     print("Su alimentacion recomendada es zanahoria")

mascotas = [
    {
        'animal':'perro',
        'alimentacion' : 'La alimentación del perro debe ser proteínas, grasas, fibra, vitaminas y minerales según su edad, tamaño y nivel de actividad'
    },
    {  'animal':'gato',
        'alimentacion' : 'La alimentación de los gatos debe basarse principalmente en proteína de origen animal (carne o pescado)'
    },
    {'animal':'conejo',
        'alimentacion' : 'requiere un aporte constante de fibra para funcionar correctamente y desgastar sus dientes, que nunca dejan de crecer. '
    }
]
print("Estos son las siguientes mascotas el cual tenemos informacion:")
for mascota in mascotas:
    print(f"{mascota['animal']}")

eleccion = input("\n¿Que mascota tiene el dueño?: ").lower()
for mascota in mascotas:
    if mascota['animal'] == eleccion:
        print(f"Alimentacion a tener en cuenta: {mascota['alimentacion']}")

