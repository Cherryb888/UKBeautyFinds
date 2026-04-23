"""Synthetic fixtures for offline pipeline testing.

These numbers are plausible-looking illustrative values — NOT real Etsy data.
They exist so the scoring + rendering pipeline can be exercised before API
access is granted. Do not make real niche decisions from mock output.
"""
from __future__ import annotations

from typing import Any

from .etsy import KeywordStats

# keyword -> (total_listings, avg_price_gbp, avg_favs, top_favs, median_favs)
_FIXTURES: dict[str, tuple[int, float, float, int, float]] = {
    # Broad notion — saturated, low per-listing demand
    "notion template": (22000, 6.50, 42, 3100, 18),
    "notion planner": (14500, 7.20, 55, 2400, 24),
    "notion dashboard": (8800, 8.10, 48, 1900, 22),
    # Productivity systems
    "notion second brain template": (1400, 14.00, 95, 780, 62),
    "notion gtd template": (420, 11.50, 58, 310, 41),
    "notion life os template": (950, 16.00, 110, 1200, 78),
    "notion weekly planner": (6200, 5.80, 38, 540, 19),
    "notion daily planner": (7100, 5.50, 41, 610, 21),
    # Neurodivergent — under-served, strong demand
    "notion adhd planner": (540, 12.00, 140, 1100, 96),
    "notion adhd dashboard": (180, 14.50, 115, 520, 88),
    "notion autism planner": (95, 13.00, 62, 280, 48),
    # Students — UK-specific
    "notion student planner": (3100, 7.50, 52, 720, 28),
    "notion gcse revision planner": (48, 9.00, 34, 180, 28),
    "notion a level planner": (72, 9.50, 41, 210, 31),
    "notion university planner": (820, 8.50, 58, 410, 36),
    "notion phd planner": (310, 15.00, 78, 520, 55),
    # Money / career
    "notion finance tracker": (4200, 9.00, 72, 1400, 38),
    "notion budget planner uk": (260, 10.50, 68, 390, 48),
    "notion freelancer template": (1850, 18.00, 95, 980, 52),
    "notion small business template": (2400, 22.00, 110, 1600, 58),
    "notion job search tracker": (680, 9.50, 82, 520, 54),
    # Life / wellness
    "notion habit tracker": (3800, 6.80, 62, 980, 32),
    "notion fitness planner": (2100, 8.50, 58, 710, 34),
    "notion meal planner": (2600, 7.20, 48, 680, 26),
    "notion reading tracker": (1900, 6.50, 71, 920, 44),
    "notion wedding planner uk": (140, 16.00, 85, 420, 62),
    "notion house move template": (85, 11.00, 44, 180, 35),
    # Creator economy
    "notion content planner": (3400, 10.50, 68, 1100, 38),
    "notion social media planner": (4100, 9.80, 71, 1250, 41),
    "notion youtube planner": (520, 11.00, 58, 380, 42),
    # Teachers
    "notion teacher planner uk": (62, 12.50, 38, 170, 31),
    "notion homeschool planner": (380, 10.00, 54, 340, 38),
}


def _stats_for(keyword: str) -> KeywordStats:
    k = keyword.lower().strip()
    if k in _FIXTURES:
        total, price, avg_favs, top_favs, median_favs = _FIXTURES[k]
    else:
        # Unseen keyword — small niche, mediocre signal
        total, price, avg_favs, top_favs, median_favs = (300, 8.00, 22, 140, 12)
    return KeywordStats(
        keyword=keyword,
        total_listings=total,
        sample_size=25,
        avg_price=price,
        avg_num_favorers=avg_favs,
        top_num_favorers=top_favs,
        median_num_favorers=float(median_favs),
    )


class MockClient:
    """Duck-typed stand-in for EtsyClient. Returns synthetic KeywordStats."""

    def keyword_stats(self, keyword: str, sample: int = 25) -> KeywordStats:
        return _stats_for(keyword)

    def close(self) -> None:
        pass

    def __enter__(self) -> "MockClient":
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()
