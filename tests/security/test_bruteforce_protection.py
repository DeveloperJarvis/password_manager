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
# test_bruteforce_protection MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import pytest
from auth.authenticator import Authenticator
from exceptions.auth_errors import AuthenticationError


def test_bruteforce_protection():
    auth = Authenticator(max_attempts=3, lockout_seconds=2)
    username = "user1"
    password = "correct"

    # 3 failed attempts
    for _ in range(3):
        with pytest.raises(AuthenticationError):
            print("#")
            auth.verify_password(username, "wrong")
        
    # Locked out on 4th attempt
    with pytest.raises(AuthenticationError):
        print("#")
        auth.verify_password(username, "wrong")
    
    # Wait and retry with correct password
    # Add user first
    auth.add_user(username, password)
    import time
    time.sleep(2.1)
    print("##")
    assert auth.verify_password(username, password) is True
