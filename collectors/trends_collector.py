from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import feedparser


TRENDS_RSS_URL = "https://trends.google.com/trending/rss?geo=ID"


def get_indonesia_trends() -> list[dict[str, Any]]:
    feed = feedparser.parse(TRENDS_RSS_URL)

    if getattr(feed, "bozo", False) and not feed.entries:
        raise RuntimeError(
            f"Gagal membaca Google Trends RSS: {feed.bozo_exception}"
        )

    retrieved_at = datetime.now(timezone.utc).isoformat()
    results: list[dict[str, Any]] = []

    for index, entry in enumerate(feed.entries):
        title = entry.get("title", "").strip()

        if not title:
            continue

        results.append(
            {
                "id": f"trend-{index}-{title}",
                "title": title,
                "url": entry.get("link", ""),
                "published_at": entry.get("published", ""),
                "retrieved_at": retrieved_at,
                "source_type": "google_trends_rss",
                "content": title,
            }
        )

    return results
