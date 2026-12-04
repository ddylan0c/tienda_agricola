import os
import tempfile
import unittest
from datetime import date

from modelo import (Antibiotico, Cliente, ControlFertilizante, ControlPlagas,
                    Factura, TipoAnimal)
from persistencia import cargar, guardar, registrar_factura


class TestPersistencia(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.json = os.path.join(carpeta.name, "datos.json")
        self.txt = os.path.join(carpeta.name, "facturas.txt")
        self.productos = [
            ControlPlagas("ICA-001", "Insecticida", 15, 45000, 7),
            ControlFertilizante("ICA-002", "Abono", 30, 80000, date(2026, 11, 1)),
            Antibiotico("Oxitetraciclina", 500, TipoAnimal.BOVINO, 35000),
        ]
        self.cliente = Cliente("Ana Pérez", "123")
        self.factura = Factura(date(2026, 12, 3), self.productos)
        self.cliente.agregar_factura(self.factura)

    def test_guardar_y_cargar(self):
        guardar(self.json, {"123": self.cliente}, self.productos)
        clientes, productos = cargar(self.json)
        self.assertEqual([vars(p) for p in productos], [vars(p) for p in self.productos])
        self.assertEqual(clientes["123"].nombre, "Ana Pérez")
        self.assertEqual(clientes["123"].facturas[0].valor_total, 160000)

    def test_sin_archivo(self):
        self.assertIsNone(cargar(self.json))

    def test_historial_acumula(self):
        registrar_factura(self.txt, self.cliente, self.factura)
        registrar_factura(self.txt, self.cliente, self.factura)
        with open(self.txt, encoding="utf-8") as archivo:
            self.assertEqual(archivo.read().count("TOTAL: $160,000"), 2)
