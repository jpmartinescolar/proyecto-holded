"""
crear_cliente.py
-----------------
Crea un cliente nuevo en Holded.
Para usarlo: cambia los datos de abajo y ejecútalo.
"""

from holded import pedir

# --- DATOS DEL CLIENTE (cambia estos valores para crear otros) ---
cliente = {
    "name": "Cliente de Prueba SL",   # Nombre o razón social
    "code": "B12345678",              # NIF / CIF
    "email": "prueba@ejemplo.com",    # Correo
    "phone": "600123456",             # Teléfono
    "type": "client",                 # "client" = cliente (vs "supplier" = proveedor)
    "isperson": 0,                    # 0 = empresa, 1 = persona física
}

print("Creando el cliente en Holded...")
respuesta = pedir("POST", "/contacts", cliente)

# Holded nos devuelve el resultado; lo mostramos de forma clara.
if respuesta.get("status") == 1:
    print("¡Cliente creado con éxito! ✅")
    print("Su identificador en Holded (ID) es:", respuesta.get("id"))
else:
    print("Algo no salió como esperábamos. Respuesta de Holded:")
    print(respuesta)
