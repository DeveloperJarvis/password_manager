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
# master_key MODULE
# --------------------------------------------------
"""
Master key abstraction

The master key is never persisted in plaintext
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from dataclasses import dataclass


# --------------------------------------------------
# master key
# --------------------------------------------------
@dataclass
class MasterKey:
    """
    Represents a decrypted master key in memory

    WARNING:
    This object must be short-lived
    """
    key_material: bytes

    def destroy(self) -> None:
        """
        Best-effort zeroization of key material
        """
        if self.key_material:
            mutable = bytearray(self.key_material)
            for i in range(len(mutable)):
                mutable[i] = 0
            self.key_material = b""
