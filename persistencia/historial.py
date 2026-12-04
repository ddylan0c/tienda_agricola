"""Agrega cada factura a un archivo de texto legible."""


def registrar_factura(ruta, cliente, factura):
    with open(ruta, "a", encoding="utf-8") as archivo:
        archivo.write(f"Fecha: {factura.fecha}\n")
        archivo.write(f"Cliente: {cliente.nombre} (C.C. {cliente.cedula})\n")
        for producto in factura.productos:
            archivo.write(f"  - {producto.nombre}: ${producto.precio:,}\n")
        archivo.write(f"  TOTAL: ${factura.valor_total:,}\n")
        archivo.write("-" * 40 + "\n")
