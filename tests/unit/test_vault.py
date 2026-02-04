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
# test_vault MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import pytest
from vault.vault_manager import VaultManager


def test_vault_entry_crud(tmp_path):
    vault_file = tmp_path / "vault.enc"
    vault = VaultManager(vault_file=vault_file,
                         master_password="master123")
    vault.create_vault()

    vault.store_password("service1", "user1", "pass1")
    password = vault.retrieve_password("service1", "user1")
    assert password == "pass1"

    vault.update_password("service1", "user1", "newpass")
    password = vault.retrieve_password("service1", "user1")
    assert password == "newpass"

    vault.delete_password("service1", "user1")
    deleted = vault.retrieve_password("service1", "user1")
    assert deleted is None
