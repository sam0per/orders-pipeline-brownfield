"""Normalize raw ingest dataframes to the canonical column set."""
from __future__ import annotations

import logging

import pandas as pd

logger = logging.getLogger(__name__)

ORDER_COLUMNS = [
    "order_id",
    "customer_id",
    "product_id",
    "order_date",
    "quantity",
    "unit_price",
    "currency",
    "status",
]

CUSTOMER_COLUMNS = ["customer_id", "email", "country", "signup_date"]
PRODUCT_COLUMNS = ["product_id", "name", "category", "cost"]


def normalize_orders(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("normalize_orders: input rows=%d cols=%s", len(df), list(df.columns))
    # Project to canonical columns. Unknown columns are dropped silently — the
    # canonical schema is the source of truth.
    keep = [c for c in ORDER_COLUMNS if c in df.columns]
    out = df[keep].copy()
    out["order_id"] = out["order_id"].astype(str).str.strip()
    out["customer_id"] = out["customer_id"].astype(str).str.strip()
    out["product_id"] = out["product_id"].astype(str).str.strip()
    out["quantity"] = out["quantity"].astype("int64")
    out["unit_price"] = out["unit_price"].astype(float)
    out["currency"] = out["currency"].fillna("USD").astype(str).str.upper()
    logger.info("normalize_orders: kept cols=%s rows=%d", keep, len(out))
    return out


def normalize_customers(df: pd.DataFrame) -> pd.DataFrame:
    keep = [c for c in CUSTOMER_COLUMNS if c in df.columns]
    return df[keep].copy()


def normalize_products(df: pd.DataFrame) -> pd.DataFrame:
    keep = [c for c in PRODUCT_COLUMNS if c in df.columns]
    return df[keep].copy()
