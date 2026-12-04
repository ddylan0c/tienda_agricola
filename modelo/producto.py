from abc import ABC

from . import validaciones as v


class Producto(ABC):
    """Base abstracta de todo lo que se puede facturar."""

    def __init__(self, nombre: str, precio: float):
        if type(self) is Producto:
            raise TypeError("Producto es una clase abstracta")
        self.nombre = v.texto(nombre, "nombre")
        self.precio = v.positivo(precio, "precio")
