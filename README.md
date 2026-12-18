# Proyecto Urban Grocers: pruebas del campo `name` al crear un kit

Pruebas automatizadas de la API de Urban Grocers para el campo `name` en la solicitud
de creación de un kit de productos (`POST /api/v1/kits`). Cada prueba crea primero un
usuario nuevo (`POST /api/v1/users`), obtiene su `authToken` y crea un kit personal
con el encabezado `Authorization: Bearer <authToken>`.

## Estructura

| Archivo | Contenido |
|---|---|
| `configuration.py` | URL del servidor y rutas de la API |
| `data.py` | Encabezados, cuerpo del usuario, cuerpo del kit y valores de 511/512 caracteres |
| `sender_stand_request.py` | Funciones que envían las solicitudes |
| `create_kit_name_kit_test.py` | Las 9 pruebas de la lista de comprobación |

## Requisitos

- Python 3
- Paquetes `pytest` y `requests`:

```
pip install pytest requests
```

## Cómo ejecutar las pruebas

1. Inicia el servidor en TripleTen y copia su URL.
2. Pega la URL en `URL_SERVICE` dentro de `configuration.py` (sin `/` al final).
3. Desde la carpeta del proyecto ejecuta:

```
pytest create_kit_name_kit_test.py
```

## Nota

Algunas pruebas pueden terminar en FAILED: es lo esperado, ya que reflejan errores
reales de la aplicación según la lista de comprobación.
