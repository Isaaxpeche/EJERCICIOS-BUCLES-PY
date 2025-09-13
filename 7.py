def leer_numero():
    return int(input("Ingrese un número entero: "))

def es_primo(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def mostrar_primo(valido):
    print("Es primo." if valido else "No es primo.")

n = leer_numero()
primo = es_primo(n)
mostrar_primo(primo)