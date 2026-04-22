def eliminar_duplicados(lista):
    if not isinstance(lista, list):
        return "Error: el input debe ser una lista"

    elementos_unicos = []
    elementos_vistos = set()

    for elemento in lista:
        if elemento not in elementos_vistos:
            elementos_unicos.append(elemento)
            elementos_vistos.add(elemento)

    return elementos_unicos


# PRUEBAS
print("Prueba 1:", eliminar_duplicados([1, 2, 2, 3, 4, 4]))
print("Prueba 2:", eliminar_duplicados([]))
print("Prueba 3:", eliminar_duplicados([7, 7, 7, 7]))
print("Prueba 4:", eliminar_duplicados([1, 2, 3, 4]))
print("Prueba 5:", eliminar_duplicados([5, 3, 5, 2, 3, 1]))