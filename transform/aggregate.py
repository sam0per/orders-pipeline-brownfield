"""Daily revenue / order aggregates."""
from __future__ import annotations

import logging
from datetime import date

import pandas as pd

logger = logging.getLogger(__name__)


def daily_revenue(orders: pd.DataFrame, start_date: date, end_date: date) -> pd.DataFrame:
    """Compute per-day revenue between start_date (inclusive) and end_date (exclusive)."""
    logger.info(
        "daily_revenue: window start=%s end=%s rows_in=%d",
        start_date,
        end_date,
        len(orders),
    )
    dates = pd.to_datetime(orders["order_date"]).dt.date
    mask = (dates >= start_date) & (dates < end_date)
    window = orders.loc[mask].copy()
    window["revenue"] = window["quantity"] * window["unit_price"]
    agg = (
        window.groupby(dates.loc[mask].rename("order_day"))
        .agg(order_count=("order_id", "nunique"), revenue=("revenue", "sum"))
        .reset_index()
        .rename(columns={"order_day": "order_date"})
    )
    logger.info("daily_revenue: rows_out=%d", len(agg))
    return agg


def revenue_by_category(orders: pd.DataFrame, products: pd.DataFrame) -> pd.DataFrame:
    joined = orders.merge(products[["product_id", "category"]], on="product_id", how="left")
    joined["revenue"] = joined["quantity"] * joined["unit_price"]
    return (
        joined.groupby("category", dropna=False)
        .agg(order_count=("order_id", "nunique"), revenue=("revenue", "sum"))
        .reset_index()
    )
