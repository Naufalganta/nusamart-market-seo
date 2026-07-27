from collectors.freshness import enrich_with_freshness
from collectors.realtime_news import get_realtime_news
from collectors.trends_collector import get_indonesia_trends
from rag.vector_store import (
    reset_collection,
    search_similar,
    store_items,
)


def main() -> None:
    reset_collection()
    print("Collection lama berhasil dihapus.")

    news_result = get_realtime_news(
        keyword="kopi Indonesia",
        max_records=10,
    )

    news = enrich_with_freshness(
        news_result["items"],
        fresh_hours=24,
    )

    trends = enrich_with_freshness(
        get_indonesia_trends(),
        fresh_hours=24,
    )

    stored_news = store_items(news)
    stored_trends = store_items(trends)

    print("Berita tersimpan:", stored_news)
    print("Tren tersimpan   :", stored_trends)

    results = search_similar(
        query="peluang ekspor kopi Indonesia",
        limit=5,
    )

    print()
    print("=== HASIL PENCARIAN SEMANTIK ===")

    for index, result in enumerate(
        results,
        start=1,
    ):
        payload = result["payload"]

        print()
        print(f"{index}. Skor :", result["score"])
        print("   Judul     :", payload.get("title"))
        print("   Sumber    :", payload.get("source_type"))
        print(
            "   Freshness :",
            payload.get("freshness_status"),
        )
        print(
            "   Bukti     :",
            payload.get("evidence_level"),
        )
        print(
            "   Content   :",
            payload.get("content"),
        )


if __name__ == "__main__":
    main()