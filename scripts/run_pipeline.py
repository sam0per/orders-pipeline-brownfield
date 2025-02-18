"""CLI entry — `python scripts/run_pipeline.py [YYYY-MM-DD]`."""
from __future__ import annotations

import os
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

    if os.environ.get("LEGACY_EXPORT_TARGET"):
        # Opt-in legacy parquet drop for downstream consumers still on the
        # pre-2023 format. Skipped silently if the env var is unset.
        from load import legacy_export  # noqa: WPS433

        # legacy_export pulls fresh aggregates from the same source rather than
        # the freshly-written DB rows; keeps the legacy path independent.
        from ingest import orders_source
        from transform import aggregate, dedup, normalize

        raw = orders_source.collect()
        orders = normalize.normalize_orders(raw.orders)
        products = normalize.normalize_products(raw.products)
        orders = dedup.dedup_orders(orders)
        daily = aggregate.daily_revenue(
            orders, target.replace(day=1), target
        )
        by_cat = aggregate.revenue_by_category(orders, products)
        legacy_export.run(daily, by_cat)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
