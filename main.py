"""Menú de consola para el proceso de facturación."""
from datetime import date
from pathlib import Path

from modelo import (Antibiotico, Cliente, ControlFertilizante, ControlPlagas,
                    Factura, TipoAnimal)
from persistencia import cargar, guardar, registrar_factura

CARPETA = Path(__file__).parent
ARCHIVO_DATOS = CARPETA / "datos.json"
ARCHIVO_HISTORIAL = CARPETA / "facturas.txt"

MENU = """
===== TIENDA AGRÍCOLA =====
1. Registrar cliente
2. Registrar producto
3. Ver productos
4. Facturar
5. Consultar historial de un cliente
0. Salir"""


def pedir(mensaje, convertir=str):
    """Repite la pregunta hasta que la respuesta se pueda convertir."""
    while True:
        try:
            return convertir(input(f"{mensaje}: ").strip())
        except ValueError:
            print("Valor no válido, intente de nuevo.")


def registrar_cliente(clientes):
    nombre = pedir("Nombre")
    cedula = pedir("Cédula")
    if cedula in clientes:
        print("Ya existe un cliente con esa cédula.")
        return
    clientes[cedula] = Cliente(nombre, cedula)
    print("Cliente registrado.")


def registrar_producto(productos):
    tipo = pedir("Tipo (1. Control de plagas, 2. Fertilizante, 3. Antibiótico)")
    if tipo not in ("1", "2", "3"):
        print("Tipo no válido.")
        return
    nombre = pedir("Nombre")
    precio = pedir("Precio (sin puntos ni comas)", int)
    if tipo == "3":
        dosis = pedir("Dosis en Kg (400 a 600)", float)
        animal = pedir("Animal (Bovino, Caprino, Porcino)",
                       lambda texto: TipoAnimal(texto.capitalize()))
        producto = Antibiotico(nombre, dosis, animal, precio)
    else:
        registro = pedir("Registro ICA")
        frecuencia = pedir("Frecuencia de aplicación (días)", int)
        if tipo == "1":
            carencia = pedir("Periodo de carencia (días)", int)
            producto = ControlPlagas(registro, nombre, frecuencia, precio, carencia)
        else:
            ultima = pedir("Última aplicación (AAAA-MM-DD)", date.fromisoformat)
            producto = ControlFertilizante(registro, nombre, frecuencia, precio, ultima)
    productos.append(producto)
    print("Producto registrado.")


def ver_productos(productos):
    for numero, producto in enumerate(productos, 1):
        print(f"{numero}. {producto.nombre} ({type(producto).__name__}) "
              f"${producto.precio:,}")


def mostrar_factura(factura):
    print(f"\nFecha: {factura.fecha}")
    for producto in factura.productos:
        print(f"  - {producto.nombre}: ${producto.precio:,}")
    print(f"  TOTAL: ${factura.valor_total:,}")


def buscar_cliente(clientes):
    cliente = clientes.get(pedir("Cédula del cliente"))
    if cliente is None:
        print("Cliente no encontrado. Regístrelo con la opción 1.")
    return cliente


def facturar(clientes, productos):
    cliente = buscar_cliente(clientes)
    if cliente is None:
        return
    carrito = []
    ver_productos(productos)
    while True:
        numero = pedir("Número del producto (0 para terminar)", int)
        if numero == 0:
            break
        if 1 <= numero <= len(productos):
            carrito.append(productos[numero - 1])
            print(f"Agregado: {productos[numero - 1].nombre}")
        else:
            print("Ese producto no existe.")
    if not carrito:
        print("Factura cancelada: no se agregaron productos.")
        return
    factura = Factura(date.today(), carrito)
    cliente.agregar_factura(factura)
    print(f"\nFactura de {cliente.nombre} (C.C. {cliente.cedula})")
    mostrar_factura(factura)
    registrar_factura(ARCHIVO_HISTORIAL, cliente, factura)


def ver_historial(clientes):
    cliente = buscar_cliente(clientes)
    if cliente is None:
        return
    if not cliente.facturas:
        print("El cliente no tiene facturas.")
    for factura in cliente.facturas:
        mostrar_factura(factura)


def main():
    datos = cargar(ARCHIVO_DATOS)
    if datos:
        clientes, productos = datos
    else:
        # Primera ejecución: productos de ejemplo.
        clientes = {}
        productos = [
            ControlPlagas("ICA-001", "Insecticida", 15, 45000, 7),
            ControlFertilizante("ICA-002", "Abono NPK", 30, 80000, date(2026, 11, 1)),
            Antibiotico("Oxitetraciclina", 500, TipoAnimal.BOVINO, 35000),
        ]
    acciones = {
        "1": lambda: registrar_cliente(clientes),
        "2": lambda: registrar_producto(productos),
        "3": lambda: ver_productos(productos),
        "4": lambda: facturar(clientes, productos),
        "5": lambda: ver_historial(clientes),
    }
    try:
        while True:
            print(MENU)
            opcion = pedir("Opción")
            if opcion == "0":
                break
            if opcion not in acciones:
                print("Opción no válida.")
                continue
            try:
                acciones[opcion]()
                guardar(ARCHIVO_DATOS, clientes, productos)
            except ValueError as error:  # Reglas del modelo
                print(f"Error: {error}")
    except (KeyboardInterrupt, EOFError):
        print()
    print("Hasta luego.")


if __name__ == "__main__":
    main()
