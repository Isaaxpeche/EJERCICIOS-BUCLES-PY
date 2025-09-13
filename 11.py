import random
import time

def datos_riego():
    humedad = int(input("Ingrese humedad actual (%): "))
    umbral = int(input("Ingrese umbral deseado (%): "))
    return humedad, umbral

def controlar_riego(humedad, umbral):
    while humedad < umbral:
        print(f"Humedad {humedad}% - Riego activo...")
        time.sleep(1)
        humedad += random.randint(5, 10)
    return humedad

def mostrar_riego(humedad, umbral):
    print(f"Riego detenido. Humedad final: {humedad}% (meta: {umbral}%)")

humedad, umbral = datos_riego()
final = controlar_riego(humedad, umbral)
mostrar_riego(final, umbral)
