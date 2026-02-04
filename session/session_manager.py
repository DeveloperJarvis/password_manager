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
# session_manager MODULE
# --------------------------------------------------
"""
Session lifecycle management

Sessions are:
- Short-lived
- In-memory only
- Bound to a master key
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import uuid
from typing import Dict, Optional
from time import time

from key_management.master_key import MasterKey
from session.timeout import SessionTimeoutPolicy
from observability.audit_log import audit_event


# --------------------------------------------------
# session manager
# --------------------------------------------------
class SessionManager:
    """
    Manages authenticated sessions
    """

    def __init__(
        self,
        timeout_policy: SessionTimeoutPolicy | None = None,
        timeout_seconds: int | None = None
    ):
        if timeout_policy is None:
            if timeout_seconds is None:
                raise ValueError(
                    "timeout_policy or timeout_seconds"
                    " required"
                )
            timeout_policy = SessionTimeoutPolicy(
                timeout_seconds
            )
        self._sessions: Dict[str, dict] = {}
        self._timeout_policy = timeout_policy
    
    def create_session(
            self,
            user_id: str,
            master_key: MasterKey,
    ) -> str:
        """
        Create a new authenticated session
        """
        session_id = uuid.uuid4().hex

        self._sessions[session_id] = {
            "user_id": user_id,
            "master_key": master_key,
            "created_at": time(),
            "last_access": time(),
        }

        audit_event(
            actor=user_id,
            action="SESSION_CREATED",
            resource=session_id,
            success=True,
        )

        return session_id
    
    def get_master_key(
            self,
            session_id: str,
    ) -> Optional[MasterKey]:
        """
        Retrieve master key if session is valid
        """
        session = self._sessions.get(session_id)
        if not session:
            return None

        if self._timeout_policy.is_expired(
            session["last_access"]
        ):
            self.invalidate_session(session_id)
            return None

        session["last_access"] = time()
        return session["master_key"]
    
    def invalidate_session(self, session_id: str) -> None:
        """
        Destroy a session and zeroize secrets
        """
        session = self._sessions.pop(session_id, None)
        if session:
            session["master_key"].destroy()

            audit_event(
                actor=session["user_id"],
                action="SESSION_INVALID",
                resource=session_id,
                success=True,
            )
