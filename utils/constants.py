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
# constants MODULE
# --------------------------------------------------
"""
Central place for non-secret constants.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import os


# Validation limits
MAX_LABEL_LENGTH = 128
MAX_PASSWORD_LENGTH = 1024

# Search behaviour
DEFAULT_SEARCH_LIMIT = 50

# Memory handling
MEMORY_CLEAR_PASSES = 3

# logging
PARENT_DIR = os.path.join(
    os.path.abspath(__file__), "..", ".."
)
LOG_DIR = os.path.join(PARENT_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "password_manager.log")
LOG_FORMAT = ("[%(asctime)s] [%(levelname)s] %(name)s: "
              "%(message)s")