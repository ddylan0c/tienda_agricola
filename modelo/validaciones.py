"""Validaciones compartidas: todos los atributos son obligatorios."""
from datetime import date


def texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} es obligatorio")
    return valor.strip()


def positivo(valor, campo):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not valor > 0:
        raise ValueError(f"{campo} debe ser un número mayor que cero")
    return valor


def fecha(valor, campo):
    if not isinstance(valor, date):
        raise ValueError(f"{campo} debe ser una fecha")
    return valor
