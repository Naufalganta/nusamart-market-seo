from __future__ import annotations

from typing import Any

from agents.llm import get_llm
from graph.state import ResearchState


def clean_topic_for_keywords(
    query: str,
) -> str:
    """
    Menghapus awalan umum agar keyword tidak berulang,
    misalnya 'tren tren pasar'.
    """

    topic_clean = query.strip()

    prefixes = [
        "tren pasar ",
        "peluang pasar ",
        "perkembangan pasar ",
        "analisis pasar ",
        "tren ",
        "peluang ",
    ]

    for prefix in prefixes:
        if topic_clean.lower().startswith(prefix):
            topic_clean = topic_clean[len(prefix):].strip()
            break

    return topic_clean


def build_title_only_seo_strategy(
    query: str,
    target_audience: str,
    content_goal: str,
) -> str:
    """
    Membuat strategi SEO aman dan dinamis ketika sumber
    hanya berupa judul berita.
    """

    query_clean = query.strip()
    topic_clean = clean_topic_for_keywords(
        query_clean,
    )

    return f"""
1. Search intent utama
- Informasional: mencari gambaran awal mengenai topik "{query_clean}".

2. Keyword utama
- {query_clean}

3. Keyword sekunder
- tren pasar {topic_clean}
- peluang pasar {topic_clean}
- tantangan bisnis {topic_clean}

4. Long-tail keywords
- informasi {query_clean} untuk {target_audience}
- peluang dan tantangan {topic_clean}
- strategi pemasaran {topic_clean} untuk {target_audience}

5. Judul artikel SEO
- Peluang, Tantangan, dan Strategi Terkait {query_clean.title()}

6. Meta description
- Ringkasan awal mengenai peluang, tantangan, dan strategi terkait {query_clean} berdasarkan judul berita terkini.

7. Struktur heading
- H1: Peluang, Tantangan, dan Strategi Terkait {query_clean.title()}
- H2: Pendahuluan
- H2: Peluang Pasar
- H2: Tantangan
- H2: Strategi
- H2: Kesimpulan
- H2: Call to Action

8. Rekomendasi internal link
- Tidak diberikan karena halaman internal yang tersedia belum diketahui.

9. Call to action
- Verifikasi sumber lengkap sebelum mengambil keputusan terkait topik ini.

10. Alasan strategi SEO
- Strategi disesuaikan dengan tujuan konten: {content_goal}.
- Keyword difokuskan pada kebutuhan {target_audience} tanpa menambahkan klaim di luar sumber.
""".strip()


def seo_strategist_agent(
    state: ResearchState,
) -> dict[str, Any]:
    query = state.get(
        "query",
        "",
    ).strip()

    research_summary = state.get(
        "research_summary",
        "",
    ).strip()

    market_analysis = state.get(
        "market_analysis",
        "",
    ).strip()

    target_audience = state.get(
        "target_audience",
        "pembaca umum",
    ).strip()

    content_goal = state.get(
        "content_goal",
        "artikel SEO",
    ).strip()

    if not query:
        raise ValueError(
            "SEO Strategist membutuhkan topik riset."
        )

    if not research_summary:
        raise ValueError(
            "SEO Strategist membutuhkan ringkasan riset."
        )

    if not market_analysis:
        raise ValueError(
            "SEO Strategist membutuhkan analisis pasar."
        )

    title_only_mode = (
        "Ringkasan tren berdasarkan judul berita"
        in research_summary
    )

    if title_only_mode:
        return {
            "seo_strategy": build_title_only_seo_strategy(
                query=query,
                target_audience=target_audience,
                content_goal=content_goal,
            ),
            "current_agent": "seo_strategist_agent",
            "status": "seo_strategy_completed",
        }

    llm = get_llm(
        temperature=0.2,
        num_predict=650,
    )

    prompt = f"""
Anda adalah SEO Strategist Agent.

Topik riset:
{query}

Target audiens:
{target_audience}

Tujuan konten:
{content_goal}

Ringkasan riset:
{research_summary}

Analisis pasar:
{market_analysis}

Buat hasil dengan struktur:

1. Search intent utama
2. Keyword utama
3. Keyword sekunder
4. Long-tail keywords
5. Judul artikel SEO
6. Meta description maksimal 160 karakter
7. Struktur heading H1, H2, dan H3
8. Rekomendasi internal link
9. Call to action
10. Alasan strategi SEO

Ketentuan:
- Maksimal 350 kata.
- Pastikan seluruh bagian 1 sampai 10 selesai ditulis.
- Setiap bagian cukup 1 sampai 3 poin.
- Bagian 10 maksimal 2 poin.
- Jangan menulis penjelasan panjang.
- Jangan membuat data statistik baru.
- Jangan membuat URL atau halaman yang belum tersedia.
- Jika halaman internal tidak diketahui, tulis bahwa rekomendasi internal link tidak tersedia.
- Jangan menawarkan kursus, pelatihan, atau konsultasi.
- Jangan membuat manfaat bisnis yang tidak ada dalam sumber.
- Jangan menjanjikan peningkatan penjualan.
- Jangan mengubah indikasi menjadi fakta pasti.
- Call to action maksimal 1 kalimat.
- Strategi harus sesuai dengan sumber riset.
- Gunakan bahasa Indonesia.
- Targetkan kebutuhan {target_audience}.
- Pastikan seluruh isi sesuai topik "{query}".
- Hindari pengulangan kata pada keyword.
"""

    response = llm.invoke(prompt)

    return {
        "seo_strategy": response.content.strip(),
        "current_agent": "seo_strategist_agent",
        "status": "seo_strategy_completed",
    }