from collectors.gdelt_collector import search_latest_news


def main() -> None:
    results = search_latest_news(
        keyword="kopi Indonesia",
        max_records=10,
        timespan="24h",
    )

    print(f"Jumlah data: {len(results)}")

    for item in results[:5]:
        print()
        print("Waktu :", item["published_at"])
        print("Judul :", item["title"])
        print("URL   :", item["url"])


if __name__ == "__main__":
    main()
