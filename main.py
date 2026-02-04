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
# main MODULE
# --------------------------------------------------
"""
Main entry point for the Password Manager library

This file demostrates how the core components would be
wired together in a real application.
Actual usage is shown in exmaples/ directory
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from config.config import PasswordManagerConfig


def main():
    config = PasswordManagerConfig.load()
    print("🔒 Password Manager Initailized")
    print(f"Storage backend: {config.storage_backend}")
    print(f"KDF algorithm: {config.kdf_algorithm}")
    print("Ready to accept commands.")


if __name__ == "__main__":
    main()
