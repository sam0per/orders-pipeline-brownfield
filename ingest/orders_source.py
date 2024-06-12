"""Top-level ingest entry — pulls orders/customers/products into memory."""
from __future__ import annotations

import logging
from dataclasses import dataclass

import pandas as pd

from ingest import csv_loader

logger = logging.getLogger(__name__)


@dataclass
class RawTables:
    orders: pd.DataFrame
    customers: pd.DataFrame
    products: pd.DataFrame


def collect() -> RawTables:
    logger.info("ingest.collect: starting")
    orders = csv_loader.load_orders()
    customers = csv_loader.load_customers()
    products = csv_loader.load_products()
    logger.info(
        "ingest.collect: done orders=%d customers=%d products=%d",
        len(orders),
        len(customers),
        len(products),
    )
    return RawTables(orders=orders, customers=customers, products=products)
