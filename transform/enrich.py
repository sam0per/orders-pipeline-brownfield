"""Customer enrichment: attach country + signup_date onto orders."""
import pandas as pd


def attach_customer(orders, customers):
    joined = orders.merge(
        customers[["customer_id", "country", "signup_date"]],
        on="customer_id",
        how="left",
    )
    missing = joined["country"].isna().sum()
    if missing:
        print(f"[enrich] {missing} orders had no matching customer row")
    return joined
