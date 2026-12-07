"""Pruebas unitarias para el algoritmo de Euclides."""

import unittest

from euclides import mcd, mcd_con_pasos


class TestEuclides(unittest.TestCase):
    def test_casos_basicos(self) -> None:
        self.assertEqual(mcd(48, 18), 6)
        self.assertEqual(mcd(18, 48), 6)
        self.assertEqual(mcd(101, 103), 1)
        self.assertEqual(mcd(54, 24), 6)

    def test_con_cero_y_negativos(self) -> None:
        self.assertEqual(mcd(0, 15), 15)
        self.assertEqual(mcd(15, 0), 15)
        self.assertEqual(mcd(0, 0), 0)
        self.assertEqual(mcd(-48, 18), 6)
        self.assertEqual(mcd(-48, -18), 6)

    def test_pasos(self) -> None:
        resultado, pasos = mcd_con_pasos(48, 18)
        self.assertEqual(resultado, 6)
        self.assertEqual(pasos, [(48, 18, 2, 12), (18, 12, 1, 6), (12, 6, 2, 0)])


if __name__ == "__main__":
    unittest.main()
