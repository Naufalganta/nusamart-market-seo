from __future__ import annotations

import time
from datetime import datetime, timezone
from typing import Any

import requests


GDELT_URL = "https://api.gdeltproject.org/api/v2/doc/doc"


def search_latest_news(
    keyword: str,
    max_records: int = 10,
    timespan: str = "24h",
    max_retries: int = 3,
) -> list[dict[str, Any]]:
    """
    Mengambil berita terbaru dari GDELT DOC API.

    Jika terkena HTTP 429, fungsi menunggu lalu mencoba kembali.
    """

    keyword = keyword.strip()

    if not keyword:
        raise ValueError("Keyword tidak boleh kosong.")

    params = {
        "query": keyword,
        "mode": "artlist",
        "format": "json",
        "maxrecords": max_records,
        "sort": "datedesc",
        "timespan": timespan,
    }

    headers = {
        "User-Agent": (
            "MarketSEO-MAS/1.0 "
            "(academic research project; contact: local-development)"
        ),
        "Accept": "application/json",
    }

    last_error: Exception | None = None

    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(
                GDELT_URL,
                params=params,
                headers=headers,
                timeout=60,
            )

            if response.status_code == 429:
                retry_after = response.headers.get("Retry-After")

                if retry_after and retry_after.isdigit():
                    wait_seconds = int(retry_after)
                else:
                    wait_seconds = attempt * 15

                print(
                    f"GDELT membatasi permintaan. "
                    f"Mencoba lagi dalam {wait_seconds} detik "
                    f"({attempt}/{max_retries})..."
                )

                time.sleep(wait_seconds)
                continue

            response.raise_for_status()

            try:
                data = response.json()
            except requests.JSONDecodeError as exc:
                raise RuntimeError(
                    "GDELT tidak mengembalikan JSON yang valid."
                ) from exc

            retrieved_at = datetime.now(timezone.utc).isoformat()
            results: list[dict[str, Any]] = []

            for article in data.get("articles", []):
                title = str(article.get("title", "")).strip()
                url = str(article.get("url", "")).strip()

                if not title or not url:
                    continue

                results.append(
                    {
                        "id": url,
                        "title": title,
                        "url": url,
                        "domain": article.get("domain", ""),
                        "language": article.get("language", ""),
                        "published_at": article.get("seendate", ""),
                        "retrieved_at": retrieved_at,
                        "source_type": "gdelt",
                        "content": title,
                    }
                )

            return results

        except requests.RequestException as exc:
            last_error = exc

            if attempt < max_retries:
                wait_seconds = attempt * 10
                print(
                    f"Gagal menghubungi GDELT: {exc}. "
                    f"Mencoba lagi dalam {wait_seconds} detik..."
                )
                time.sleep(wait_seconds)

    raise RuntimeError(
        "GDELT gagal setelah beberapa percobaan. "
        "Gunakan fallback Google News RSS."
    ) from last_error
