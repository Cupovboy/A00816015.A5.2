# pylint: disable=invalid-name
"""
Programa para calcular el total de ventas basado en un catálogo de precios.
"""

import json
import sys
import time


def load_json_file(file_path):
    """Carga un archivo JSON y maneja errores de lectura."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError) as error:
        print(f"Error al procesar el archivo {file_path}: {error}")
        return None


def compute_total_sales(catalogue, sales):
    """Calcula el costo total buscando cada producto en el catálogo."""
    total_cost = 0
    # Crear un diccionario para búsqueda rápida (O(1))
    prices = {item['title']: item['price'] for item in catalogue
              if 'title' in item and 'price' in item}

    for sale in sales:
        product = sale.get('Product')
        quantity = sale.get('Quantity', 0)
        if product in prices:
            total_cost += prices[product] * quantity
        else:
            print(f"W: Producto '{product}' no encontrado.")
    return total_cost


def main():
    """Función principal para ejecutar el cálculo de ventas."""
    if len(sys.argv) != 3:
        print("Mala manera de llamar el programa uso correcto: python"
              " computeSales.py priceCatalogue.json salesRecord.json")
        return

    start_time = time.time()

    catalogue_data = load_json_file(sys.argv[1])
    sales_data = load_json_file(sys.argv[2])

    if catalogue_data is None or sales_data is None:
        return

    total = compute_total_sales(catalogue_data, sales_data)
    elapsed_time = time.time() - start_time

    # Formato de salida legible para humanos (Req 2 y Req 7)
    output = (
        f"TOTAL DE VENTAS: ${total:,.2f}\n"
        f"Tiempo de ejecución: {elapsed_time:.4f} segundos\n"
    )

    print(output)
    with open("SalesResults.txt", "w", encoding='utf-8') as out_file:
        out_file.write(output)


if __name__ == "__main__":
    main()
