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
# authenticator MODULE
# --------------------------------------------------
"""
Authentication orchestration.

Responsiblities:
- Master password verification
- Brute-force resistence hooks
- Session-safe auth flow
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from auth.rate_limiter import AuthRateLimiter
from exceptions.auth_errors import AuthenticationError


# --------------------------------------------------
# authenticator
# --------------------------------------------------
class Authenticator:
    """
    High-level authentication coordinator.
    """

    def __init__(self,
            rate_limiter: AuthRateLimiter | None = None,
            max_attempts: int = 5,
            lockout_seconds: int = 60):
        if rate_limiter:
            self._rate_limiter = rate_limiter
        else:
            self._rate_limiter = AuthRateLimiter(
                max_attempts=max_attempts,
                window_seconds=lockout_seconds,
            )
        self._users = {}
    
    def authenticate(self, user_id: str,
                     success: bool) -> None:
        """
        Register authentication attempt.

        NOTE:
        Actual password verification happens elsewhere
        (crypto + key derivation layer).
        """

        if not self._rate_limiter.allow_attempt(user_id):
            raise AuthenticationError(
                "Too many authentication attempts"
            )
        
        if not success:
            self._rate_limiter.record_failure(user_id)
            raise AuthenticationError(
                "Invalid credentials"
            )
        
        self._rate_limiter.reset(user_id)
    
    # helpers for tests
    def add_user(self, user_id: str, password: str):
        self._users[user_id] = password
    
    def verify_password(self, user_id: str,
                        password: str) -> bool:
        # if user_id not in self._users:
        #     self.authenticate(user_id, success=False)
        #     return False
            
        success = self._users.get(user_id) == password
        self.authenticate(user_id, success)
        return success
