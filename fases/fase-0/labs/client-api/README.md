# Cliente de la API de la NFL

Cliente de Python para consultar equipos de la NFL con la [API de BALLDONTLIE](https://nfl.balldontlie.io/) sin tratar directamente con HTTP ni JSON.

**Estado:** en construcción. La configuración, los modelos y los errores están listos; falta el manejo de errores HTTP en `get_teams()`.

## Uso previsto

```python
from client_api import ClientAPI
from client_api.config import Config

config = Config()
client = ClientAPI(api_key=config.nfl_api_key)

for team in client.get_teams():
    print(team.full_name)
```

## Instalación

Requiere Python 3.12 o posterior. Desde esta carpeta, en Git Bash para Windows:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -e ".[dev]"
cp .env.example .env
```

Después, pon tu clave en `.env`. Se obtiene con una cuenta gratuita en [app.balldontlie.io](https://app.balldontlie.io).

## Pruebas

```bash
python -m pytest
python -m ruff check .
```

Las pruebas simulan la API: no necesitan clave ni gastan peticiones.

## Estructura

| Módulo | Responsabilidad |
|---|---|
| `client.py` | Hace las peticiones y convierte las respuestas |
| `config.py` | Lee y valida la clave del entorno |
| `models.py` | Define los datos que devuelve el cliente |
| `errors.py` | Define los errores del cliente |

`ClientAPI` recibe la clave como parámetro y no conoce `Config`. Así se puede probar sin `.env` ni conexión a internet.

## Errores

Todos heredan de `APIError`, que permite capturar cualquier fallo del cliente.

| Error | Cuándo ocurre |
|---|---|
| `PermissionDeniedError` | 401: la clave no es válida o el plan no incluye el endpoint |
| `RateLimitError` | 429: se superó el límite de peticiones |
| `APIError` | Clave vacía, timeout o cualquier otro fallo de la API |

## Datos de la API

- **URL base:** `https://api.balldontlie.io/nfl/v1`
- **Autenticación:** encabezado `Authorization` con la clave sola, sin `Bearer`.
- **Plan gratuito:** equipos, jugadores y partidos, con 5 peticiones por minuto.
- **Equipos:** `GET /teams` devuelve la lista dentro de `data`.

## Convenciones

El código está en inglés; la documentación, los docstrings y los comentarios, en español.

## Pendiente

- [x] `errors.py`: errores propios
- [x] `models.py`: dataclass `Team`
- [x] `config.py`: leer y validar `NFL_API_KEY`
- [x] `client.py`: `get_teams()` con respuesta correcta
- [ ] `client.py`: convertir errores HTTP y timeouts en errores propios
- [ ] `main.py`: ejemplo que une las piezas
