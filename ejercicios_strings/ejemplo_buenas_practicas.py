# FUNDAMENTOS DE PROGRAMACIÓN PARA INGENIERÍA
# FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN
# SECCIÓN DEL CURSO:
# PROFESOR DE TEORÍA:
# PROFESOR DE LABORATORIO:
#
# AUTOR
# NOMBRE:
# RUN:
# CARRERA:

# =============================================================================
# PROBLEMA: Boleta de la cafetería
#
# El pedido de un cliente llega como un string, donde cada letra es un
# producto:   C = café ($1500)   T = té ($1200)
#             S = sándwich ($2500)   K = kuchen ($1800)
#
# Ejemplo: "CCTSK" son 2 cafés, 1 té, 1 sándwich y 1 kuchen.
# Si el pedido tiene 5 o más productos, se descuenta un 10 % del total.
# Se muestra la boleta con la cantidad y el subtotal de cada producto.
# =============================================================================

# SUPUESTOS (siempre se escriben, la tarea lo exige):
# - El pedido solo contiene las letras C, T, S y K, por lo que no se valida.
# - Los precios son números enteros, y el descuento se calcula con división
#   entera (//), así que se descartan los decimales.

# ------------------------------- CONSTANTES --------------------------------
# Los "números mágicos" van aquí, con nombre, y no escritos dentro del código.
PRECIO_CAFE = 1500
PRECIO_TE = 1200
PRECIO_SANDWICH = 2500
PRECIO_KUCHEN = 1800

MINIMO_PARA_DESCUENTO = 5
PORCENTAJE_DESCUENTO = 10


# ------------------------------- FUNCIONES ---------------------------------
# Cada función hace UNA sola cosa, tiene un nombre que dice qué hace y
# explica qué recibe y qué entrega.

def contar_producto(pedido, letra):
    """Cuenta cuántas veces aparece un producto en el pedido.

    Entrada: pedido (str) y letra (str) del producto.
    Salida:  cantidad (int) de veces que aparece la letra.
    """
    cantidad = 0
    for producto in pedido:
        if producto == letra:
            cantidad += 1
    return cantidad


def calcular_subtotal(cantidad, precio):
    """Calcula cuánto se paga por un producto.

    Entrada: cantidad (int) y precio unitario (int).
    Salida:  subtotal (int).
    """
    return cantidad * precio


def calcular_descuento(total, productos):
    """Calcula el descuento por volumen.

    Entrada: total (int) a pagar y productos (int) comprados.
    Salida:  descuento (int); 0 si no alcanza el mínimo de productos.
    """
    if productos >= MINIMO_PARA_DESCUENTO:
        return total * PORCENTAJE_DESCUENTO // 100
    return 0


def mostrar_linea(nombre, cantidad, subtotal):
    """Imprime la línea de la boleta de un producto, si se compró.

    Entrada: nombre (str), cantidad (int) y subtotal (int).
    Salida:  ninguna (solo imprime). No imprime nada si la cantidad es 0.
    """
    if cantidad > 0:
        print(nombre + " x" + str(cantidad) + ": $" + str(subtotal))


# -------------------------------- ENTRADAS ---------------------------------
pedido = input("Ingrese el pedido: ")

# ------------------------------ PROCESAMIENTO ------------------------------
# Paso 1: cuántos de cada producto.
cafes = contar_producto(pedido, "C")
tes = contar_producto(pedido, "T")
sandwiches = contar_producto(pedido, "S")
kuchenes = contar_producto(pedido, "K")

# Paso 2: cuánto cuesta cada uno.
subtotal_cafes = calcular_subtotal(cafes, PRECIO_CAFE)
subtotal_tes = calcular_subtotal(tes, PRECIO_TE)
subtotal_sandwiches = calcular_subtotal(sandwiches, PRECIO_SANDWICH)
subtotal_kuchenes = calcular_subtotal(kuchenes, PRECIO_KUCHEN)

# Paso 3: total, descuento y monto final.
productos = len(pedido)
total = subtotal_cafes + subtotal_tes + subtotal_sandwiches + subtotal_kuchenes
descuento = calcular_descuento(total, productos)
total_a_pagar = total - descuento

# --------------------------------- SALIDA ----------------------------------
mostrar_linea("Café", cafes, subtotal_cafes)
mostrar_linea("Té", tes, subtotal_tes)
mostrar_linea("Sándwich", sandwiches, subtotal_sandwiches)
mostrar_linea("Kuchen", kuchenes, subtotal_kuchenes)
print("Total: $" + str(total))
print("Descuento: $" + str(descuento))
print("A pagar: $" + str(total_a_pagar))
