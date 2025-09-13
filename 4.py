def pedir_temperaturas():
    return list(map(float, input("Ingrese temperaturas en °C separadas por espacio: ").split()))

def convertir_fahrenheit(lista_celsius):
    return [(c * 9/5) + 32 for c in lista_celsius]

def mostrar_conversion(celsius, fahrenheit):
    for c, f in zip(celsius, fahrenheit):
        print(f"{c} °C = {f:.2f} °F")

celsius = pedir_temperaturas()
fahrenheit = convertir_fahrenheit(celsius)
mostrar_conversion(celsius, fahrenheit)
