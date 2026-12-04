from . import validaciones as v
from .factura import Factura


class Cliente:
    def __init__(self, nombre: str, cedula: str):
        self.nombre = v.texto(nombre, "nombre")
        self.cedula = v.texto(cedula, "cédula")
        self._facturas = []

    @property
    def facturas(self):
        return tuple(self._facturas)

    def agregar_factura(self, factura: Factura):
        if not isinstance(factura, Factura):
            raise ValueError("factura no válida")
        self._facturas.append(factura)
