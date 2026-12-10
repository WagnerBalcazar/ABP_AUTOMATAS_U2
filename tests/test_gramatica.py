import unittest
from gramatica import PRODUCCIONES, derivar, rendimiento


class TestGramatica(unittest.TestCase):
    def test_detalles_validos(self):
        for detalles in range(1, 5):
            cadena = "acxdeyfg" + "izj" * detalles + "hb"
            with self.subTest(detalles=detalles):
                aceptada, pasos, arbol = derivar(cadena)
                self.assertTrue(aceptada)
                self.assertIsNotNone(arbol)
                self.assertEqual(pasos[-1], cadena)
                self.assertEqual(rendimiento(arbol), cadena)

    def test_cadenas_invalidas(self):
        invalidas = (
            # Seis casos documentados en JFLAP, incluyendo el contenedor vacío.
            "acxdeyfgizhb", "acxdeyfhb", "cxd", "acxdeyfghb",
            # Casos adicionales conservados de la auditoría anterior.
            "acxdeyfgizjh", "", "acxdeyfgizjhbextra",
            "acxdeyfgizxjhb", "aeyfcxdgizjhb",
        )
        for cadena in invalidas:
            with self.subTest(cadena=cadena):
                self.assertFalse(derivar(cadena)[0])

    def test_producciones_formales(self):
        self.assertEqual(PRODUCCIONES, (
            "S → aIFDb", "I → cTd", "F → eUf", "D → gLh",
            "L → LiVj", "L → iVj", "T → x", "U → y", "V → z",
        ))


if __name__ == "__main__":
    unittest.main()
