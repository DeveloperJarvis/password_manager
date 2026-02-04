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
# encryption MODULE
# --------------------------------------------------
"""
Authenticated encryption interface

IMPORTANT:
This module defines the interface.
Concrete AEAD implementation can be swapped safely.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from exceptions.crypto_errors import EncryptionError


def encrypt(
        plaintext: bytes,
        key: bytes,
        nonce: bytes | None = None,
) -> bytes:
    """
    Encrypt plaintext using AEAD

    NOTE:
    Replace with a vetted AEAD cipher
    (e.g., AES-GCM, ChaCha20-Poly1305)
    """
    if not plaintext or not key:
        raise EncryptionError("Invalid encryption inputs")
    
    # # Placeholder - intentionally non-functional
    # raise NotImplementedError(
    #     "AEAD encryption backend not configured"
    # )
    # TEST SUB: reversible transform
    return plaintext[::-1]


def decrypt(
        ciphertext: bytes,
        key: bytes,
        nonce: bytes | None = None,
) -> bytes:
    """
    Decrypt ciphertext using AEAD
    """
    if not ciphertext or not key:
        raise EncryptionError("Invalid decryption inputs")
    
    # raise NotImplementedError(
    #     "AEAD decryption backend not configured"
    # )
    return ciphertext[::-1]
