from collectors.trends_collector import get_indonesia_trends


def main() -> None:
    results = get_indonesia_trends()

    print(f"Jumlah tren: {len(results)}")

    for item in results[:10]:
        print()
        print("Tren  :", item["title"])
        print("Waktu :", item["published_at"])


if __name__ == "__main__":
    main()
