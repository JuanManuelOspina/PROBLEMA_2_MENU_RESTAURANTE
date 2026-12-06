
# PROBLEMA 2: PROMOCIONES EN EL MENU DE UN RESTAURANTE

# 1. Crear la matriz con los productos del restaurante
# Cada producto contiene: Nombre, Categoria y Precio base

menu = [
    ["Hamburguesa", "Comidas rapidas", 25000],
    ["Pizza", "Comidas rapidas", 35000],
    ["Perro caliente", "Comidas rapidas", 18000],
    ["Ensalada", "Saludable", 15000],
    ["Jugo natural", "Bebidas", 8000],
    ["Limonada", "Bebidas", 12000],
    ["Pasta", "Platos especiales", 30000]
]

# 2. Definir las condiciones de la promocion
categoria_objetivo = "Comidas rapidas"
umbral_precio = 20000
descuento = 0.15


# 3. Funcion para calcular el precio final del producto
def calcular_precio_final(precio_base, categoria):

    # Verificar si el producto cumple las condiciones
    if categoria == categoria_objetivo and precio_base > umbral_precio:

        # Aplicar el descuento del 15%
        precio_final = precio_base * (1 - descuento)

    else:
        # Mantener el precio original si no cumple
        precio_final = precio_base

    return precio_final


# 4. Mostrar los resultados de la promocion
print("========== MENU DEL RESTAURANTE ==========")
print("PROMOCION: 15% DE DESCUENTO")
print("Categoria objetivo:", categoria_objetivo)
print("Precio minimo para aplicar:", umbral_precio)
print("------------------------------------------")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Calcular el precio final
    precio_final = calcular_precio_final(precio_base, categoria)

    # Mostrar los resultados
    print("Producto:", nombre)
    print("Precio base: $", format(precio_base, ",.0f"))
    print("Precio final: $", format(precio_final, ",.0f"))

    if precio_final < precio_base:
        print("Promocion aplicada: 15% de descuento")
    else:
        print("Promocion aplicada: No")

    print("------------------------------------------")

