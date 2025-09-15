#Programa 9
#María Fernanda Quintero Ramírez
descripciones = ["Taladro", "Martillo", "Clavos", "Destornillador", "Serrucho",
                 "Pinzas", "Cinta métrica", "Broca", "Llave inglesa", "Tornillos"]
cantidades = [5, 10, 100, 8, 4, 6, 12, 20, 3, 200]
precios = [350.00, 120.00, 50.00, 80.00, 150.00, 90.00, 60.00, 40.00, 180.00, 30.00]
for i in range(0,10):
    print(cantidades[i], descripciones[i], "$" + str(precios[i]))
