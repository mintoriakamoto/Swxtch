"""Filesystem helpers."""

from pathlib import Path


def ensure_dir(path: Path) -> bool:
    """Create ``path`` if possible; never raise at import time.

    The log folder lives under /var/log, which only root can create. Importing
    the package as an ordinary user (``swxtch --help``, ``--list``, the tests)
    must not crash because of that. Code that later writes there still reports
    its own error.
    """
    try:
        path.mkdir(parents=True, exist_ok=True)
        return True
    except OSError:
        return False
