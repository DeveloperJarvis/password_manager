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
# metrics MODULE
# --------------------------------------------------
"""
Lightweight in-memory metrics

Used for:
- Security monitoring
- Abuse detection
- Operational insight
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from collections import defaultdict


_metrics = defaultdict(int)


def record_event(event_name: str) -> None:
    """
    Increment a metric counter
    """
    _metrics[event_name] += 1


def snapshot_metrics() -> dict:
    """
    Returns a copy of current metrics
    """
    return dict(_metrics)
