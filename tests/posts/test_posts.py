"""Escenarios funcionales del recurso de publicaciones."""

from typing import cast

import pytest

from framework.api_client import ApiClient
from framework.assertions import (
    assert_json_media_type,
    assert_model,
    assert_status_code,
    parse_json,
)
from framework.models.post import Post


@pytest.mark.parametrize(
    "scenario_data",
    [
        pytest.param(("posts", "API-PST-001"), id="API-PST-001"),
        pytest.param(("posts", "API-PST-002"), id="API-PST-002"),
    ],
    indirect=True,
)
def test_get_existing_post(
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
    post = assert_model(payload, Post)
    actual_id = post.id
    expected_id = cast(int, scenario_data["resource_id"])
    assert actual_id == expected_id
