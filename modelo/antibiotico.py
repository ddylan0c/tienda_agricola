from . import validaciones as v
from .producto import Producto
from .tipo_animal import TipoAnimal


class Antibiotico(Producto):
    DOSIS_MINIMA_KG = 400
    DOSIS_MAXIMA_KG = 600

    def __init__(self, nombre: str, dosis_kg: float, tipo_animal: TipoAnimal, precio: float):
        super().__init__(nombre, precio)
        v.positivo(dosis_kg, "dosis")
        if not self.DOSIS_MINIMA_KG <= dosis_kg <= self.DOSIS_MAXIMA_KG:
            raise ValueError("la dosis debe estar entre 400 y 600 Kg")
        if not isinstance(tipo_animal, TipoAnimal):
            raise ValueError("tipo de animal no válido")
        self.dosis_kg = dosis_kg
        self.tipo_animal = tipo_animal
