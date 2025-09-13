import random

def datos_temperatura():
    actual = int(input("Ingrese temperatura actual: "))
    deseada = int(input("Ingrese temperatura deseada: "))
    return actual, deseada

def ajustar_temperatura(actual, deseada):
    while abs(actual - deseada) > 1:
        if actual > deseada:
            print("Aire acondicionado encendido...")
            actual -= random.randint(1, 2)
        else:
            print("Calefacción encendida...")
            actual += random.randint(1, 2)
        print(f"Temp actual: {actual}°C")
    return actual

def mostrar_ajuste(actual, deseada):
    print(f"Temperatura ajustada: {actual}°C (meta: {deseada}°C)")

act, des = datos_temperatura()
final = ajustar_temperatura(act, des)
mostrar_ajuste(final, des)
