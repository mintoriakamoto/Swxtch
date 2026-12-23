"""Clock helpers.

``datetime.utcnow()`` is deprecated and will be removed from Python, and
``datetime.utcnow().timestamp()`` is wrong on any machine whose clock is not
set to UTC: the naive value is read back as local time, so the result is off
by the UTC offset. Two paired devices in different time zones then disagree
about how old a message is.
"""

import time
from datetime import datetime, timezone


def utcnow() -> datetime:
    """Current UTC time as a naive datetime (same shape ``utcnow()`` gave)."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def utc_timestamp() -> float:
    """Seconds since the Unix epoch, the same on every machine."""
    return time.time()
