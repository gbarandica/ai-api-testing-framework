"""Carga explícita de la configuración del framework de pruebas API."""

from dataclasses import dataclass
from math import isfinite
from os import environ
from pathlib import Path
from typing import Literal
from unicodedata import category
from urllib.parse import urlsplit

from dotenv import dotenv_values


_DEFAULT_BASE_URL = "https://jsonplaceholder.typicode.com"
_DEFAULT_TIMEOUT = "10"
_DEFAULT_TLS_TRUST = "certifi"


@dataclass(frozen=True, init=False)
class Settings:
    """Configuración validada para el cliente de la API."""

    base_url: str
    timeout: float
    tls_trust: Literal["certifi", "system"] = _DEFAULT_TLS_TRUST

    def __init__(
        self,
        base_url: str | None,
        timeout: str | int | float | None,
        tls_trust: str | None = _DEFAULT_TLS_TRUST,
    ) -> None:
        object.__setattr__(self, "base_url", _validate_base_url(base_url))
        object.__setattr__(self, "timeout", _validate_timeout(timeout))
        object.__setattr__(self, "tls_trust", _validate_tls_trust(tls_trust))


def load_settings(*, env_path: str | Path | None = None) -> Settings:
    """Resuelve la configuración por orden de precedencia."""
    file_values = {}
    if any(
        name not in environ
        for name in ("API_BASE_URL", "API_TIMEOUT", "API_TLS_TRUST")
    ):
        file_values = _read_env_file(env_path)

    base_url = environ.get(
        "API_BASE_URL", file_values.get("API_BASE_URL", _DEFAULT_BASE_URL)
    )
    timeout = environ.get(
        "API_TIMEOUT", file_values.get("API_TIMEOUT", _DEFAULT_TIMEOUT)
    )
    tls_trust = environ.get(
        "API_TLS_TRUST", file_values.get("API_TLS_TRUST", _DEFAULT_TLS_TRUST)
    )
    return Settings(base_url=base_url, timeout=timeout, tls_trust=tls_trust)


def _read_env_file(env_path: str | Path | None) -> dict[str, str | None]:
    path = (
        Path(__file__).resolve().parents[1] / ".env"
        if env_path is None
        else Path(env_path)
    )
    try:
        with path.open(encoding="utf-8") as stream:
            return dotenv_values(stream=stream, interpolate=False)
    except FileNotFoundError:
        return {}
    except (OSError, UnicodeError):
        raise ValueError(
            "No se pudo leer el archivo .env como UTF-8."
        ) from None


def _validate_base_url(value: str | None) -> str:
    if value is not None and not isinstance(value, str):
        raise ValueError("API_BASE_URL debe ser una URL válida.")
    if value is None or not value.strip():
        raise ValueError("API_BASE_URL requiere un valor no vacío.")
    if any(
        character.isspace() or category(character) == "Cc"
        for character in value
    ):
        raise ValueError(
            "API_BASE_URL contiene espacios o caracteres de control."
        )
    if "?" in value or "#" in value:
        raise ValueError("API_BASE_URL no admite query string ni fragmento.")
    if "${" in value:
        raise ValueError("API_BASE_URL contiene una referencia sin resolver.")
    if "\\" in value:
        raise ValueError("API_BASE_URL no admite barras invertidas.")

    try:
        url = urlsplit(value)
    except ValueError:
        raise ValueError("API_BASE_URL debe ser una URL válida.") from None

    if url.scheme not in {"http", "https"}:
        raise ValueError("API_BASE_URL debe usar el esquema HTTP o HTTPS.")
    if not url.hostname:
        raise ValueError("API_BASE_URL debe incluir un host.")
    if url.username is not None or url.password is not None:
        raise ValueError("API_BASE_URL no admite credenciales incrustadas.")

    try:
        port = url.port
    except ValueError:
        raise ValueError(
            "API_BASE_URL debe incluir un puerto válido."
        ) from None
    if url.netloc.endswith(":") or port == 0:
        raise ValueError(
            "API_BASE_URL debe incluir un puerto válido si se especifica."
        )
    return value


def _validate_timeout(value: str | int | float | None) -> float:
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValueError("API_TIMEOUT requiere un valor no vacío.")
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        raise ValueError("API_TIMEOUT debe ser numérico (en segundos).")
    try:
        timeout = float(value)
    except ValueError:
        raise ValueError(
            "API_TIMEOUT debe ser numérico (en segundos)."
        ) from None
    except OverflowError:
        raise ValueError("API_TIMEOUT debe ser finito y mayor que cero.") from None
    if not isfinite(timeout) or timeout <= 0:
        raise ValueError("API_TIMEOUT debe ser finito y mayor que cero.")
    return timeout


def _validate_tls_trust(value: str | None) -> Literal["certifi", "system"]:
    if isinstance(value, str) and (value == "certifi" or value == "system"):
        return value
    raise ValueError("API_TLS_TRUST debe ser certifi o system.")
