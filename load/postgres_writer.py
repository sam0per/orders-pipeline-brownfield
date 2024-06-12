"""Postgres loader via SQLAlchemy core."""
from __future__ import annotations

import logging

import pandas as pd
from sqlalchemy import (
    Column,
    Float,
    Integer,
    MetaData,
    String,
    Table,
    create_engine,
    insert,
)
from sqlalchemy.dialects.postgresql import insert as pg_insert

logger = logging.getLogger(__name__)

_metadata = MetaData()

daily_revenue_t = Table(
    "daily_revenue",
    _metadata,
    Column("order_date", String, primary_key=True),
    Column("order_count", Integer, nullable=False),
    Column("revenue", Float, nullable=False),
)

revenue_by_category_t = Table(
    "revenue_by_category",
    _metadata,
    Column("category", String, primary_key=True),
    Column("order_count", Integer, nullable=False),
    Column("revenue", Float, nullable=False),
)


def ensure_schema(db_url: str) -> None:
    engine = create_engine(db_url)
    _metadata.create_all(engine)
    logger.info("postgres.ensure_schema ok url=%s", _redact(db_url))


def write_daily_revenue(db_url: str, df: pd.DataFrame) -> None:
    engine = create_engine(db_url)
    records = df.to_dict(orient="records")
    for r in records:
        r["order_date"] = str(r["order_date"])
    with engine.begin() as conn:
        stmt = pg_insert(daily_revenue_t).values(records)
        stmt = stmt.on_conflict_do_update(
            index_elements=["order_date"],
            set_={"order_count": stmt.excluded.order_count, "revenue": stmt.excluded.revenue},
        )
        conn.execute(stmt)
    logger.info("postgres.write_daily_revenue rows=%d", len(records))


def write_category_revenue(db_url: str, df: pd.DataFrame) -> None:
    engine = create_engine(db_url)
    records = df.to_dict(orient="records")
    with engine.begin() as conn:
        conn.execute(insert(revenue_by_category_t), records)
    logger.info("postgres.write_category_revenue rows=%d", len(records))


def _redact(url: str) -> str:
    if "@" not in url:
        return url
    head, tail = url.rsplit("@", 1)
    return head.split("//", 1)[0] + "//***@" + tail
