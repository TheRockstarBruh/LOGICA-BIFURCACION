# Proyecto Modulo 2 - Logica de bifurcacion y estructuras de control
# Autor: Ricardo Llera


def validar_longitud():
    print("\n--- Reto 1: Longitud de una palabra ---")
    intentos = []

    while True:
        palabra = input("Escribe una palabra (de 4 a 8 letras): ").strip()
        intentos.append(palabra)
        longitud = len(palabra)

        if longitud < 4:
            print(f"Hacen falta letras. Solo tiene {longitud} letras.\n")
        elif longitud > 8:
            print(f"Sobran letras. Tiene {longitud} letras.\n")
        else:
            print(f"Palabra correcta. '{palabra}' tiene {longitud} letras.")
            print(f"Palabras intentadas: {intentos}")
            break


def encontrar_cuadrante():
    print("\n--- Reto 2: Encuentra el cuadrante ---")
    cuadrantes = ("Cuadrante I", "Cuadrante II", "Cuadrante III", "Cuadrante IV")

    while True:
        try:
            # Captura de datos y casting de string a float
            x = float(input("Ingresa X: "))
            y = float(input("Ingresa Y: "))

            if x == 0 or y == 0:
                print("Error: Ninguna coordenada puede ser 0. Intenta otra vez.\n")
                continue

            if x > 0 and y > 0:
                ubicacion = cuadrantes[0]
            elif x < 0 and y > 0:
                ubicacion = cuadrantes[1]
            elif x < 0 and y < 0:
                ubicacion = cuadrantes[2]
            else:
                ubicacion = cuadrantes[3]

            print(f"El punto ({x}, {y}) esta en el {ubicacion}.")
            break

        except ValueError:
            print("Error: Debes ingresar solo numeros.\n")


def menu():
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1. Validar longitud de palabra")
        print("2. Identificar cuadrante cartesiano")
        print("3. Salir")

        opcion = input("Elige una opcion (1-3): ").strip()

        if opcion == "1":
            validar_longitud()
        elif opcion == "2":
            encontrar_cuadrante()
        elif opcion == "3":
            print("Programa finalizado.")
            break
        else:
            print("Opcion no valida, elige 1, 2 o 3.")


if __name__ == "__main__":
    menu()
