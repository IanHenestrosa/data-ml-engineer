"""Contrato del cliente. Ninguna prueba usa internet ni una clave real."""

import httpx
import pytest

from client_api import APIError, ClientAPI, PermissionDeniedError, RateLimitError, Team

EAGLES = {
    "id": 18,
    "conference": "NFC",
    "division": "EAST",
    "location": "Philadelphia",
    "name": "Eagles",
    "full_name": "Philadelphia Eagles",
    "abbreviation": "PHI",
}


def make_client(handler):
    """Crea un cliente cuyas peticiones contesta `handler`, no la API real."""
    return ClientAPI(api_key="test-key", transport=httpx.MockTransport(handler))


def test_empty_api_key_raises_error():
    with pytest.raises(APIError):
        ClientAPI(api_key="")


def test_get_teams_returns_team_objects():
    client = make_client(lambda request: httpx.Response(200, json={"data": [EAGLES]}))

    assert client.get_teams() == [Team(**EAGLES)]


def test_get_teams_sends_expected_request():
    requests = []

    def handler(request):
        requests.append(request)
        return httpx.Response(200, json={"data": []})

    make_client(handler).get_teams()

    assert len(requests) == 1
    assert requests[0].method == "GET"
    assert str(requests[0].url) == "https://api.balldontlie.io/nfl/v1/teams"
    # Esta API espera la clave sola, sin el prefijo "Bearer".
    assert requests[0].headers["Authorization"] == "test-key"


@pytest.mark.parametrize(
    ("status_code", "expected_error"),
    [
        (401, PermissionDeniedError),
        (429, RateLimitError),
        (500, APIError),
        (503, APIError),
    ],
)
def test_http_errors_become_client_errors(status_code, expected_error):
    client = make_client(lambda request: httpx.Response(status_code))

    with pytest.raises(expected_error):
        client.get_teams()


def test_timeout_becomes_client_error():
    def handler(request):
        raise httpx.ReadTimeout("timeout", request=request)

    client = make_client(handler)

    with pytest.raises(APIError):
        client.get_teams()


@pytest.mark.parametrize("error", [PermissionDeniedError, RateLimitError])
def test_specific_errors_inherit_from_error_api(error):
    assert issubclass(error, APIError)
