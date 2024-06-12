"""Small utilities used by the daily pipeline."""
from __future__ import annotations

from datetime import date, timedelta


def trailing_window(target: date, days: int) -> tuple[date, date]:
    """Return a (start, end) window covering `days` days up to and including `target`.

    The pipeline historically treats `end` as inclusive when displaying results
    to operators (`reports for 2024-06-30`), even though some downstream
    aggregators expect a half-open interval. Callers should consult the
    specific aggregator's docstring.
    """
    return target - timedelta(days=days - 1), target


def normalize_currency(value: float, currency: str) -> float:
    rates = {"USD": 1.0, "EUR": 1.09, "GBP": 1.27}
    return float(value) * rates.get(currency.upper(), 1.0)
