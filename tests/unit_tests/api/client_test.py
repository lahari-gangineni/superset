# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
"""Tests for superset.api.client."""

from unittest.mock import MagicMock, patch

import pytest
from requests.exceptions import ConnectionError as RequestsConnectionError
from requests.exceptions import HTTPError, Timeout

from superset.api.client import REQUEST_TIMEOUT, fetch_remote_config


@patch("superset.api.client.requests.get")
def test_fetch_remote_config_passes_timeout(mock_get: MagicMock) -> None:
    mock_response = MagicMock()
    mock_response.json.return_value = {"key": "value"}
    mock_get.return_value = mock_response

    result = fetch_remote_config("https://example.com/config.json")

    mock_get.assert_called_once_with(
        "https://example.com/config.json", timeout=REQUEST_TIMEOUT
    )
    mock_response.raise_for_status.assert_called_once()
    assert result == {"key": "value"}


@patch("superset.api.client.requests.get")
def test_fetch_remote_config_raises_on_timeout(mock_get: MagicMock) -> None:
    mock_get.side_effect = Timeout("Connection timed out")

    with pytest.raises(Timeout):
        fetch_remote_config("https://example.com/config.json")


@patch("superset.api.client.requests.get")
def test_fetch_remote_config_raises_on_http_error(mock_get: MagicMock) -> None:
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = HTTPError("500 Server Error")
    mock_get.return_value = mock_response

    with pytest.raises(HTTPError):
        fetch_remote_config("https://example.com/config.json")


@patch("superset.api.client.requests.get")
def test_fetch_remote_config_raises_on_connection_error(
    mock_get: MagicMock,
) -> None:
    mock_get.side_effect = RequestsConnectionError("DNS resolution failed")

    with pytest.raises(RequestsConnectionError):
        fetch_remote_config("https://example.com/config.json")
