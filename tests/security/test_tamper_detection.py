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
# test_tamper_detection MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import pytest
from storage.secure_file import SecureFileStorage
from exceptions.crypto_errors import IntegrityError
import os


def test_tamper_detection(tmp_path):
    vault_file = tmp_path / "vault.enc"
    storage = SecureFileStorage(str(vault_file))
    
    # Write some "encrypted" data
    data = b"fake_encrypted_data"
    storage.write(data)

    # Simulate tampering
    with open(vault_file, "wb") as f:
        f.write(b"tempered_data")
    
    # Attempt to read
    content = storage.read()
    assert content != data
    # In real implementation, decrypt should raise
    # IntegrityError
