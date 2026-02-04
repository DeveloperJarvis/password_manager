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
# test_full_flow MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import pytest
from vault.vault_manager import VaultManager
from crypto.key_derivation import derive_key


def test_full_vault_flow(tmp_path):
    """
    Simulate:
    - Vault creation
    - Store, retrieve, update, delete passwords
    - Master password rotation
    """
    vault_file = tmp_path / "vault.enc"
    master_password = "StrongPassword123!"
    vault = VaultManager(
        vault_file=str(vault_file),
        master_password=master_password,
    )

    # Create vault
    vault.create_vault()
    assert vault.exists()

    # Store password
    vault.store_password("github", "user1", "p@ssword1")
    password = vault.retrieve_password("github", "user1")
    assert password == "p@ssword1"

    # Update password
    vault.update_password("github", "user1", "newP@ss")
    updated = vault.retrieve_password("github", "user1")
    assert updated == "newP@ss"

    # Delete password
    vault.delete_password("github", "user1")
    deleted = vault.retrieve_password("github", "user1")
    assert deleted is None
    
    # Rotate master password
    new_master = "EvenStronger456!"
    vault.rotate_master_key(new_master)
    vault.load_vault(new_master)
