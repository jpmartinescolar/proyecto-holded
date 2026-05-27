"""
crear_factura.py
-----------------
Crea una factura en Holded para un cliente ya existente.
Para usarlo: ajusta el ID del cliente y las líneas, y ejecútalo.
"""

import time
from holded import pedir

# ID del cliente al que facturamos (es el "DNI interno" que nos dio Holded
# cuando creamos el cliente de prueba).
ID_CLIENTE = "6a16aeb66c3671ca620e293e"

factura = {
    "contactId": ID_CLIENTE,
    "date": int(time.time()),   # fecha de hoy (en formato que entiende Holded)
    "items": [                  # cada línea de la factura va aquí dentro
        {
            "name": "prueba barcelona 10:44",  # concepto
            "units": 1,                        # cantidad
            "subtotal": 100,                   # precio sin IVA (€)
            "tax": 21,                         # IVA (%)
        },
    ],
}

print("Creando la factura en Holded...")
respuesta = pedir("POST", "/documents/invoice", factura)

if respuesta.get("status") == 1:
    print("¡Factura creada con éxito! ✅")
    print("Número de factura:", respuesta.get("invoiceNum"))
    print("Identificador (ID):", respuesta.get("id"))
else:
    print("Algo no salió como esperábamos. Respuesta de Holded:")
    print(respuesta)
