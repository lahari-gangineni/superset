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
"""HTTP client utilities for fetching remote resources."""

from __future__ import annotations

import logging
from typing import Any

import requests
from requests.exceptions import RequestException

logger = logging.getLogger(__name__)

# Default timeout in seconds for outbound HTTP requests (connect, read).
REQUEST_TIMEOUT: int = 30


def fetch_remote_config(url: str) -> dict[str, Any]:
    """Fetch a remote JSON configuration.

    Parameters
    ----------
    url:
        The URL to fetch configuration from.

    Returns
    -------
    dict[str, Any]
        Parsed JSON response.

    Raises
    ------
    RequestException
        When the HTTP request fails or times out.
    ValueError
        When the response body is not valid JSON.
    """
    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()
