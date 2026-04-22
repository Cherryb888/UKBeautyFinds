"""Etsy Open API v3 client (read-only, API-key auth).

Docs: https://developers.etsy.com/documentation/reference
Endpoint used: /application/listings/active
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

BASE_URL = "https://openapi.etsy.com/v3"


@dataclass
class KeywordStats:
    keyword: str
    total_listings: int
    sample_size: int
    avg_price: float
    avg_num_favorers: float
    top_num_favorers: int
    median_num_favorers: float


class EtsyClient:
    def __init__(self, api_key: str | None = None, timeout: float = 20.0):
        key = api_key or os.environ.get("ETSY_API_KEY")
        if not key:
            raise RuntimeError("ETSY_API_KEY is not set. Copy .env.example to .env and fill it in.")
        self._client = httpx.Client(
            base_url=BASE_URL,
            headers={"x-api-key": key},
            timeout=timeout,
        )

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "EtsyClient":
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()

    @retry(stop=stop_after_attempt(4), wait=wait_exponential(min=1, max=16))
    def _get(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        resp = self._client.get(path, params=params)
        resp.raise_for_status()
        return resp.json()

    def find_active_listings(
        self,
        keyword: str,
        limit: int = 25,
        sort_on: str = "score",
        sort_order: str = "desc",
    ) -> dict[str, Any]:
        return self._get(
            "/application/listings/active",
            {
                "keywords": keyword,
                "limit": limit,
                "sort_on": sort_on,
                "sort_order": sort_order,
            },
        )

    def keyword_stats(self, keyword: str, sample: int = 25) -> KeywordStats:
        data = self.find_active_listings(keyword, limit=sample)
        results = data.get("results", []) or []
        total = int(data.get("count", 0))

        prices = [float(r["price"]["amount"]) / float(r["price"]["divisor"])
                  for r in results if r.get("price", {}).get("divisor")]
        favorers = [int(r.get("num_favorers", 0)) for r in results]
        favorers_sorted = sorted(favorers)
        median = favorers_sorted[len(favorers_sorted) // 2] if favorers_sorted else 0.0

        return KeywordStats(
            keyword=keyword,
            total_listings=total,
            sample_size=len(results),
            avg_price=round(sum(prices) / len(prices), 2) if prices else 0.0,
            avg_num_favorers=round(sum(favorers) / len(favorers), 1) if favorers else 0.0,
            top_num_favorers=max(favorers) if favorers else 0,
            median_num_favorers=float(median),
        )
