"""Legacy parquet export.

Some operators still need the pre-2023 parquet drop format produced by the
old pipeline. This module reproduces that exact layout. It is intentionally
NOT wired into `load/__init__.py` so it doesn't show up in the normal
`load.*` module map — opt in via the LEGACY_EXPORT_TARGET env var.
"""
from __future__ import annotations

import os
from pathlib import Path

import pandas as pd


def _target_dir() -> Path | None:
    raw = os.environ.get("LEGACY_EXPORT_TARGET")
    if not raw:
        return None
    p = Path(raw).expanduser()
    p.mkdir(parents=True, exist_ok=True)
    return p


def export_daily_revenue(df: pd.DataFrame) -> Path | None:
    target = _target_dir()
    if target is None:
        return None
    out = target / "daily_revenue.parquet"
    df.to_parquet(out, index=False)
    print(f"[legacy_export] wrote {out}")
    return out


def export_category_revenue(df: pd.DataFrame) -> Path | None:
    target = _target_dir()
    if target is None:
        return None
    out = target / "revenue_by_category.parquet"
    df.to_parquet(out, index=False)
    print(f"[legacy_export] wrote {out}")
    return out


def run(daily_df: pd.DataFrame, category_df: pd.DataFrame) -> None:
    export_daily_revenue(daily_df)
    export_category_revenue(category_df)
