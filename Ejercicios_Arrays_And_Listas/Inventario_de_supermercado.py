import random

# Crear arreglo con 500 productos
precios = []

for i in range(500):
    precio = random.randint(1000, 20000)
    precios.append(precio)

# Buscar precio por ID
id_producto = 499
print("El precio del producto", id_producto, "es:", precios[id_producto])



