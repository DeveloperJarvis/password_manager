# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Password Manager Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Password Manager - Securely store and retrieve encrypted passwords
#       Skills: cryptography, security best practices
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# rate_limiter MODULE
# --------------------------------------------------
"""
Authentication rate limiting.

Project against:
- Online brute-force attacts
- Credential stuffing
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import time
from collections import defaultdict


# --------------------------------------------------
# auth rate limiter
# --------------------------------------------------
class AuthRateLimiter:
    """
    Simple in-memory authentication rate limiter.
    """

    def __init__(
            self,
            max_attempts: int = 5,
            window_seconds: int = 60,
        ):
        self._max_attempts = max_attempts
        self._window = window_seconds
        self._attempts = defaultdict(list)
    
    def allow_attempt(self, user_id: str) -> bool:
        """
        Check whether authentication attempt is allowed.
        """
        now = time.time()
        attempts = self._attempts[user_id]

        # Drop expired attempts
        self._attempts[user_id] = [
            ts for ts in attempts
            if now - ts < self._window
        ]

        return (len(self._attempts[user_id]) 
                < self._max_attempts)
    
    def record_failure(self, user_id: str) -> None:
        """
        Record failed authentication attempt.
        """
        self._attempts[user_id].append(time.time())
    
    def reset(self, user_id: str) -> None:
        """
        Clear attempt history on successful login.
        """
        self._attempts.pop(user_id, None)
