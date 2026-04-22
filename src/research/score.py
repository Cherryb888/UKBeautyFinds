"""Opportunity scoring.

Signal design:
- demand: median favourites across top listings for the keyword. Median, not
  mean, because a single runaway listing distorts the mean and doesn't tell
  us whether *typical* top-ranked listings sell.
- supply: total active listing count for the keyword.
- price: avg price across the top sample. A higher price ceiling means fewer
  units to hit revenue targets.

opportunity = (demand * price) / log10(supply + 10)

Log-damped supply so going from 500 -> 5000 listings hurts less than
going from 50 -> 500 (the first threshold is where a niche becomes
competitive at all).
"""
from __future__ import annotations

import math
from dataclasses import asdict

import pandas as pd

from .etsy import KeywordStats


def score_rows(stats: list[KeywordStats]) -> pd.DataFrame:
    rows = [asdict(s) for s in stats]
    df = pd.DataFrame(rows)
    if df.empty:
        return df

    df["supply_damp"] = df["total_listings"].apply(lambda n: math.log10(max(n, 1) + 10))
    df["opportunity"] = (df["median_num_favorers"] * df["avg_price"]) / df["supply_damp"]
    df = df.sort_values("opportunity", ascending=False).reset_index(drop=True)
    df["rank"] = df.index + 1
    return df
