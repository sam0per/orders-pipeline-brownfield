"""Drop duplicate orders, keeping the most recent record per order_id."""
import pandas as pd


def dedup_orders(df):
    before = len(df)
    df = df.sort_values("order_date").drop_duplicates(subset=["order_id"], keep="last")
    after = len(df)
    if before != after:
        print(f"[dedup] dropped {before - after} duplicate orders (kept latest)")
    return df.reset_index(drop=True)
