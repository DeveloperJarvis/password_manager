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
# config MODULE
# --------------------------------------------------
"""
Centralized configuration for the Password Manager.

This module defines security-sensitive defaults and acts
as the single source of truth for runtime behaviour.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from dataclasses import dataclass
from typing import Optional
import os


# --------------------------------------------------
# password manager config
# --------------------------------------------------
@dataclass(frozen=True)
class PasswordManagerConfig:
    """
    Immutable configuration object.

    Attributes:
        storage_backend:
            Storage implementation identifier
            (e.g. "file")
        vault_path:
            Location of encrypted vault data
        kdf_algorithm:
            Key derivation function name
            (e.g. "argon2")
        encryption_algorithm:
            Symmetric encryption algorithm
            (e.g. "AES-256-GCM")
        session_timeout_seconds:
            Auto-lock timeout for unlocked vault sessions
        max_auth_attempts:
            Brute-force protection threshold
    """

    storage_backend: str
    vault_path: str
    kdf_algorithm: str
    encryption_algorithm: str
    session_timeout_seconds: int
    max_auth_attempts: int

    @classmethod
    def load(cls) -> "PasswordManagerConfig":
        """
        Load configuration from environment variables or
        fallback to secure defaults.
        """

        return cls(
            storage_backend=os.getenv(
                "PM_STORAGE_BACKEND", "file"
            ),
            vault_path=os.getenv(
                "PM_VAULT_PATH", "./vault.enc"
            ),
            kdf_algorithm=os.getenv(
                "PM_KDF_ALGORITHM", "argon2"
            ),
            encryption_algorithm=os.getenv(
                "PM_ENCRYPTION_ALGORITHM", "AES-256-GCM"
            ),
            session_timeout_seconds=int(
                os.getenv("PM_SESSION_TIMEOUT", "300")
            ),
            max_auth_attempts=int(
                os.getenv("PM_MAX_AUTH_ATTEMPTS", "5")
            ),
        )
