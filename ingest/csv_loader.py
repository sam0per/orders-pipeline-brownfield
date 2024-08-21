"""CSV ingestion for orders / customers / products."""
from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

from config import get_settings

logger = logging.getLogger(__name__)


def _read_csv(path: Path, *, parse_dates: list[str] | None = None) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"fixture missing: {path}")
    logger.info("reading csv path=%s", path)
    df = pd.read_csv(path, parse_dates=parse_dates)
    logger.info("read csv path=%s rows=%d", path, len(df))
    return df


def load_orders() -> pd.DataFrame:
    settings = get_settings()
    df = _read_csv(settings.orders_path, parse_dates=["order_date"])
    # Normalize status casing early so downstream code can rely on it.
    df["status"] = df["status"].str.lower()
    # Ensure price_cents is integer (CSV writers sometimes emit it as float).
    if "price_cents" in df.columns:
        df["price_cents"] = df["price_cents"].astype("int64")
    return df


def load_customers() -> pd.DataFrame:
    settings = get_settings()
    return _read_csv(settings.customers_path, parse_dates=["signup_date"])


def load_products() -> pd.DataFrame:
    settings = get_settings()
    df = _read_csv(settings.products_path)
    if "cost_cents" in df.columns:
        df["cost_cents"] = df["cost_cents"].astype("int64")
    return df
