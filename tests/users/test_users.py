"""Escenarios funcionales del recurso de usuarios."""

from typing import cast

import pytest

from framework.api_client import ApiClient
from framework.assertions import (
    assert_json_media_type,
    assert_json_object,
    assert_model,
    assert_status_code,
    parse_json,
)
from framework.models.user import User


@pytest.mark.parametrize(
    "scenario_data",
    [pytest.param(("users", "API-USR-001"), id="API-USR-001")],
    indirect=True,
)
def test_get_existing_user(
    api_client: ApiClient, scenario_data: dict[str, str | int]
) -> None:
    # Arrange
    assert scenario_data["method"] == "GET"
    path = cast(str, scenario_data["path"])
    expected_status = cast(int, scenario_data["expected_status"])

    # Act
    response = api_client.get(path)

    # Assert
    assert_status_code(response, expected_status)
    assert_json_media_type(response)
    payload = parse_json(response)
    user = assert_model(payload, User)
    actual_id = user.id
    expected_id = cast(int, scenario_data["resource_id"])
    assert actual_id == expected_id


@pytest.mark.parametrize(
    "scenario_data",
    [pytest.param(("users", "API-USR-002"), id="API-USR-002")],
    indirect=True,
)
def test_get_nonexistent_user(
    api_client: ApiClient, scenario_data: dict[str, str | int]
) -> None:
    # Arrange
    assert scenario_data["method"] == "GET"
    path = cast(str, scenario_data["path"])
    expected_status = cast(int, scenario_data["expected_status"])

    # Act
    response = api_client.get(path)

    # Assert
    assert_status_code(response, expected_status)
    assert_json_media_type(response)
    payload = parse_json(response)
    assert_json_object(payload)
