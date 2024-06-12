"""Application settings.

A mix of env-driven values and a couple of hardcoded defaults that nobody got
around to moving into the env file yet.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB_URL = "sqlite:///./orders.db"
WEATHER_API_BASE = "https://api.openweathermap.org/data/2.5"
DEFAULT_BATCH_SIZE = 500


@dataclass(frozen=True)
class Settings:
    database_url: str
    orders_path: Path
    customers_path: Path
    products_path: Path
    weather_api_key: str | None
    weather_api_base: str
    batch_size: int


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings(
        database_url=os.environ.get("DATABASE_URL", DEFAULT_DB_URL),
        orders_path=Path(
            os.environ.get("ORDERS_FIXTURE_PATH", str(PROJECT_ROOT / "data" / "orders_sample.csv"))
        ),
        customers_path=Path(
            os.environ.get(
                "CUSTOMERS_FIXTURE_PATH", str(PROJECT_ROOT / "data" / "customers_sample.csv")
            )
        ),
        products_path=Path(
            os.environ.get(
                "PRODUCTS_FIXTURE_PATH", str(PROJECT_ROOT / "data" / "products_sample.csv")
            )
        ),
        weather_api_key=os.environ.get("WEATHER_API_KEY") or None,
        weather_api_base=WEATHER_API_BASE,
        batch_size=DEFAULT_BATCH_SIZE,
    )
