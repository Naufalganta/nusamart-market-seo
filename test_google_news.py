from collectors.google_news_collector import search_google_news


def main() -> None:
    results = search_google_news(
        keyword="kopi Indonesia",
        max_records=10,
    )

    print(f"Jumlah berita: {len(results)}")

    for item in results[:5]:
        print()
        print("Waktu   :", item["published_at"])
        print("Judul   :", item["title"])
        print("Sumber  :", item["domain"])
        print("Summary :", item.get("summary"))
        print("Content :", item.get("content"))
        print("URL     :", item["url"])


if __name__ == "__main__":
    main()