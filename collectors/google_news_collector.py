from __future__ import annotations

import html
import re
from datetime import datetime, timezone
from typing import Any
from urllib.parse import quote_plus

import feedparser


def clean_html(value: Any) -> str:
    """
    Membersihkan tag HTML dari ringkasan RSS.
    """

    text = str(value or "")
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def search_google_news(
    keyword: str,
    max_records: int = 10,
) -> list[dict[str, Any]]:
    keyword = keyword.strip()

    if not keyword:
        raise ValueError("Keyword tidak boleh kosong.")

    encoded_keyword = quote_plus(keyword)

    rss_url = (
        "https://news.google.com/rss/search"
        f"?q={encoded_keyword}"
        "&hl=id"
        "&gl=ID"
        "&ceid=ID:id"
    )

    feed = feedparser.parse(rss_url)

    if getattr(feed, "bozo", False) and not feed.entries:
        raise RuntimeError(
            f"Gagal membaca Google News RSS: {feed.bozo_exception}"
        )

    retrieved_at = datetime.now(timezone.utc).isoformat()
    results: list[dict[str, Any]] = []

    for index, entry in enumerate(feed.entries[:max_records]):
        title = str(
            entry.get("title", "")
        ).strip()

        url = str(
            entry.get("link", "")
        ).strip()

        if not title or not url:
            continue

        source = entry.get("source", {})

        if isinstance(source, dict):
            domain = str(
                source.get("title", "")
            ).strip()
        else:
            domain = str(source).strip()

        raw_summary = clean_html(
            entry.get("summary")
            or entry.get("description")
            or ""
        )

        normalized_title = re.sub(
            r"[^a-z0-9]+",
            "",
            title.lower(),
        )

        normalized_summary = re.sub(
            r"[^a-z0-9]+",
            "",
            raw_summary.lower(),
        )

        summary = raw_summary

        if (
            not summary
            or normalized_summary == normalized_title
            or normalized_summary in normalized_title
            or normalized_title in normalized_summary
        ):
            summary = ""

        content = summary or (
            "Isi artikel tidak tersedia pada Google News RSS. "
            "Data hanya berupa judul berita."
        )

        evidence_level = (
            "rss_summary"
            if summary
            else "title_only"
        )

        results.append(
            {
                "id": f"google-news-{index}-{url}",
                "title": title,
                "url": url,
                "domain": domain,
                "language": "Indonesia",
                "published_at": entry.get("published", ""),
                "retrieved_at": retrieved_at,
                "source_type": "google_news_rss",
                "summary": summary,
                "description": summary,
                "content": content,
                "evidence_level": evidence_level,
            }
        )

    return results