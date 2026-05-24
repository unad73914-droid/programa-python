# ==========================================
# FASE 5 - EVALUACIÓN FINAL POA
# Problema 3 - Inventario y Reabastecimiento
# ==========================================

# Matriz de inventario
inventario = [
    ["A101", "Teclado", 5, 10],
    ["A102", "Mouse", 15, 10],
    ["A103", "Monitor", 3, 8],
    ["A104", "Impresora", 7, 7],
    ["A105", "Parlantes", 2, 6]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Mostrar reporte
print("======================================")
print("REPORTE DE REABASTECIMIENTO")
print("======================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Código:", codigo)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", pedido)
    print("-----------------------------------")
