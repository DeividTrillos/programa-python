
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario

Descripción:
    Se tiene una matriz con la información del inventario en el formato
    [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido].
    El programa determina, mediante una función, la cantidad exacta que se
    debe pedir de cada artículo y muestra un informe con el resultado.

Regla de negocio:
    - Si stock actual < stock mínimo  -> cantidad a pedir = stock mínimo - stock actual
    - Si stock actual >= stock mínimo -> cantidad a pedir = 0
"""


# 1. DATOS INICIALES: matriz de inventario (al menos 5 artículos)
#    Cada fila: [código, nombre, stock_actual, stock_minimo]

inventario = [
    ["A001", "Cuaderno argollado", 12, 30],
    ["A002", "Lapicero negro", 150, 100],
    ["A003", "Borrador de nata", 8, 25],
    ["A004", "Resma papel carta", 40, 40],
    ["A005", "Marcador borrable", 5, 20],
    ["A006", "Calculadora científica", 3, 10],
]

# Constantes con la posición de cada columna (hacen el código más legible)
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3



# 2. MÓDULO (FUNCIÓN): calcula la cantidad exacta a pedir

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad que se debe solicitar de un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad



# 3. PROCEDIMIENTO: muestra el informe de reabastecimiento
 
def mostrar_informe(matriz):
    """Recorre la matriz e imprime cada artículo con su cantidad a pedir."""
    print("=" * 62)
    print("        INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'Código':<8}{'Artículo':<26}{'Actual':>8}{'Mínimo':>8}{'Pedir':>10}")
    print("-" * 62)

    total_unidades = 0      # acumulador de unidades a pedir
    articulos_a_pedir = 0   # contador de artículos que necesitan pedido

    for fila in matriz:
        codigo = fila[COL_CODIGO]
        nombre = fila[COL_NOMBRE]
        stock_actual = fila[COL_STOCK_ACTUAL]
        stock_minimo = fila[COL_STOCK_MINIMO]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{codigo:<8}{nombre:<26}{stock_actual:>8}{stock_minimo:>8}{cantidad:>10}")

        total_unidades = total_unidades + cantidad
        if cantidad > 0:
            articulos_a_pedir = articulos_a_pedir + 1

    print("-" * 62)
    print(f"Artículos que requieren reabastecimiento: {articulos_a_pedir}")
    print(f"Total de unidades a solicitar: {total_unidades}")
    print("=" * 62)



# 4. PROGRAMA PRINCIPAL

mostrar_informe(inventario)