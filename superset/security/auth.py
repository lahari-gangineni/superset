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
"""Authentication utility helpers for Superset.

This module provides security-sensitive token generation using
cryptographically secure random sources.
"""

from __future__ import annotations

import secrets
import string


def generate_session_token(length: int = 32) -> str:
    """Generate a cryptographically secure session token.

    Uses :func:`secrets.choice` backed by the OS CSPRNG to produce
    an alphanumeric token suitable for session identifiers.

    Args:
        length: Number of characters in the returned token.

    Returns:
        A random alphanumeric string of the requested length.
    """
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))
