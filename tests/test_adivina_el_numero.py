"""Pruebas automatizadas del proyecto Adivina el número."""
import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "codigo"))
import adivina_el_numero as juego


def pistas_para(numero):
    """Genera las pistas correctas para un número secreto."""
    minimo, maximo = 1, 100
    respuestas = []
    while minimo <= maximo:
        propuesta = juego.calcular_propuesta(minimo, maximo)
        if numero == propuesta:
            respuestas.append("c")
            return respuestas
        respuesta = "m" if numero > propuesta else "n"
        respuestas.append(respuesta)
        intervalo = juego.actualizar_intervalo(minimo, maximo, propuesta,
                                               juego.normalizar_respuesta(respuesta))
        minimo, maximo = intervalo
    raise AssertionError("No se encontró el número dentro del rango.")


class TestFuncionesPuras(unittest.TestCase):
    def test_calcula_punto_medio(self):
        self.assertEqual(juego.calcular_propuesta(1, 100), 50)
        self.assertEqual(juego.calcular_propuesta(51, 100), 75)

    def test_normaliza_respuestas(self):
        self.assertEqual(juego.normalizar_respuesta(" M "), "mayor")
        self.assertEqual(juego.normalizar_respuesta("MENOR"), "menor")
        self.assertEqual(juego.normalizar_respuesta("c"), "correcto")
        self.assertIsNone(juego.normalizar_respuesta("x"))

    def test_actualiza_intervalo_sin_mutar_entrada(self):
        intervalo = (1, 100)
        resultado = juego.actualizar_intervalo(*intervalo, 50, "mayor")
        self.assertEqual(resultado, (51, 100))
        self.assertEqual(intervalo, (1, 100))

    def test_detecta_intervalo_imposible(self):
        self.assertIsNone(juego.actualizar_intervalo(1, 49, 50, "mayor"))


class TestEjecucionDelJuego(unittest.TestCase):
    def ejecutar_juego(self, entradas):
        salida = io.StringIO()
        with patch("builtins.input", side_effect=entradas):
            with contextlib.redirect_stdout(salida):
                resultado = juego.jugar()
        return resultado, salida.getvalue()

    def test_encuentra_todos_los_numeros_del_rango(self):
        for numero in range(1, 101):
            with self.subTest(numero=numero):
                resultado, salida = self.ejecutar_juego(pistas_para(numero))
                self.assertTrue(resultado)
                self.assertIn(f"Tu número es {numero}.", salida)

    def test_rechaza_entrada_invalida(self):
        resultado, salida = self.ejecutar_juego(["x", "c"])
        self.assertTrue(resultado)
        self.assertIn("Opción no válida", salida)

    def test_repite_pregunta_ante_pista_contradictoria(self):
        resultado, salida = self.ejecutar_juego(["n", "n", "n", "n", "n", "n", "c"])
        self.assertTrue(resultado)
        self.assertIn("contradice las respuestas anteriores", salida)
        self.assertIn("Tu número es 1.", salida)

    def test_muestra_conteo_de_intentos(self):
        resultado, salida = self.ejecutar_juego(["c"])
        self.assertTrue(resultado)
        self.assertIn("1 intento(s)", salida)


if __name__ == "__main__":
    unittest.main(verbosity=2)
