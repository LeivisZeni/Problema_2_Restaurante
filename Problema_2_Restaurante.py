#NOMBRE DEL ESTUDIANTE:LEIVIS ZENITH CASTRO SOTO
#GRUPO: 34
#PROGRAMA: INGENIERIA INDUSTRIAL
#CODIGO FUENTE:AUTORIA PROPIA


# PROBLEMA 2: MENU DE RESTAURANTE CON PROMOCIONES

# R1. Crear matriz con seis productos
matriz_productos = [
    ["Hamburguesa", "Comida rápida", 18000],
    ["Ensalada César", "Saludable", 20000],
    ["Jugo natural", "Bebidas", 8000],
    ["Pastel de chocolate", "Postres", 16000],
    ["Café americano", "Cafetería", 7000],
    ["Pizza personal", "Comida italiana", 25000]
]

# Definir condiciones de la promocion
categoria_objetivo = "Comida rápida"
umbral = 15000
descuento = 0.15


# Funcion para validar los datos de la matriz
def validar_matriz(matriz):

    if len(matriz) < 6:
        return False

    categorias = []

    for producto in matriz:

        if len(producto) != 3:
            return False

        nombre, categoria, precio_base = producto

        if not isinstance(nombre, str) or not nombre.strip():
            return False

        if not isinstance(categoria, str) or not categoria.strip():
            return False

        if not isinstance(precio_base, (int, float)):
            return False

        if precio_base < 0:
            return False

        categorias.append(categoria.strip().lower())

    # Verificar que las categorias sean diferentes
    if len(categorias) != len(set(categorias)):
        return False

    return True


# R2. Funcion para calcular el precio final
def calcular_precio_final(precio_base, categoria,
                          categoria_objetivo, umbral, descuento):

    # R3. Evaluar las condiciones de la promocion
    if (categoria.strip().lower() == categoria_objetivo.strip().lower()
            and precio_base > umbral):

        # R4. Aplicar descuento del 15 %
        valor_descuento = precio_base * descuento
        precio_final = precio_base - valor_descuento

    else:
        # R5. Mantener el precio base
        precio_final = precio_base

    return precio_final


# R6. Funcion para mostrar los resultados
def mostrar_resultados(matriz):

    print("\n========== MENU DEL RESTAURANTE ==========")
    print("Categoria objetivo:", categoria_objetivo)
    print("Umbral de precio: $", format(umbral, ",.0f"))
    print("Descuento: 15 %")
    print("------------------------------------------")

    # Recorrer los productos de la matriz
    for producto in matriz:

        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # Calcular el precio final
        precio_final = calcular_precio_final(
            precio_base,
            categoria,
            categoria_objetivo,
            umbral,
            descuento
        )

        # Mostrar los resultados
        print("\nProducto:", nombre)
        print("Categoria:", categoria)
        print("Precio base: $", format(precio_base, ",.0f"))
        print("Precio final: $", format(precio_final, ",.0f"))

        if precio_final < precio_base:
            print("Promocion aplicada: 15 %")
        else:
            print("Promocion aplicada: No")


# Ejecutar el programa principal
try:

    if validar_matriz(matriz_productos):
        mostrar_resultados(matriz_productos)

    else:
        print("Error: La matriz contiene datos incorrectos o categorias repetidas.")

except (ValueError, TypeError) as error:
    print("Se produjo un error en los datos:", error)


