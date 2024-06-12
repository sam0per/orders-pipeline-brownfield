"""CLI entry — `python scripts/run_pipeline.py [YYYY-MM-DD]`."""
from __future__ import annotations

import sys
from datetime import date

# Allow running from project root without installing.
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

from pipelines import daily_orders  # noqa: E402


def main() -> int:
    if len(sys.argv) > 1:
        target = date.fromisoformat(sys.argv[1])
    else:
        target = date.today()
    daily_orders.run(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
