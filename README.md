# Facturación tienda agrícola

- Ejecutar: `python main.py`
- Pruebas: `python -m unittest discover -s test -t . -v`
- Diagramas: carpeta `docs/`

## Supuestos
- Antibióticos para bovinos, caprinos y porcinos.
- La dosis se valida entre 400 y 600 Kg.
- Cada elemento de la factura es una unidad.
- Se agrega la clase abstracta `Producto` para unificar los productos.

## Menú
Registrar cliente, registrar producto, facturar y consultar historial. Los datos se guardan en `datos.json` y el historial de facturas en `facturas.txt`.
