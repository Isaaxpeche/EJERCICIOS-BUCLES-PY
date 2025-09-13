def leer_palabra():
    return input("Ingrese una palabra: ").lower()

def verificar_palindromo(palabra):
    return palabra == palabra[::-1]

def resultado_palindromo(es_valido):
    print("Es palíndromo." if es_valido else "No es palíndromo.")

palabra = leer_palabra()
es_valido = verificar_palindromo(palabra)
resultado_palindromo(es_valido)
