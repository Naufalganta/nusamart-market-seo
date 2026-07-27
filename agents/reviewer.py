from __future__ import annotations

from typing import Any

from agents.llm import get_llm
from graph.state import ResearchState


def reviewer_agent(
    state: ResearchState,
) -> dict[str, Any]:
    query = state.get(
        "query",
        "",
    ).strip()

    target_audience = state.get(
        "target_audience",
        "pembaca umum",
    ).strip()

    content_draft = state.get(
        "content_draft",
        "",
    ).strip()

    research_summary = state.get(
        "research_summary",
        "",
    ).strip()

    seo_strategy = state.get(
        "seo_strategy",
        "",
    ).strip()

    market_analysis = state.get(
        "market_analysis",
        "",
    ).strip()

    if not query:
        raise ValueError(
            "Reviewer membutuhkan topik riset."
        )

    if not content_draft:
        raise ValueError(
            "Reviewer membutuhkan draf konten."
        )

    if not research_summary:
        raise ValueError(
            "Reviewer membutuhkan ringkasan riset."
        )

    title_only_mode = (
        "Ringkasan tren berdasarkan judul berita"
        in research_summary
        or "Analisis pasar berdasarkan judul berita"
        in market_analysis
        or "Isi artikel tidak tersedia"
        in research_summary
        or "Isi artikel tidak tersedia"
        in market_analysis
    )

    # Saat sumber hanya berupa judul, draf deterministik
    # langsung dijadikan konten final agar tidak muncul
    # fakta baru dari LLM.
    if title_only_mode:
        return {
            "review_result": "approved_title_only",
            "final_content": content_draft,
            "current_agent": "reviewer_agent",
            "status": "review_completed",
        }

    llm = get_llm(
        temperature=0.0,
        num_predict=800,
    )

    prompt = f"""
Anda adalah Reviewer Agent.

Tugas Anda adalah memperbaiki artikel tanpa mengubah topik utama,
tanpa menambahkan fakta baru, dan tanpa menghilangkan struktur wajib.

TOPIK RISET:
{query}

TARGET AUDIENS:
{target_audience}

RINGKASAN RISET SEBAGAI SATU-SATUNYA SUMBER FAKTA:
{research_summary}

ANALISIS PASAR:
{market_analysis}

STRATEGI SEO:
{seo_strategy}

DRAF ARTIKEL:
{content_draft}

STRUKTUR OUTPUT WAJIB:

# Judul artikel yang sesuai dengan topik "{query}"

## Pendahuluan

## Peluang Pasar

## Tantangan

## Strategi

## Kesimpulan

## Call to Action

ATURAN WAJIB:

1. Seluruh artikel harus sesuai dengan topik "{query}".
2. Artikel harus ditujukan kepada {target_audience}.
3. Pertahankan seluruh struktur wajib.
4. Gunakan ringkasan riset sebagai satu-satunya sumber fakta.
5. Hapus klaim yang tidak didukung ringkasan riset.
6. Jangan membuat negara, wilayah, angka, perusahaan, pihak,
   biaya, manfaat, hasil, atau hubungan bisnis baru.
7. Jangan mengubah prediksi, indikasi, atau potensi menjadi fakta pasti.
8. Jangan membuat internal link atau URL baru.
9. Jangan menawarkan kursus, konsultasi, atau layanan.
10. Jangan menjanjikan peningkatan penjualan atau keberhasilan bisnis.
11. Perbaiki kesalahan ejaan, spasi, kapitalisasi, dan tata bahasa.
12. Jangan menulis kata H1, H2, atau H3 di dalam heading.
13. Call to Action harus berupa ajakan umum untuk memeriksa sumber
    atau data yang lebih lengkap.
14. Panjang artikel maksimal 700 kata.
15. Keluarkan hanya artikel final.
16. Jangan menampilkan aturan atau instruksi prompt.
17. Jangan mengulang heading atau paragraf.
18. Berhenti tepat setelah bagian Call to Action.
19. Jangan menambahkan catatan, evaluasi, atau penjelasan setelah artikel.
20. Jangan mengganti topik dengan kopi, ekspor kopi, atau topik lain
    yang tidak sesuai input pengguna.

Jika informasi tidak didukung ringkasan riset, hapus informasi tersebut
dan jangan menggantinya dengan klaim baru.
"""

    response = llm.invoke(prompt)

    return {
        "review_result": "revised",
        "final_content": response.content.strip(),
        "current_agent": "reviewer_agent",
        "status": "review_completed",
    }