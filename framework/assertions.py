"""Comprobaciones reutilizables para respuestas HTTP y contratos JSON."""

from json import JSONDecodeError

from httpx import Response
from pydantic import BaseModel, ValidationError


def assert_status_code(response: Response, expected: int) -> None:
    """Comprueba el código de estado exacto."""
    actual = response.status_code
    if actual != expected:
        raise AssertionError(
            f"Estado HTTP esperado: {expected}. Recibido: {actual}."
        )


def assert_json_media_type(response: Response) -> None:
    """Comprueba el media type JSON sin exigir parámetros."""
    content_type = response.headers.get("Content-Type", "")
    media_type = content_type.partition(";")[0].strip().lower()
    if media_type != "application/json":
        raise AssertionError("Se esperaba el media type application/json.")


def _reject_json_constant(_constant: str) -> None:
    raise JSONDecodeError("Constante JSON no estándar.", "", 0)


def parse_json(response: Response) -> object:
    """Deserializa el cuerpo de la respuesta."""
    try:
        return response.json(parse_constant=_reject_json_constant)
    except (JSONDecodeError, UnicodeDecodeError):
        raise AssertionError("El cuerpo no contiene JSON válido.") from None


def assert_model[T: BaseModel](payload: object, model: type[T]) -> T:
    """Valida el contrato y devuelve la instancia del modelo."""
    try:
        return model.model_validate(payload)
    except ValidationError as error:
        count = error.error_count()
        raise AssertionError(
            f"Contrato {model.__name__} incumplido ({count} errores)."
        ) from None


def assert_json_object(payload: object) -> dict[str, object]:
    """Comprueba que la raíz JSON sea un objeto."""
    if not isinstance(payload, dict) or not all(
        isinstance(key, str) for key in payload
    ):
        raise AssertionError("Se esperaba un objeto JSON como raíz.")
    return payload
