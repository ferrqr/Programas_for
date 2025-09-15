#Programa 7
#Maria Fernanda Quintero Ramirez
adultos = 0
for i in range(1,21):
    edad=int(input("Ingresa la edad: "))
    if edad >= 18:
        adultos = adultos + 1
print("Cantidad de adultos:", adultos)
