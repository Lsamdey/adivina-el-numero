"""Proyecto integrador: Adivina el número mediante búsqueda binaria.

La lógica del algoritmo se separa de la entrada/salida mediante funciones
puras que reciben datos y devuelven resultados sin modificar variables externas.
"""

OPCIONES = {
    "m": "mayor", "mayor": "mayor",
    "n": "menor", "menor": "menor",
    "c": "correcto", "correcto": "correcto",
}


def calcular_propuesta(minimo, maximo):
    """Devuelve el punto medio del intervalo sin modificar sus argumentos."""
    return (minimo + maximo) // 2


def normalizar_respuesta(entrada):
    """Convierte una entrada en mayor/menor/correcto; devuelve None si no vale."""
    return OPCIONES.get(entrada.strip().lower())


def actualizar_intervalo(minimo, maximo, propuesta, respuesta):
    """Devuelve el nuevo intervalo como tupla o None si la pista es contradictoria.

    Esta función es pura: no imprime, no solicita datos y no modifica el estado
    recibido. 'mayor' significa que el secreto supera la propuesta.
    """
    if respuesta == "mayor":
        nuevo_intervalo = (propuesta + 1, maximo)
    elif respuesta == "menor":
        nuevo_intervalo = (minimo, propuesta - 1)
    else:
        return (minimo, maximo)

    nuevo_minimo, nuevo_maximo = nuevo_intervalo
    return nuevo_intervalo if nuevo_minimo <= nuevo_maximo else None


def obtener_respuesta():
    """Solicita una pista y valida la entrada del usuario."""
    while True:
        entrada = input("¿Tu número es (M)ayor, me(N)or o (C)orrecto? ")
        respuesta = normalizar_respuesta(entrada)
        if respuesta is not None:
            return respuesta
        print("Opción no válida. Escribe M, N o C.")


def jugar():
    """Ejecuta una partida y devuelve True cuando encuentra el número."""
    minimo, maximo = 1, 100
    intentos = 0

    print("\nPiensa en un número entero entre 1 y 100.")
    print("No lo digas. Yo intentaré descubrirlo.\n")

    while minimo <= maximo:
        propuesta = calcular_propuesta(minimo, maximo)
        intentos += 1
        print(f"Intento {intentos}: ¿Tu número es {propuesta}?")

        while True:
            respuesta = obtener_respuesta()
            if respuesta == "correcto":
                print(f"¡Lo encontré! Tu número es {propuesta}.")
                print(f"Lo descubrí en {intentos} intento(s).")
                return True

            nuevo_intervalo = actualizar_intervalo(
                minimo, maximo, propuesta, respuesta
            )
            if nuevo_intervalo is not None:
                minimo, maximo = nuevo_intervalo
                break

            print(
                "Esa pista contradice las respuestas anteriores. "
                "Por favor, corrige tu respuesta."
            )

    return False


def main():
    """Controla el ciclo general del programa y la repetición de partidas."""
    print("=" * 45)
    print("          JUEGO: ADIVINA EL NÚMERO")
    print("=" * 45)

    while True:
        jugar()
        otra = input("\n¿Quieres jugar otra vez? (s/n): ").strip().lower()
        if otra not in ("s", "si", "sí"):
            print("\nGracias por jugar. ¡Hasta pronto!")
            break


if __name__ == "__main__":
    main()
