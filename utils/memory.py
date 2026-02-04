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
# memory MODULE
# --------------------------------------------------
"""
Best-effort memory hygiene helpers.

NOTE:
Python does not guarantee secure memory wiping.
These utilities reduce exposure but are not a
replacement for OS-level secure memory.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import MutableSequence
from utils.constants import MEMORY_CLEAR_PASSES


def secure_clear(buffer: MutableSequence) -> None:
    """
    Attemp to overwrite sensitive data in memory.

    This is best-effort only and should be used for:
    - Password buffers
    - Derived keys (short-lived)
    """

    for _ in range(MEMORY_CLEAR_PASSES):
        for i in range(len(buffer)):
            buffer[i] = 0
