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
# validation MODULE
# --------------------------------------------------
"""
Input validation helpers.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from utils.constants import (
    MAX_LABEL_LENGTH,
    MAX_PASSWORD_LENGTH,
)


def validate_label(label: str) -> None:
    """
    Validate vault entry label / identifier.
    """
    if not label:
        raise ValueError("Label must not be empty")
    
    if len(label) > MAX_LABEL_LENGTH:
        raise ValueError("Label too long")


def validate_password(password: str) -> None:
    """
    Validate password before encryption.
    """
    if not password:
        raise ValueError("Password must not be empty")

    if len(password) > MAX_PASSWORD_LENGTH:
        raise ValueError("Password too long")
