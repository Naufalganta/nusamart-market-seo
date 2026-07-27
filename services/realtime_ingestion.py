from __future__ import annotations

from typing import Any

from collectors.realtime_news import get_realtime_news
from rag.vector_store import reset_collection, store_items


def refresh_realtime_data(
    query: str,
    max_records: int = 10,
) -> dict[str, Any]:
    """
    Mengambil berita terbaru berdasarkan query pengguna,
    menghapus data lama di Qdrant, lalu menyimpan data baru.
    """

    query = query.strip()

    if not query:
        raise ValueError(
            "Query untuk pengambilan berita tidak boleh kosong."
        )

    news_result = get_realtime_news(
        keyword=query,
        max_records=max_records,
        use_gdelt=False,
    )

    items = news_result.get(
        "items",
        [],
    )

    prepared_items: list[dict[str, Any]] = []

    for item in items:
        prepared_item = dict(item)

        prepared_item.setdefault(
            "source_type",
            news_result.get(
                "source",
                "google_news_rss",
            ),
        )

        prepared_item.setdefault(
            "evidence_level",
            "title_only",
        )

        prepared_item.setdefault(
            "freshness_status",
            "recent",
        )

        prepared_item["search_query"] = query

        prepared_items.append(
            prepared_item
        )

    if not prepared_items:
        return {
            "query": query,
            "source": news_result.get(
                "source",
                "-",
            ),
            "fetched": 0,
            "stored": 0,
            "status": "empty",
        }

    reset_collection()

    stored_count = store_items(
        prepared_items
    )

    return {
        "query": query,
        "source": news_result.get(
            "source",
            "-",
        ),
        "fetched": len(prepared_items),
        "stored": stored_count,
        "status": "success",
    }