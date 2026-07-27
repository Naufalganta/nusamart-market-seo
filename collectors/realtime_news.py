from __future__ import annotations

from typing import Any

from collectors.gdelt_collector import search_latest_news
from collectors.google_news_collector import search_google_news


def get_realtime_news(
    keyword: str,
    max_records: int = 10,
    use_gdelt: bool = False,
) -> dict[str, Any]:
    """
    Mengambil berita terbaru.

    Secara default memakai Google News RSS agar proses cepat.
    GDELT dapat diaktifkan kembali dengan use_gdelt=True.
    """

    keyword = keyword.strip()

    if not keyword:
        raise ValueError("Keyword tidak boleh kosong.")

    if use_gdelt:
        try:
            results = search_latest_news(
                keyword=keyword,
                max_records=max_records,
                timespan="24h",
                max_retries=1,
            )

            if results:
                return {
                    "source": "gdelt",
                    "status": "success",
                    "gdelt_error": None,
                    "items": results,
                }

            gdelt_error = "GDELT tidak mengembalikan data."

        except Exception as exc:
            gdelt_error = str(exc)

    else:
        gdelt_error = (
            "GDELT dinonaktifkan selama pengembangan "
            "untuk menghindari rate limit."
        )

    fallback_results = search_google_news(
        keyword=keyword,
        max_records=max_records,
    )

    return {
        "source": "google_news_rss",
        "status": "fallback" if use_gdelt else "primary",
        "gdelt_error": gdelt_error,
        "items": fallback_results,
    }
