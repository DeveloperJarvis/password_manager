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
# key_store MODULE
# --------------------------------------------------
"""
Secure key storage abstraction

Backends may include:
- Encrypted file
- OS keyring
- HSM / TPM (future)
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import Optional


# --------------------------------------------------
# key store
# --------------------------------------------------
class KeyStore:
    """
    Abstract key storage interface
    """

    def __init__(self):
        self._encrypted_master_key: Optional[bytes] = None
    
    def store_encrypted_key(self,
                            encrypted_key: bytes) -> None:
        """
        Store encrypted master key
        """
        if not encrypted_key:
            raise ValueError("Encrypted key required")
        
        self._encrypted_master_key = encrypted_key
    
    def load_encrypted_key(self) -> Optional[bytes]:
        """
        Load encrypted master key
        """
        return self._encrypted_master_key
    
    def clear(self) -> None:
        """
        Remove store key material
        """
        self._encrypted_master_key = None
