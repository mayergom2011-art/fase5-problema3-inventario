# Problema 3 - Reabastecimiento de inventario

# Crear matriz de inventario
inventario = [
    ["001", "Teclado", 5, 10],
    ["002", "Mouse", 15, 10],
    ["003", "Monitor", 3, 8],
    ["004", "Audífonos", 10, 10],
    ["005", "Cable HDMI", 4, 12]
]

# Función para calcular la cantidad a pedir
def calcular_cantidad(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

 # Recorrer la matriz de inventario
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad = calcular_cantidad(stock_actual, stock_minimo)
    print(nombre, "- Cantidad a pedir:", cantidad)     