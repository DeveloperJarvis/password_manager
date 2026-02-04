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
# search MODULE
# --------------------------------------------------
"""
Vault search functionality
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import Iterable, List
from vault.entry import VaultEntry
from utils.constants import DEFAULT_SEARCH_LIMIT


def search_entries(
        entries: Iterable[VaultEntry],
        query: str,
        limit: int = DEFAULT_SEARCH_LIMIT,
) -> List[VaultEntry]:
    """
    Perform a single label-based search.

    NOTE:
    - Search operates on metadata / labels only
    - Encrypted values are never inspected
    """

    results = []
    query_lower = query.lower()

    for entry in entries:
        if query_lower in entry.label.lower():
            results.append(entry)
        if len(results) >= limit:
            break
    
    return results
