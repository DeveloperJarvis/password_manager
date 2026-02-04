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
# vault_manager MODULE
# --------------------------------------------------
"""
Vault lifecycle and orchestration logic.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import Dict, Optional
from vault.entry import VaultEntry
from utils.validation import (
    validate_label,
    validate_password,
)
import json
import os


# --------------------------------------------------
# vault manager
# --------------------------------------------------
class VaultManager:
    """
    High-level vault interface.

    Responsibilities:
    - Coordinate storage
    - Enforce validation
    - Maintain in-memory state
    """

    def __init__(self, vault_file: str,
                 master_password: str):
        self.vault_file = vault_file
        self.master_password = master_password
        self._entries: Dict[str, VaultEntry] = {}
    
    # --- lifecycle ---

    def create_vault(self) -> None:
        """
        Initialize a new vault
        """
        self._entries = {}
        with open(self.vault_file, "w") as f:
            json.dump({}, f)
    
    def load_vault(
            self,
            master_password: Optional[str] = None
    ) -> None:
        """
        Load vault into memory
        (Stub: real implementation loads + decrypts)
        """
        if not os.path.exists(self.vault_file):
            self._entries = {}
            return
        try:
            with open(self.vault_file, "r") as f:
                raw = json.load(f)
        except json.JSONDecodeError:
            raise ValueError(
                "Vault file is corrupted or not valid "
                "JSON"
            )
        self._entries = {
            k: VaultEntry(label=k,
                      encrypted_value=v.encode())
        for k, v in raw.items()
        }

    def exists(self) -> bool:
        """
        Checks if vault exists
        """
        return True

    # --- crud operations ---
    
    def store_password(
            self,
            service: str,
            username: str,
            password: str,
    ) -> None:
        validate_label(service)
        validate_label(username)
        validate_password(password)

        key = f"{service}:{username}"
        self._entries[key] = VaultEntry(
            label=key,
            encrypted_value=password.encode(),
        )
        with open(self.vault_file, "w") as f:
            json.dump(
                {k: v.encrypted_value.decode()
                 for k, v in self._entries.items()},
                 f
            )
    
    def retrieve_password(
            self,
            service: str,
            username: str,
    ) -> Optional[str]:
        key = f"{service}:{username}"
        entry =  self._entries.get(key)
        if not entry:
            return None
        # Stub: real implementation would decrypt here
        return entry.encrypted_value.decode()
    
    def update_password(
            self,
            service: str,
            username: str,
            new_password: str,
    ) -> None:
        validate_password(new_password)
        key = f"{service}:{username}"
        if key not in self._entries:
            return
        self._entries[key] = VaultEntry(
            label=key,
            encrypted_value=new_password.encode()
        )
    
    def delete_password(
            self,
            service: str,
            username: str,
    ) -> None:
        key = f"{service}:{username}"
        self._entries.pop(key, None)

    # --- key management ---

    def rotate_master_key(
            self, new_master_password: str) -> None:
        """
        Rotate master password
        (Stub: real implementation re-encrypts vault)
        """
        self._master_password = new_master_password
    
