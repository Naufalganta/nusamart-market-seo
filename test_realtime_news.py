from collectors.realtime_news import get_realtime_news


def main() -> None:
    result = get_realtime_news(
        keyword="kopi Indonesia",
        max_records=10,
    )

    print("Sumber :", result["source"])
    print("Status :", result["status"])
    print("Jumlah :", len(result["items"]))

    if result.get("gdelt_error"):
        print("Catatan GDELT:", result["gdelt_error"])

    for item in result["items"][:5]:
        print()
        print("Judul :", item["title"])
        print("Waktu :", item["published_at"])
        print("URL   :", item["url"])


if __name__ == "__main__":
    main()
