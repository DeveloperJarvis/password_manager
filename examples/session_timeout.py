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
# session_timeout MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import time
from session.session_manager import SessionManager
from session.timeout import SessionTimeoutPolicy


def run():
    timeout_policy = SessionTimeoutPolicy(
        timeout_seconds=2
    )
    session = SessionManager(timeout_policy)
    
    # create a fake session to text timeout
    from key_management.master_key import MasterKey
    session_id = session.create_session(
        user_id="alice",
        master_key=MasterKey(b"dummy_key")
    )

    print("Session active:",
          session.get_master_key(session_id) is not None)
    
    time.sleep(3)

    print("Session active after timeout:",
          session.get_master_key(session_id) is not None)


if __name__ == "__main__":
    run()

