import unittest
from datetime import date

from modelo import (Antibiotico, Cliente, ControlFertilizante, ControlPlagas,
                    Factura, Producto, ProductoControl, TipoAnimal)


class TestFacturacion(unittest.TestCase):
    def setUp(self):
        self.plagas = ControlPlagas("ICA-001", "Insecticida", 15, 45000, 7)
        self.abono = ControlFertilizante("ICA-002", "Abono NPK", 30, 80000, date(2026, 11, 1))
        self.antibiotico = Antibiotico("Oxitetraciclina", 500, TipoAnimal.BOVINO, 35000)

    def test_herencia(self):
        for producto in (self.plagas, self.abono):
            self.assertIsInstance(producto, ProductoControl)
            self.assertIsInstance(producto, Producto)
        self.assertIsInstance(self.antibiotico, Producto)

    def test_atributos(self):
        self.assertEqual(self.plagas.periodo_carencia_dias, 7)
        self.assertEqual(self.abono.fecha_ultima_aplicacion, date(2026, 11, 1))
        self.assertEqual(self.antibiotico.tipo_animal, TipoAnimal.BOVINO)

    def test_atributos_obligatorios(self):
        with self.assertRaises(ValueError):
            ControlPlagas("", "Insecticida", 15, 45000, 7)
        with self.assertRaises(ValueError):
            ControlFertilizante("ICA-002", "Abono", 30, 80000, None)
        with self.assertRaises(ValueError):
            Cliente("Ana", " ")

    def test_limites_de_dosis(self):
        for dosis in (400, 600):
            Antibiotico("A", dosis, TipoAnimal.CAPRINO, 1000)
        for dosis in (399, 601):
            with self.assertRaises(ValueError):
                Antibiotico("A", dosis, TipoAnimal.PORCINO, 1000)

    def test_tipo_animal_invalido(self):
        with self.assertRaises(ValueError):
            Antibiotico("A", 500, "Equino", 1000)

    def test_total_factura(self):
        factura = Factura(date(2026, 12, 3), [self.plagas, self.abono, self.antibiotico])
        self.assertEqual(factura.valor_total, 160000)

    def test_factura_sin_productos(self):
        with self.assertRaises(ValueError):
            Factura(date(2026, 12, 3), [])

    def test_historial_del_cliente(self):
        cliente = Cliente("Ana Pérez", "123")
        cliente.agregar_factura(Factura(date(2026, 12, 1), [self.plagas]))
        cliente.agregar_factura(Factura(date(2026, 12, 3), [self.abono]))
        self.assertEqual(len(cliente.facturas), 2)

    def test_clases_abstractas(self):
        with self.assertRaises(TypeError):
            Producto("X", 1)
        with self.assertRaises(TypeError):
            ProductoControl("ICA", "X", 15, 1)


if __name__ == "__main__":
    unittest.main()
