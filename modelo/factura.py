from datetime import date

from . import validaciones as v
from .producto import Producto


class Factura:
    """Pedido: agrupa los productos comprados en una fecha."""

    def __init__(self, fecha: date, productos: list):
        self.fecha = v.fecha(fecha, "fecha")
        productos = tuple(productos or ())
        if not productos or not all(isinstance(p, Producto) for p in productos):
            raise ValueError("la factura requiere al menos un producto válido")
        self.productos = productos
        # Se calcula al facturar: un cambio de precio posterior no la altera.
        self.valor_total = sum(p.precio for p in productos)
