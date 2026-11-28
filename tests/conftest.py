"""Fixtures de configuración, cliente y datos para las pruebas API."""

import json
from collections.abc import Iterator
from pathlib import Path

import pytest

from framework.api_client import ApiClient
from framework.config import Settings, load_settings


_DATA_DIR = Path(__file__).resolve().parent / "data"


@pytest.fixture(scope="session")
def settings() -> Settings:
    """Carga la configuración inmutable al solicitarla por primera vez."""
    return load_settings()


@pytest.fixture(scope="function")
def api_client(settings: Settings) -> Iterator[ApiClient]:
    """Entrega un cliente nuevo y lo cierra al terminar cada prueba."""
    with ApiClient(settings) as client:
        yield client


@pytest.fixture(scope="function")
def scenario_data(request: pytest.FixtureRequest) -> dict[str, str | int]:
    """Lee datos frescos para el par indirecto (recurso, ID de escenario)."""
    resource, scenario_id = request.param
    if resource not in {"users", "posts"}:
        raise ValueError("Recurso de datos de prueba desconocido.")

    path = _DATA_DIR / f"{resource}.json"
    try:
        scenarios = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Archivo de datos ausente: {path.name}."
        ) from None
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise ValueError(f"JSON inválido o no UTF-8: {path.name}.") from None
    except OSError:
        raise OSError(f"No se pudo leer el archivo: {path.name}.") from None

    if not isinstance(scenarios, dict):
        raise ValueError(f"Se esperaba un objeto JSON en {path.name}.")
    if scenario_id not in scenarios:
        raise ValueError(f"Escenario ausente en el archivo {path.name}.")
    scenario = scenarios[scenario_id]
    if (
        not isinstance(scenario, dict)
        or not isinstance(scenario.get("method"), str)
        or not isinstance(scenario.get("path"), str)
        or type(scenario.get("resource_id")) is not int
        or type(scenario.get("expected_status")) is not int
    ):
        raise ValueError(f"Estructura de escenario inválida en {path.name}.")
    return scenario
