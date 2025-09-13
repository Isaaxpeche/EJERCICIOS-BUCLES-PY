def pedir_numero():
    return int(input("Ingrese un número: "))

def contar_digitos(num):
    return len(str(num))

def presentar_digitos(cantidad):
    print(f"El número tiene {cantidad} dígitos.")

numero = pedir_numero()
digitos = contar_digitos(numero)
presentar_digitos(digitos)