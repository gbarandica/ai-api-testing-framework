"""Cliente HTTP síncrono para el framework de pruebas API."""

import logging
import ssl
from collections.abc import Mapping, Sequence
from time import perf_counter
from types import TracebackType
from typing import Self
from urllib.parse import unquote

import httpx

from framework.config import Settings


_logger = logging.getLogger(__name__)

type _QueryValue = str | int | float | bool | None
type _QueryParams = (
    httpx.QueryParams
    | Mapping[str, _QueryValue | Sequence[_QueryValue]]
    | list[tuple[str, _QueryValue]]
    | tuple[tuple[str, _QueryValue], ...]
    | str
)


class ApiClient:
    """Reutiliza un cliente HTTPX durante su ciclo de vida."""

    def __init__(
        self,
        settings: Settings,
        *,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        verify = (
            ssl.create_default_context()
            if settings.tls_trust == "system"
            else True
        )
        self._client = httpx.Client(
            base_url=settings.base_url,
            timeout=settings.timeout,
            verify=verify,
            follow_redirects=False,
            transport=transport,
        )

    def get(
        self, path: str, *, params: _QueryParams | None = None
    ) -> httpx.Response:
        """Solicita una ruta relativa al prefijo de la URL base."""
        route_input = path.partition("?")[0].partition("#")[0]
        decoded_route = unquote(route_input)
        if (
            "%2f" in route_input.lower()
            or "\\" in decoded_route
            or ".." in decoded_route.split("/")
        ):
            raise ValueError(
                "La ruta GET contiene separadores o segmentos no permitidos."
            )

        relative_url = httpx.URL(path)
        if path.startswith("//") or relative_url.scheme or relative_url.host:
            raise ValueError("GET requiere una ruta relativa a la URL base.")

        request = self._client.build_request(
            "GET", relative_url, params=params
        )
        raw_path = request.url.raw_path.partition(b"?")[0]
        if not raw_path.startswith(self._client.base_url.raw_path):
            raise ValueError("La ruta GET debe conservar el prefijo base.")

        # La ruta codificada excluye la consulta y conserva escapes de control.
        route = raw_path.decode("ascii")
        start = perf_counter()
        try:
            response = self._client.send(request)
        except httpx.TransportError as error:
            _logger.warning(
                "method=GET route=%s duration_ms=%.3f error=%s",
                route,
                (perf_counter() - start) * 1000,
                type(error).__name__,
            )
            raise

        _logger.info(
            "method=GET route=%s status=%d duration_ms=%.3f",
            route,
            response.status_code,
            (perf_counter() - start) * 1000,
        )
        return response

    def close(self) -> None:
        """Cierra el cliente HTTPX y su transporte."""
        self._client.close()

    def __enter__(self) -> Self:
        self._client.__enter__()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self._client.__exit__(exc_type, exc_value, traceback)
