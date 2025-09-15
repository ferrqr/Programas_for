#Programa 7
#Maria Fernanda Quintero Ramirez
positivos=0
negativos=0
for i in range(1,21):
    num=int(input("Ingresa un numero: "))
    if num <= 0:
        negativos = negativos + 1
    else:
        positivos = positivos + 1
print("Numeros positivos:", positivos)
print("Numeros negativos:", negativos)
