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
# master_password_flow MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from vault.vault_manager import VaultManager


def run():
    vault = VaultManager("vault.enc",
                         "OldMasterPassword!")
    vault.load_vault()

    print("🔑 Rotating master password...")
    vault.rotate_master_key("NewStrongMasterPassword!")

    # Reload with new password
    vault.load_vault("NewStrongMasterPassword!")
    print("✅ Master password rotated successfully")


if __name__ == "__main__":
    run()
