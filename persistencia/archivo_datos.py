"""Guarda clientes, productos y facturas en un archivo JSON."""
import json
import os
from datetime import date

from modelo import (Antibiotico, Cliente, ControlFertilizante, ControlPlagas,
                    Factura, TipoAnimal)

CLASES = {c.__name__: c for c in (ControlPlagas, ControlFertilizante, Antibiotico)}


def _producto_a_dict(producto):
    datos = {"clase": type(producto).__name__, **vars(producto)}
    if "tipo_animal" in datos:
        datos["tipo_animal"] = producto.tipo_animal.value
    if "fecha_ultima_aplicacion" in datos:
        datos["fecha_ultima_aplicacion"] = producto.fecha_ultima_aplicacion.isoformat()
    return datos


def _dict_a_producto(datos):
    datos = dict(datos)
    clase = CLASES[datos.pop("clase")]
    if "tipo_animal" in datos:
        datos["tipo_animal"] = TipoAnimal(datos["tipo_animal"])
    if "fecha_ultima_aplicacion" in datos:
        datos["fecha_ultima_aplicacion"] = date.fromisoformat(datos["fecha_ultima_aplicacion"])
    return clase(**datos)


def guardar(ruta, clientes, productos):
    datos = {
        "productos": [_producto_a_dict(p) for p in productos],
        "clientes": [
            {
                "nombre": c.nombre,
                "cedula": c.cedula,
                "facturas": [
                    {"fecha": f.fecha.isoformat(),
                     "productos": [_producto_a_dict(p) for p in f.productos]}
                    for f in c.facturas
                ],
            }
            for c in clientes.values()
        ],
    }
    # Se escribe en un temporal para no dañar el archivo si algo falla.
    temporal = f"{ruta}.tmp"
    with open(temporal, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=2)
    os.replace(temporal, ruta)


def cargar(ruta):
    """Devuelve (clientes, productos), o None si el archivo aún no existe."""
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding="utf-8") as archivo:
        datos = json.load(archivo)
    productos = [_dict_a_producto(p) for p in datos["productos"]]
    clientes = {}
    for c in datos["clientes"]:
        cliente = Cliente(c["nombre"], c["cedula"])
        for f in c["facturas"]:
            cliente.agregar_factura(Factura(
                date.fromisoformat(f["fecha"]),
                [_dict_a_producto(p) for p in f["productos"]]))
        clientes[cliente.cedula] = cliente
    return clientes, productos
