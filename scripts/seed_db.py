"""Idempotently create the target tables (sqlite or postgres)."""
from __future__ import annotations

import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

from config import get_settings  # noqa: E402
from load import postgres_writer, sqlite_writer  # noqa: E402


def main() -> int:
    settings = get_settings()
    if settings.database_url.startswith("sqlite"):
        sqlite_writer.ensure_schema(settings.database_url)
    else:
        postgres_writer.ensure_schema(settings.database_url)
    print("ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
