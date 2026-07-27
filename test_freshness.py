from collectors.freshness import enrich_with_freshness
from collectors.realtime_news import get_realtime_news
from collectors.trends_collector import get_indonesia_trends


def main() -> None:
    news_result = get_realtime_news(
        keyword="kopi Indonesia",
        max_records=5,
    )

    news = enrich_with_freshness(
        news_result["items"],
        fresh_hours=24,
    )

    trends = enrich_with_freshness(
        get_indonesia_trends(),
        fresh_hours=24,
    )

    print("=== BERITA ===")
    print("Sumber:", news_result["source"])

    for item in news:
        print()
        print("Judul  :", item["title"])
        print("Umur   :", item["age_hours"], "jam")
        print("Status :", item["freshness_status"])

    print()
    print("=== GOOGLE TRENDS ===")

    for item in trends[:5]:
        print()
        print("Tren   :", item["title"])
        print("Umur   :", item["age_hours"], "jam")
        print("Status :", item["freshness_status"])


if __name__ == "__main__":
    main()
