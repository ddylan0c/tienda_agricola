from . import validaciones as v
from .producto import Producto


class ProductoControl(Producto):
    def __init__(self, registro_ica: str, nombre: str, frecuencia_dias: int, precio: float):
        if type(self) is ProductoControl:
            raise TypeError("ProductoControl es una clase abstracta")
        super().__init__(nombre, precio)
        self.registro_ica = v.texto(registro_ica, "registro ICA")
        self.frecuencia_dias = v.positivo(frecuencia_dias, "frecuencia de aplicación")
