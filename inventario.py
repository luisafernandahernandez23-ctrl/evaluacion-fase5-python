"""
Evaluación Final POA - Fase 5
Problema 3: Determinación de artículos a reabastecer en un inventario.
"""


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a pedir para un artículo según su stock.

    Reglas:
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual).
    - Si stock_actual >= stock_minimo: retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(inventario: list[list]) -> list[dict]:
    """
    Recorre la matriz de inventario y calcula la cantidad a solicitar
    para cada artículo.
    """
    reporte = []

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        reporte.append({
            "codigo": codigo,
            "nombre": nombre,
            "stock_actual": stock_actual,
            "stock_minimo": stock_minimo,
            "cantidad_a_pedir": cantidad_pedir,
        })

    return reporte


def mostrar_reporte(reporte: list[dict]) -> None:
    """Imprime en consola la lista de artículos y la cantidad a solicitar."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for item in reporte:
        print(
            f"- {item['nombre']} (Código: {item['codigo']}): "
            f"Cantidad a pedir = {item['cantidad_a_pedir']} "
            f"[Actual: {item['stock_actual']} / Mínimo: {item['stock_minimo']}]"
        )

    articulos_a_pedir = sum(1 for item in reporte if item["cantidad_a_pedir"] > 0)
    unidades_totales = sum(item["cantidad_a_pedir"] for item in reporte)
    print("-" * 50)
    print(f"Artículos que requieren reabastecimiento: {articulos_a_pedir}")
    print(f"Total de unidades a solicitar: {unidades_totales}")


def main() -> None:
    # Matriz con 6 artículos: [Código, Nombre, Stock actual, Stock mínimo requerido]
    matriz_inventario = [
        ["ART-01", "Teclado mecánico", 4, 10],
        ["ART-02", "Mouse inalámbrico", 15, 10],
        ["ART-03", "Cable HDMI 2.0", 12, 12],
        ["ART-04", "Monitor 24 pulgadas", 2, 6],
        ["ART-05", "Memoria USB 64GB", 8, 20],
        ["ART-06", "Base refrigerante", 7, 5],
    ]

    reporte = generar_reporte_reabastecimiento(matriz_inventario)
    mostrar_reporte(reporte)


if __name__ == "__main__":
    main()