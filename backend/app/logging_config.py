from __future__ import annotations

import logging
import sys


def configure_logging() -> None:
    """
    Configure application logging.

    Industry standard: log to stdout (works for Docker/systemd/cloud),
    avoid print(), and don't leak internal errors to API responses.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )
