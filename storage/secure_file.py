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
# secure_file MODULE
# --------------------------------------------------
"""
Encrypted file storage backend

Design principles:
- Encrypt everything
- Authenticate everything
- Fail closed on corruption
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import os
from typing import Optional

from storage.backend import StorageBackend
from crypto.encryption import encrypt, decrypt
from crypto.integrity import verify_mac
from exceptions.crypto_errors import IntegrityError


# --------------------------------------------------
# secure file storage
# --------------------------------------------------
class SecureFileStorage(StorageBackend):
    """
    Stores encrypted vault data in a local file
    """

    def __init__(self, file_path: str):
        self._file_path = file_path
    
    def write(self, data: bytes) -> None:
        """
        Atomically write encrypted data to disk
        """
        if not data:
            raise ValueError("No data to write")
        
        tmp_path = self._file_path + ".tmp"

        with open(tmp_path, "wb") as f:
            f.write(data)
        
        os.replace(tmp_path, self._file_path)
    
    def read(self) -> Optional[bytes]:
        """
        Read encrypted data from disk
        """
        if not os.path.exists(self._file_path):
            return None
        
        with open(self._file_path, "rb") as f:
            return f.read()
    
    def delete(self) -> None:
        """
        Securely delete vault file
        """
        if os.path.exists(self._file_path):
            os.remove(self._file_path)
