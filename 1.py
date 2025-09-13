import math


def triangulo():
    lado = float(input("Ingrese el lado del triángulo: "))
    area = (math.sqrt(3) / 4) * lado ** 2
    perimetro = 3 * lado
    print(f"Área del triángulo: {area:.2f}")
    print(f"Perímetro del triángulo: {perimetro:.2f}\n")


def cuadrado():
    lado = float(input("Ingrese el lado del cuadrado: "))
    area = lado ** 2
    perimetro = 4 * lado
    print(f"Área del cuadrado: {area:.2f}")
    print(f"Perímetro del cuadrado: {perimetro:.2f}\n")

def circunferencia():
    radio = float(input("Ingrese el radio de la circunferencia: "))
    area = math.pi * radio ** 2
    perimetro = 2 * math.pi * radio
    print(f"Área de la circunferencia: {area:.2f}")
    print(f"Perímetro (longitud) de la circunferencia: {perimetro:.2f}\n")

while True:
    print("=== MENÚ DE OPCIONES ===")
    print("1. Triángulo")
    print("2. Cuadrado")
    print("3. Circunferencia")
    print("4. Salir")

    opcion = input("Elija una opción: ")

    if opcion == "1":
        triangulo()
    elif opcion == "2":
        cuadrado()
    elif opcion == "3":
        circunferencia()
    elif opcion == "4":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Intente de nuevo.\n")

