import unittest

from validador import (
    coincide, fecha_real, clave_factura_valida, clave_valida,
    modulo_11_valido,
)


class TestValidador(unittest.TestCase):
    def test_conjuntos_de_prueba_de_las_cinco_er(self):
        casos = {
            "RUC": (
                ["1790012345001", "0912345678001", "1104567890001",
                 "0102030405001", "2490000001001", "1712345678001",
                 "0601234567001", "1891234567001", "0000000000001",
                 "9999999999001"],
                ["", "179001234500", "17900123450010", "1790012345002",
                 "17900A2345001", "1790012345-001", " 1790012345001",
                 "1790012345 001", "179001234500l", "001"]),
            "Número de comprobante": (
                ["001-001-000000123", "002-001-000000001", "001-002-999999999",
                 "100-200-000000010", "001-001-000000000", "999-999-999999999",
                 "010-005-000123456", "003-010-000000999", "001-100-100000000",
                 "004-003-000045678"],
                ["", "001-001-123", "001001000000123", "01-001-000000123",
                 "001-001-0000001234", "001/001/000000123", "001-001-00000012A",
                 "001 001 000000123", "001-001-000000123-", "0001-001-000000123"]),
            "Fecha de emisión": (
                ["09/12/2026", "01/01/2025", "31/12/2026", "28/02/2024",
                 "29/02/2024", "15/06/2023", "30/11/2026", "10/10/2010",
                 "20/03/2026", "31/01/2027"],
                ["", "9/12/2026", "09-12-2026", "2026/12/09", "32/01/2026",
                 "00/05/2026", "15/13/2026", "15/00/2026", "09/12/26",
                 "09/12/20266"]),
            "Valor monetario": (
                ["0.00", "45.50", "1234.56", "295000.00", "347159.40",
                 "1.99", "10.00", "99999999999.99", "100.05", "7.10"],
                ["", "45,50", "45", "45.5", "45.500", "-45.50", ".50",
                 "45.", "999999999999.99", "$45.50"]),
            "Clave de acceso": (
                ["0912202601179001234500110010010000001231234567811",
                 "0101202501091234567800120010010000000010000000116",
                 "3112202604110456789000110020010000000458765432119",
                 "2802202407010203040500120010029999999991111111118",
                 "1506202301171234567800110030100001234562468135711",
                 "3011202605060123456700120010010000009999999999911",
                 "1010201006189123456700111002000000000101357924611",
                 "2003202603249000000100120010010000456785050505011",
                 "3101202701999999999900119999999999999990000000019",
                 "2902202401000000000000120100051000000003141592611"],
                 ["", "091220260117900123450011001001000000123123456781",
                 "31122026041104567890001100200100000004587654321190",
                 "09122026011790012345A0110010010000001231234567811",
                 "0912202602179001234500110010010000001231234567811",
                 "0912202601179001234500130010010000001231234567811",
                 "0912202601179001234500110010010000001231234567821",
                 "3212202601179001234500110010010000001231234567811",
                 "0912202601179001234520110010010000001231234567811",
                 "0913202601179001234500110010010000001231234567811"]),
        }
        self.assertEqual(sum(len(v[0]) + len(v[1]) for v in casos.values()), 100)
        for tipo, (validas, invalidas) in casos.items():
            with self.subTest(tipo=tipo, conjunto="válidas"):
                for valor in validas:
                    self.assertTrue(coincide(tipo, valor), (tipo, valor))
            with self.subTest(tipo=tipo, conjunto="inválidas"):
                for valor in invalidas:
                    self.assertFalse(coincide(tipo, valor), (tipo, valor))
        for clave in casos["Clave de acceso"][0]:
            self.assertTrue(clave_valida(clave), clave)

    def test_restricciones_adicionales(self):
        clave = "0912202601179001234500110010010000001231234567811"
        adicionales = (
            ("fecha 31/02", fecha_real("31/02/2026"), False),
            ("fecha bisiesta", fecha_real("29/02/2024"), True),
            ("fecha no bisiesta", fecha_real("29/02/2025"), False),
            ("fecha 30/04/2026", fecha_real("31/04/2026"), False),
            ("módulo 11 correcto", modulo_11_valido(clave), True),
            ("módulo 11 alterado", modulo_11_valido(clave[:-1] + "2"), False),
            ("módulo 11 longitud", modulo_11_valido(clave[:-1]), False),
            ("módulo 11 no numérico", modulo_11_valido("A" * 49), False),
        )
        for nombre, resultado, esperado in adicionales:
            with self.subTest(caso=nombre):
                self.assertEqual(resultado, esperado)
        self.assertTrue(clave_factura_valida(clave))
        # Una clave estructural válida de otro comprobante no es factura.
        otra = "3112202604110456789000110020010000000458765432119"
        self.assertTrue(clave_valida(otra))
        self.assertFalse(clave_factura_valida(otra))


if __name__ == "__main__":
    unittest.main()
