def jugar():
    print("\n=== ADIVINA EL NUMERO ===")
    print("Piensa en un numero entre 1 y 100.")
    print("El computador intentara adivinarlo.")

    limite_inferior = 1
    limite_superior = 100
    intentos = 0

    while limite_inferior <= limite_superior:
        numero = (limite_inferior + limite_superior) // 2

        print("\n¿Tu numero es", numero, "?")
        respuesta = input(
            "Escribe mayor, menor o correcto: "
        ).lower().strip()

        if respuesta == "mayor":
            limite_inferior = numero + 1

        elif respuesta == "menor":
            limite_superior = numero - 1

        elif respuesta == "correcto":
            intentos += 1
            print("¡Lo adivine!")
            print("Numero de intentos:", intentos)
            return

        else:
            print("Respuesta no valida. Intenta nuevamente.")
            continue

        intentos += 1

    print("Las respuestas fueron inconsistentes.")


while True:
    jugar()
    nuevamente = input(
        "\n¿Quieres jugar otra vez? (si/no): "
    ).lower().strip()

    if nuevamente != "si":
        print("Gracias por jugar.")
        break
    

