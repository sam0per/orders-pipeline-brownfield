"""SQLite loader — predates the SQLAlchemy rewrite, uses the raw driver."""
import sqlite3
from urllib.parse import urlparse


def _sqlite_path_from_url(url):
    parsed = urlparse(url)
    if parsed.scheme != "sqlite":
        raise ValueError("not a sqlite url: " + url)
    # sqlite:///./orders.db -> /./orders.db -> ./orders.db
    return parsed.path.lstrip("/")


def ensure_schema(db_url):
    path = _sqlite_path_from_url(db_url)
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS daily_revenue (
            order_date TEXT PRIMARY KEY,
            order_count INTEGER NOT NULL,
            revenue REAL NOT NULL
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS revenue_by_category (
            category TEXT PRIMARY KEY,
            order_count INTEGER NOT NULL,
            revenue REAL NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()
    print("[sqlite] ensure_schema ok db=", path)


def write_daily_revenue(db_url, df):
    path = _sqlite_path_from_url(db_url)
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    rows = [
        (str(r.order_date), int(r.order_count), float(r.revenue))
        for r in df.itertuples(index=False)
    ]
    cur.executemany(
        "INSERT OR REPLACE INTO daily_revenue (order_date, order_count, revenue) VALUES (?, ?, ?)",
        rows,
    )
    conn.commit()
    n = cur.rowcount
    conn.close()
    print(f"[sqlite] wrote daily_revenue rows={len(rows)} affected={n}")


def write_category_revenue(db_url, df):
    path = _sqlite_path_from_url(db_url)
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    rows = [
        (str(r.category), int(r.order_count), float(r.revenue))
        for r in df.itertuples(index=False)
    ]
    cur.executemany(
        "INSERT OR REPLACE INTO revenue_by_category (category, order_count, revenue) VALUES (?, ?, ?)",
        rows,
    )
    conn.commit()
    conn.close()
    print(f"[sqlite] wrote revenue_by_category rows={len(rows)}")
