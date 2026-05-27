# Proyecto Holded

Pequeña integración con la [API de Holded](https://developers.holded.com/) (facturación) escrita en Python. Permite conectarse a Holded, crear contactos (clientes) y crear facturas desde un programa.

## Qué hay aquí

- `holded.py` — utilidades base: leer la clave y enviar peticiones a la API.
- `crear_cliente.py` — crea un contacto (cliente) en Holded.
- `crear_factura.py` — crea una factura para un cliente existente.

## Cómo usarlo

1. Consigue tu **API key** en Holded: *Ajustes → Desarrolladores → API Key*.
2. Copia el archivo de ejemplo y pon tu clave dentro:
   ```bash
   cp .env.example .env
   # edita .env y pega tu clave en HOLDED_API_KEY
   ```
3. Ejecuta lo que necesites:
   ```bash
   python3 crear_cliente.py
   python3 crear_factura.py
   ```

## Seguridad

El archivo `.env` contiene tu clave secreta y **NUNCA se sube** al repositorio (está excluido en `.gitignore`). No compartas tu clave en sitios públicos.

## Requisitos

- Python 3 (sin librerías externas; usa solo la biblioteca estándar).
