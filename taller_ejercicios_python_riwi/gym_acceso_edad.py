#Gimnasio: acceso por edad
#Un gimnasio ofrece clases según la edad:
# menor de 13 → no puede ingresar
# de 13 a 17 → clase juvenil
# de 18 a 59 → clase general
# 60 o más → clase senior
#Pide la edad de una persona y muestra a qué grupo pertenece.
#Practica: if, elif, else.
print("Bievenido a Gimnasio Riwi")
rango = [
    (0,12,"no puede ingresar"),
    (13,17,"clase juvenil"),
    (18,59,"clase general"),
    (60,100,"clase senior")
]
edad = int(input("Ingrese edad de la persona: "))
for minimo, maximo, clase in rango:
    if minimo <= edad <= maximo:
        print(f"Usted pertenece al grupo de: {clase}")
        break
