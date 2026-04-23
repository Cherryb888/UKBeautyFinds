"""CLI runner for niche research.

Usage:
    python -m research.run                 # all seeds
    python -m research.run --category posters
    python -m research.run --category planners
    python -m research.run --extra "kawaii cat print" --extra "pilates planner"
    python -m research.run --top 20        # show top N in terminal
"""
from __future__ import annotations

import argparse
import time
from pathlib import Path

from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table

from .etsy import EtsyClient, KeywordStats
from .mock import MockClient
from .score import score_rows
from .seeds import ALL_KEYWORDS, NOTION_KEYWORDS, PLANNER_KEYWORDS, POSTER_KEYWORDS

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--category", choices=["posters", "planners", "notion", "all"], default="all")
    p.add_argument("--extra", action="append", default=[], help="Extra keyword(s)")
    p.add_argument("--sample", type=int, default=25, help="Listings sampled per keyword")
    p.add_argument("--top", type=int, default=15, help="Top rows to print")
    p.add_argument("--sleep", type=float, default=0.3, help="Delay between requests (rate limit)")
    p.add_argument("--mock", action="store_true",
                   help="Use synthetic fixtures instead of the Etsy API (for offline testing)")
    return p.parse_args()


def pick_keywords(category: str, extras: list[str]) -> list[str]:
    base = {
        "posters": POSTER_KEYWORDS,
        "planners": PLANNER_KEYWORDS,
        "notion": NOTION_KEYWORDS,
        "all": ALL_KEYWORDS,
    }[category]
    seen: set[str] = set()
    out: list[str] = []
    for kw in [*base, *extras]:
        k = kw.strip().lower()
        if k and k not in seen:
            seen.add(k)
            out.append(k)
    return out


def collect(client: EtsyClient, keywords: list[str], sample: int, sleep: float,
            console: Console) -> list[KeywordStats]:
    stats: list[KeywordStats] = []
    for i, kw in enumerate(keywords, 1):
        try:
            s = client.keyword_stats(kw, sample=sample)
            stats.append(s)
            console.log(f"[{i}/{len(keywords)}] {kw:<45} listings={s.total_listings:>7} "
                        f"med_fav={s.median_num_favorers:>5.0f} avg_price={s.avg_price:>6.2f}")
        except Exception as e:
            console.log(f"[{i}/{len(keywords)}] {kw}  [red]failed: {e}[/red]")
        time.sleep(sleep)
    return stats


def render_table(df, top: int, console: Console) -> None:
    t = Table(title=f"Top {top} niches by opportunity score", show_lines=False)
    for col in ["rank", "keyword", "opportunity", "total_listings",
                "median_num_favorers", "avg_price", "top_num_favorers"]:
        t.add_column(col)
    for _, r in df.head(top).iterrows():
        t.add_row(
            str(r["rank"]),
            r["keyword"],
            f"{r['opportunity']:.1f}",
            f"{int(r['total_listings']):,}",
            f"{r['median_num_favorers']:.0f}",
            f"£{r['avg_price']:.2f}",
            str(int(r["top_num_favorers"])),
        )
    console.print(t)


def main() -> None:
    load_dotenv()
    args = parse_args()
    console = Console()

    keywords = pick_keywords(args.category, args.extra)
    mode = "MOCK (synthetic data)" if args.mock else "LIVE (Etsy API)"
    console.log(f"Researching {len(keywords)} keywords (category={args.category}, "
                f"sample={args.sample}, mode={mode})")
    if args.mock:
        console.print("[yellow]⚠  Mock mode: results are synthetic and must not drive real decisions.[/yellow]")

    DATA_DIR.mkdir(exist_ok=True)

    client_cm = MockClient() if args.mock else EtsyClient()
    sleep = 0.0 if args.mock else args.sleep
    with client_cm as client:
        stats = collect(client, keywords, args.sample, sleep, console)

    df = score_rows(stats)
    if df.empty:
        console.print("[red]No results — check ETSY_API_KEY and network.[/red]")
        return

    csv_path = DATA_DIR / "shortlist.csv"
    df.to_csv(csv_path, index=False)
    console.log(f"Wrote {csv_path}")
    render_table(df, args.top, console)


if __name__ == "__main__":
    main()
