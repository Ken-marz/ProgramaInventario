# Evaluación Final POA - Fase 5 (Fundamentos de Programación - 213022)
# Problema 3: Gestión de inventario y cálculo de reabastecimiento

# Matriz de artículos: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["ART-01", "Cable UTP Cat6", 12, 20],
    ["ART-02", "Conector RJ45", 85, 50],
    ["ART-03", "Switch 8 puertos", 3, 5],
    ["ART-04", "Canaleta plástica", 18, 18],
    ["ART-05", "Ponchadora de red", 2, 6],
]


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """Determina la cantidad exacta a pedir según el stock actual y mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(matriz_inventario: list) -> None:
    """Recorre la matriz e imprime el artículo y la cantidad a solicitar."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for articulo in matriz_inventario:
        _codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")


if __name__ == "__main__":
    generar_reporte_reabastecimiento(inventario)
