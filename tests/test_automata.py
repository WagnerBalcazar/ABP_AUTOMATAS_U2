import unittest
from automata import ALFABETO, ESTADOS, clasificar, simular, transiciones


class TestAutomata(unittest.TestCase):
    def test_todas_las_transiciones(self):
        esperado = {
            "q0": {"g": "q1", "f": "q6", "e": "q6", "a": "q6", "d": "q6"},
            "q1": {"g": "q6", "f": "q2", "e": "q6", "a": "q6", "d": "q6"},
            "q2": {"g": "q6", "f": "q6", "e": "q3", "a": "q6", "d": "q6"},
            "q3": {"g": "q6", "f": "q6", "e": "q6", "a": "q4", "d": "q5"},
            "q4": {"g": "q6", "f": "q6", "e": "q6", "a": "q6", "d": "q6"},
            "q5": {"g": "q1", "f": "q6", "e": "q6", "a": "q6", "d": "q6"},
            "q6": {"g": "q6", "f": "q6", "e": "q6", "a": "q6", "d": "q6"},
        }
        reales = transiciones()
        self.assertEqual(ESTADOS, tuple(esperado))
        self.assertEqual(ALFABETO, ("g", "f", "e", "a", "d"))
        self.assertEqual(reales, esperado)
        for estado, eventos in esperado.items():
            for evento, destino in eventos.items():
                with self.subTest(estado=estado, evento=evento):
                    self.assertEqual(reales[estado][evento], destino)

    def test_casos_del_abp(self):
        casos = (
            ("gfea", "q4", "ACEPTADA"),
            ("gfedgfea", "q4", "ACEPTADA"),
            ("gfedgfedgfea", "q4", "ACEPTADA"),
            ("fg", "q6", "RECHAZADA (estado trampa)"),
            ("gea", "q6", "RECHAZADA (estado trampa)"),
            ("gfa", "q6", "RECHAZADA (estado trampa)"),
            ("gfd", "q6", "RECHAZADA (estado trampa)"),
            ("gfeda", "q6", "RECHAZADA (estado trampa)"),
            ("gfeaa", "q6", "RECHAZADA (estado trampa)"),
            ("gfeag", "q6", "RECHAZADA (estado trampa)"),
            ("gfe", "q3", "INCOMPLETA"),
            ("gfed", "q5", "INCOMPLETA"),
        )
        for secuencia, estado, resultado in casos:
            with self.subTest(secuencia=secuencia):
                self.assertEqual(simular(secuencia)[0], estado)
                self.assertEqual(clasificar(estado), resultado)

    def test_entradas_vacias_y_fuera_del_alfabeto(self):
        self.assertEqual(simular("")[0], "q0")
        self.assertEqual(clasificar("q0"), "INCOMPLETA")
        self.assertEqual(simular("gfe!")[0], "q6")
        self.assertEqual(simular("gfe!")[1][-1][1], "!")


if __name__ == "__main__":
    unittest.main()
