from . import validaciones as v
from .producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    def __init__(self, registro_ica, nombre, frecuencia_dias, precio, periodo_carencia_dias: int):
        super().__init__(registro_ica, nombre, frecuencia_dias, precio)
        self.periodo_carencia_dias = v.positivo(periodo_carencia_dias, "periodo de carencia")
