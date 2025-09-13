def leer_limite():
    return int(input("Ingrese un número entero positivo: "))

def separar_listas(limite):
    pares = [i for i in range(1, limite+1) if i % 2 == 0]
    impares = [i for i in range(1, limite+1) if i % 2 != 0]
    return pares, impares

def imprimir_listas(pares, impares):
    print("Pares:", pares)
    print("Impares:", impares)

n = leer_limite()
pares, impares = separar_listas(n)
imprimir_listas(pares, impares)
