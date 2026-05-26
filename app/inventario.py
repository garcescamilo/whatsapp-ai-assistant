from app.sheets import obtener_inventario


def buscar_productos(categoria):

    inventario = obtener_inventario()

    productos_filtrados = []

    for item in inventario:

        if item["Categoría"].lower() == categoria.lower():

            productos_filtrados.append(item)

    return productos_filtrados