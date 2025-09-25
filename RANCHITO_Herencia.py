
def calcular_superficie():
    
    superficie_inicial = float(input("Ingrese la superficie inicial de m² del terreno: "))
    generaciones = int(input("Ingrese el número de generaciones (máximo 50): "))
    herederos = int(input("Ingrese el número de herederos por generación: "))

    if generaciones < 0 or generaciones > 50:
        print("El número de generaciones debe estar entre 0 y 50.")
        return
    if herederos <= 0:
        print("El número de herederos debe ser mayor que 0.")
        return

    superficie_final = superficie_inicial / (herederos ** generaciones)

    print(f"\nDespués de {generaciones} generaciones, a un heredero de esta generacion le corresponde:")
    print(f"{superficie_final:.4f} unidades de superficie de m² del terreno")

calcular_superficie()
