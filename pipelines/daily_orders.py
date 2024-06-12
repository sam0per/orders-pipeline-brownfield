"""Daily orders pipeline: ingest → transform → load."""
from __future__ import annotations

import logging
from datetime import date, timedelta

from config import get_settings
from ingest import orders_source
from load import postgres_writer, sqlite_writer
from transform import aggregate, dedup, normalize

logger = logging.getLogger(__name__)


def run(target_date: date, window_days: int = 30) -> None:
    settings = get_settings()
    logger.info("daily_orders.run target=%s window_days=%d", target_date, window_days)

    raw = orders_source.collect()

    orders = normalize.normalize_orders(raw.orders)
    products = normalize.normalize_products(raw.products)
    orders = dedup.dedup_orders(orders)

    start_date = target_date - timedelta(days=window_days)
    end_date = target_date
    daily = aggregate.daily_revenue(orders, start_date, end_date)
    by_cat = aggregate.revenue_by_category(orders, products)

    db_url = settings.database_url
    if db_url.startswith("sqlite"):
        sqlite_writer.ensure_schema(db_url)
        sqlite_writer.write_daily_revenue(db_url, daily)
        sqlite_writer.write_category_revenue(db_url, by_cat)
    else:
        postgres_writer.ensure_schema(db_url)
        postgres_writer.write_daily_revenue(db_url, daily)
        postgres_writer.write_category_revenue(db_url, by_cat)

    logger.info("daily_orders.run: done")
