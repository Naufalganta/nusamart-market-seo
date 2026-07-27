from __future__ import annotations

from typing import Any

from agents.llm import get_llm
from graph.state import ResearchState


def extract_summary_section(
    text: str,
    start_marker: str,
    end_marker: str | None = None,
) -> str:
    """
    Mengambil bagian tertentu dari ringkasan riset.
    """

    if start_marker not in text:
        return ""

    section = text.split(
        start_marker,
        maxsplit=1,
    )[1]

    if end_marker and end_marker in section:
        section = section.split(
            end_marker,
            maxsplit=1,
        )[0]

    return section.strip()


def build_title_only_analysis(
    query: str,
    target_audience: str,
    research_summary: str,
) -> str:
    """
    Membuat analisis netral dan dinamis ketika sumber
    hanya berupa judul berita.
    """

    topics = extract_summary_section(
        research_summary,
        "Topik yang muncul:",
        "Indikasi peluang:",
    )

    opportunities = extract_summary_section(
        research_summary,
        "Indikasi peluang:",
        "Indikasi risiko:",
    )

    risks = extract_summary_section(
        research_summary,
        "Indikasi risiko:",
        "Keterbatasan data:",
    )

    if not topics:
        topics = (
            f'- Judul berita yang tersedia membahas "{query}".'
        )

    if not opportunities:
        opportunities = (
            "- Belum ada indikasi peluang yang cukup jelas "
            "berdasarkan judul berita."
        )

    if not risks:
        risks = (
            "- Belum ada indikasi risiko yang cukup jelas "
            "berdasarkan judul berita."
        )

    return f"""
Analisis pasar berdasarkan judul berita:

1. Topik pasar yang muncul dari judul
{topics}

2. Indikasi peluang
{opportunities}

Informasi tersebut hanya berupa indikasi dari judul berita. Konteks dan tingkat peluang belum dapat dipastikan tanpa membaca isi sumber.

3. Indikasi risiko
{risks}


4. Target pembaca
- {target_audience} yang membutuhkan informasi awal mengenai topik "{query}".

5. Keterbatasan analisis
- Analisis hanya berdasarkan judul berita.
- Isi artikel tidak tersedia.
- Konteks angka, pihak, penyebab, dampak, dan mekanisme belum dapat diverifikasi.
- Analisis tidak digunakan sebagai satu-satunya dasar keputusan bisnis.

6. Saran penelitian lanjutan
- Membaca isi artikel asli untuk memverifikasi setiap informasi.
- Menggunakan data resmi atau sumber primer yang sesuai dengan topik "{query}".
""".strip()


def market_analyst_agent(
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

    target_audience = state.get(
        "target_audience",
        "pelaku bisnis",
    ).strip()

    if not query:
        raise ValueError(
            "Market Analyst membutuhkan topik riset."
        )

    if not research_summary:
        raise ValueError(
            "Market Analyst membutuhkan hasil dari Research Agent."
        )

    title_only_mode = (
        "Ringkasan tren berdasarkan judul berita"
        in research_summary
    )

    if title_only_mode:
        return {
            "market_analysis": build_title_only_analysis(
                query=query,
                target_audience=target_audience,
                research_summary=research_summary,
            ),
            "current_agent": "market_analyst_agent",
            "status": "market_analysis_completed",
        }

    llm = get_llm(
        temperature=0.0,
        num_predict=600,
    )

    prompt = f"""
Anda adalah Market Analyst Agent.

Topik riset:
{query}

Target audiens:
{target_audience}

Ringkasan riset:
{research_summary}

Buat analisis pasar dengan struktur:

1. Kondisi pasar
2. Tiga peluang utama
3. Tiga tantangan atau risiko
4. Target konsumen
5. SWOT singkat
6. Tiga rekomendasi bisnis

Aturan:
- Maksimal 500 kata.
- Pastikan semua bagian selesai ditulis.
- Gunakan bahasa Indonesia.
- Jangan membuat angka atau fakta baru.
- Gunakan hanya informasi dari ringkasan riset.
- Jangan mengarang untuk melengkapi bagian yang kosong.
- Gunakan bahasa yang netral dan hati-hati.
- Pastikan seluruh isi sesuai dengan topik riset.
"""

    response = llm.invoke(prompt)

    return {
        "market_analysis": response.content.strip(),
        "current_agent": "market_analyst_agent",
        "status": "market_analysis_completed",
    }