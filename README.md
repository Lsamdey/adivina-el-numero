<<<<<<< HEAD
# Adivina el número — Proyecto integrador UIDE

**Estudiante:** David Israel Abril Benavides  
**Asignatura:** Lógica de Programación 1-IIA-1A  
**Institución:** Universidad Internacional del Ecuador (UIDE)  
**Fecha:** Diciembre de 2026

## Descripción
Aplicación de consola en Python en la que el computador descubre un número entero pensado por el usuario, dentro del rango de 1 a 100, mediante búsqueda binaria.

## Objetivo
Aplicar lógica de programación, estructuras de control, funciones, validación, diseño funcional, arquitectura modular, pruebas y control de versiones para resolver un problema interactivo.

## Requisitos
- Python 3.10 o superior.
- No requiere librerías externas ni conexión a internet.

## Ejecución
Desde la carpeta del proyecto:

```bash
python codigo/adivina_el_numero.py
```

## Cómo jugar
1. Piensa en un número entero entre 1 y 100.
2. Lee la propuesta del computador.
3. Responde `M` si tu número es mayor, `N` si es menor o `C` si es correcto.
4. El programa valida las respuestas, actualiza el intervalo y cuenta los intentos.
5. Al finalizar, puedes iniciar otra partida.

## Funcionalidades
- Inicialización de rango y contador.
- Cálculo de la propuesta mediante búsqueda binaria.
- Lectura y validación de respuestas.
- Actualización del límite inferior o superior.
- Detección de pistas contradictorias.
- Conteo de intentos.
- Reinicio de la partida.

## Estructura del repositorio
```text
Proyecto_Integrador_Adivina_Numero/
├── codigo/
│   └── adivina_el_numero.py
├── diagramas/
│   ├── casos_de_uso.png
│   ├── flujo.png
│   └── arquitectura.png
├── documento/
│   └── Proyecto_Integrador_Adivina_el_Numero_UIDE.pdf
└── README.md
```

## Pruebas sugeridas
- Aceptar el primer número propuesto.
- Responder mayor y comprobar que el mínimo avance a propuesta + 1.
- Responder menor y comprobar que el máximo retroceda a propuesta - 1.
- Introducir una opción no válida y comprobar que el programa vuelva a solicitarla.
- Dar pistas contradictorias y comprobar que el programa detecte el rango imposible.
- Iniciar una nueva partida y comprobar que el rango y el contador se reinicien.

## Relación con el impacto de la tecnología en la sociedad
El proyecto muestra cómo una solución informática automatiza una tarea de búsqueda y permite comprender la toma de decisiones mediante algoritmos. También evidencia que la utilidad de la tecnología depende de instrucciones comprensibles, validación de datos y diseño centrado en las personas.

## Autoría
Proyecto académico desarrollado para la asignatura indicada. Las referencias conceptuales se incluyen en el documento PDF.
\n## Video final\nEl archivo `Guion_Video_Final_7_minutos.txt` contiene una guía breve para explicar los diagramas y demostrar el funcionamiento del programa.\n
## Técnicas de programación funcional aplicadas
La implementación separa la lógica del juego de las operaciones de entrada y salida mediante funciones:
- `calcular_propuesta(minimo, maximo)`: calcula el punto medio y devuelve un valor.
- `normalizar_respuesta(entrada)`: transforma la entrada a una opción estándar o devuelve `None`.
- `actualizar_intervalo(minimo, maximo, propuesta, respuesta)`: devuelve una nueva tupla con los límites o `None` si la pista genera un intervalo imposible.

Estas funciones son puras: sus resultados dependen de los argumentos, no solicitan datos ni imprimen mensajes y no modifican el estado recibido. La partida conserva el estado y coordina la interacción; así se separan responsabilidades y se facilita probar la lógica de forma independiente.

## Ejecutar las pruebas automatizadas
Desde la carpeta raíz del proyecto:

```bash
python -m unittest discover -s tests -v
```

La batería actual contiene ocho pruebas: cuatro de funciones puras y cuatro de ejecución del juego, incluida la comprobación de los 100 números posibles.
=======
Adivina el número

Descripción

Este proyecto consiste en un juego desarrollado en Python en el que el computador intenta adivinar un número entre 1 y 100 mediante las respuestas del usuario.

El programa utiliza búsqueda binaria para encontrar el número, reduciendo el rango de posibilidades en cada intento.

Funcionamiento

* El usuario piensa en un número entre 1 y 100.
* El computador propone un número.
* El usuario responde: mayor, menor o correcto.
* El programa ajusta los límites según la respuesta.
* Cuando adivina, muestra el número de intentos.
* El usuario puede jugar nuevamente.

Archivos del proyecto

* adivina_numero.py: código fuente del juego.
* diagrama_adivina_numero.png: diagrama de flujo del programa.

Tecnología utilizada

* Python 3

Autor

David israel abril Benavides
## Evidencia del proyecto

**Video de funcionamiento del programa:**

[Ver video de Adivina el Número en YouTube](https://youtu.be/wYTt9SC66h0?si=kVDZgLZUk0TUMDvV
>>>>>>> df7a9b477d23e845eeebaa305fd34d262f26d9c0
