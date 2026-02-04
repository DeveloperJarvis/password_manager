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
# backup_and_resotre MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from vault.vault_manager import VaultManager
import shutil
import os


def run():
    vault_file = "vault.enc"
    backup_file = "vault_backup.enc"

    vault = VaultManager(
        vault_file="vault.enc",
        master_password="StrongMasterPassword123!"
    )

    # Ensure vault exists
    if not os.path.exists(vault_file):
        print("🆕 Vault not found, creating new vault...")
        vault.create_vault()
        # # simulate persisted vault file
        # with open(vault_file, "wb") as f:
        #     f.write(b"stub_encrypted_vault")

    print("📦 Backing up vault...")
    shutil.copy(vault_file, backup_file)

    print("🔁 Restoring vault...")
    shutil.copy(backup_file, vault_file)

    
    vault.load_vault()
    print("✅ Vault restored successfully")


if __name__ == "__main__":
    run()

