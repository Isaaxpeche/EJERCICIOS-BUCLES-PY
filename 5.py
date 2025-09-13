def ingresar_numero():
    return int(input("Ingrese un número entero: "))

def generar_tabla(num):
    return [f"{num} x {i} = {num*i}" for i in range(1, 11)]

def mostrar_tabla(tabla):
    for fila in tabla:
        print(fila)

numero = ingresar_numero()
tabla = generar_tabla(numero)
mostrar_tabla(tabla)
