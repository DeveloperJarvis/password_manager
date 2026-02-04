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
# backend MODULE
# --------------------------------------------------
"""
Storage backend abstraction

Allows swapping:
- Local encrypted file
- Database
- Cloud storage
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from abc import ABC, abstractmethod
from typing import Optional


# --------------------------------------------------
# storage backend
# --------------------------------------------------
class StorageBackend(ABC):
    """
    Abstract storage interface
    """
    @abstractmethod
    def write(self, data: bytes) -> None:
        """
        Persist encrypted data
        """
        raise NotImplementedError

    @abstractmethod
    def read(self) -> Optional[bytes]:
        """
        Load encrypted data
        """
        raise NotImplementedError
    
    @abstractmethod
    def delete(self) -> None:
        """
        Remove all persisted data
        """
        raise NotImplementedError
