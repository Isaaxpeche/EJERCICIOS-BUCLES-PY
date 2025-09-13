def pedir_numero():
    return int(input("Ingrese un número entero positivo: "))

def calcular_suma_pares(limite):
    total = 0
    for i in range(2, limite+1, 2):
        total += i
    return total

def mostrar_suma(total):
    print(f"La suma de los números pares es: {total}")

n = pedir_numero()
resultado = calcular_suma_pares(n)
mostrar_suma(resultado)
