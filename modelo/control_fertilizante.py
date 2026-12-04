from datetime import date

from . import validaciones as v
from .producto_control import ProductoControl


class ControlFertilizante(ProductoControl):
    def __init__(self, registro_ica, nombre, frecuencia_dias, precio, fecha_ultima_aplicacion: date):
        super().__init__(registro_ica, nombre, frecuencia_dias, precio)
        self.fecha_ultima_aplicacion = v.fecha(fecha_ultima_aplicacion, "fecha de última aplicación")
