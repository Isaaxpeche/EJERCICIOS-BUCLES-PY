def datos_iluminacion():
    hora = int(input("Ingrese la hora (0-23): "))
    en_casa = input("¿Hay alguien en casa? (si/no): ").lower() == "si"
    return hora, en_casa

def decidir_luces(hora, en_casa):
    if 18 <= hora or hora < 6:
        return "Luces encendidas" if en_casa else "Luces apagadas"
    return "Luces apagadas"

def mostrar_luces(resultado):
    print(resultado)

hora, en_casa = datos_iluminacion()
estado = decidir_luces(hora, en_casa)
mostrar_luces(estado)