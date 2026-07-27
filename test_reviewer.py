from agents.reviewer import reviewer_agent
from graph.state import ResearchState


def main() -> None:
    test_state: ResearchState = {
        "query": "peluang ekspor kopi Indonesia",
        "target_audience": "pelaku UMKM kopi",
        "content_goal": "artikel edukasi SEO",

        "research_summary": (
            "Kopi Indonesia memiliki peluang di pasar global. "
            "Sistem resi gudang dapat membantu pengelolaan dan pemasaran. "
            "Tantangan UMKM meliputi konsistensi kualitas, produktivitas, "
            "dan keterbatasan akses pasar."
        ),

        "market_analysis": (
            "Peluang pasar berasal dari meningkatnya minat terhadap kopi "
            "lokal berkualitas. UMKM perlu memperkuat kualitas produk, "
            "distribusi, dan strategi pemasaran digital."
        ),

        "seo_strategy": (
            "Judul: Strategi Meningkatkan Ekspor Kopi Indonesia. "
            "Keyword utama: ekspor kopi Indonesia. "
            "Keyword sekunder: UMKM kopi, kualitas kopi lokal, "
            "dan sistem resi gudang. "
            "Artikel menggunakan bagian peluang pasar, tantangan, "
            "strategi, kesimpulan, dan call to action."
        ),

        "content_draft": """
### Strategi Meningkatkan Ekspor Kopi Indonesia

Kopi Indonesia memiliki peluang besar di pasarglobal. UMKM kopi perlu
menyiapkan strategi pengelolaan dan pemasaran yang tepat.

## Peluang Pasar

Minat terhadap kopi lokal berkualitas memberikan peluang bagi UMKM kopi.
Peluang pasar ini dapat membantu UMKM memperluas pemasaran produknya.

## Tantangan

Tantangan UMKM meliputi konsistensi kualitas, produktivitas, dan akses
pasar. Tantangan UMKM meliputi konsistensi kualitas, produktivitas,
dan akses pasar.

## Strategi

UMKM dapat menjaga kualitas produk, menggunakan sistem resigudang,
dan mengembangkan pemasaran digital. Denganmenggunakan strategi tersebut,
pengelolaan dan pemasaran produk dapat dilakukan dengan lebih baik.

## Kesimpulan

Penguatan kualitas, pengelolaan produk, dan pemasaran digital dapat
membantu UMKM menghadapi tantangan ekspor.

## Call to Action

Anda siapkan mengembangkan pasar kopi Anda? Mulailah mengevaluasi
kualitas produk dan strategi pemasaran bisnis Anda.
""",

        "status": "content_draft_completed",
    }

    result = reviewer_agent(test_state)

    print("Agent  :", result["current_agent"])
    print("Status :", result["status"])
    print("Review :", result["review_result"])
    print()
    print("=== KONTEN FINAL ===")
    print(result["final_content"])


if __name__ == "__main__":
    main()