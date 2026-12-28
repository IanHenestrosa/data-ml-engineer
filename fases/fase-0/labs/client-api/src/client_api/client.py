import httpx

from client_api import errors, models

BASE_URL = "https://api.balldontlie.io/nfl/v1"


class ClientAPI:
    def __init__(self, api_key: str, transport=None) -> None:

        if not api_key:
            raise errors.APIError("Missing Api Key.")

        self._http = httpx.Client(
            base_url=BASE_URL,
            headers={"Authorization": api_key},
            timeout=10,
            transport=transport,
        )

    def get_teams(self) -> list[models.Team]:
        try:
            response = self._http.get("/teams")
            response.raise_for_status()

        except httpx.HTTPStatusError as error:
            status_code = error.response.status_code
            if status_code == 401:
                raise errors.PermissionDeniedError(
                    "La clave no es válida o tu plan no incluye este recurso"
                ) from error
            if status_code == 429:
                raise errors.RateLimitError(
                    "Se han realizado demasiadas peticiones."
                ) from error

            raise errors.APIError(
                f"La API respondio el codigo {status_code}"
            ) from error

        except httpx.RequestError as error:
            raise errors.APIError(
                "No se pudo conectar con la API. Revisa tu conexion."
            ) from error

        data = response.json()
        teams = data["data"]

        return [models.Team(**team) for team in teams]
