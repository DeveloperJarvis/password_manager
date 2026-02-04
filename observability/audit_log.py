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
# audit_log MODULE
# --------------------------------------------------
"""
Security audit logging

Audit logs are append-only and should be:
- Tamper-evident
- Non-sensitive (no secrets)
- Useful for forensics
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import logging
from datetime import datetime, UTC
from utils.constants import LOG_FILE, LOG_FORMAT

logger = logging.getLogger("password_manager_audit")
logger.setLevel(logging.INFO)

handler = logging.FileHandler(LOG_FILE)
formatter = logging.Formatter(LOG_FORMAT)
handler.setFormatter(formatter)
logger.addHandler(handler)


def audit_event(
        actor: str,
        action: str,
        resource: str,
        success: bool,
) -> None:
    """
    Record a security-relevant event

    Examples:
    - LOGIN_SUCCESS
    - PASSWORD_RETRIEVED
    - VAULT_UNLOCK_FAILED
    """
    timestamp = datetime.now(UTC).isoformat()

    logger.info(
        f"{timestamp} | actor={actor} | "
        f"action={action} | resource={resource} | "
        f"success={success}"
    )
