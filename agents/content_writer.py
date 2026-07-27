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


def capitalize_first(text: str) -> str:
    """
    Membuat huruf pertama menjadi kapital
    tanpa mengubah singkatan seperti UMKM.
    """

    if not text:
        return text

    return text[0].upper() + text[1:]


def build_title_only_content(
    query: str,
    target_audience: str,
    research_summary: str,
) -> str:
    """
    Membuat artikel dinamis ketika sumber hanya berupa
    judul berita.
    """

    topic_titles = extract_summary_section(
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

    limitations = extract_summary_section(
        research_summary,
        "Keterbatasan data:",
    )

    if not topic_titles:
        topic_titles = (
            "- Judul berita yang tersedia membahas topik "
            f'"{query}".'
        )

    if not opportunities:
        opportunities = (
            "- Belum ada indikasi peluang yang cukup jelas "
            "dari judul berita."
        )

    if not risks:
        risks = (
            "- Belum ada indikasi risiko yang cukup jelas "
            "dari judul berita."
        )

    if not limitations:
        limitations = (
            "- Isi artikel tidak tersedia sehingga informasi "
            "belum dapat diverifikasi secara menyeluruh."
        )

    article_title = query.strip().title()

    audience_sentence = capitalize_first(
        target_audience
    )

    return f"""
# Peluang, Tantangan, dan Strategi Terkait {article_title}

## Pendahuluan

Sejumlah judul berita membahas topik **{query}**. Informasi tersebut dapat digunakan sebagai gambaran awal bagi {target_audience}, tetapi belum dapat dianggap sebagai analisis lengkap karena isi artikel tidak tersedia.

Topik yang muncul pada sumber:

{topic_titles}

## Peluang Pasar

Berdasarkan judul berita yang tersedia, ditemukan indikasi berikut:

{opportunities}

Indikasi tersebut belum cukup untuk menyimpulkan kondisi pasar secara pasti. Konteks pihak yang terlibat, skala peluang, mekanisme, dan hasilnya masih perlu diperiksa melalui sumber lengkap.

## Tantangan

Judul berita juga memuat indikasi risiko atau tantangan berikut:

{risks}


## Strategi

{audience_sentence} dapat menggunakan hasil ini sebagai bahan riset awal. Sebelum menyusun strategi pemasaran atau keputusan bisnis, isi artikel asli, data resmi, dan sumber primer yang berkaitan dengan **{query}** perlu diperiksa terlebih dahulu.

## Kesimpulan

Judul berita memberikan gambaran awal mengenai peluang dan tantangan yang berkaitan dengan **{query}**. Namun, hasil ini masih memiliki keterbatasan karena analisis dilakukan berdasarkan judul sumber.

Keterbatasan data:

{limitations}

## Call to Action

Periksa sumber berita lengkap dan data resmi sebelum menentukan strategi atau mengambil keputusan bisnis.
""".strip()


def content_writer_agent(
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

    seo_strategy = state.get(
        "seo_strategy",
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
            "Content Writer membutuhkan topik riset."
        )

    if not research_summary:
        raise ValueError(
            "Content Writer membutuhkan ringkasan riset."
        )

    if not market_analysis:
        raise ValueError(
            "Content Writer membutuhkan analisis pasar."
        )

    if not seo_strategy:
        raise ValueError(
            "Content Writer membutuhkan strategi SEO."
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

    if title_only_mode:
        return {
            "content_draft": build_title_only_content(
                query=query,
                target_audience=target_audience,
                research_summary=research_summary,
            ),
            "current_agent": "content_writer_agent",
            "status": "content_draft_completed",
        }

    llm = get_llm(
        temperature=0.2,
        num_predict=750,
    )

    prompt = f"""
Anda adalah Content Writer Agent.

Tulis artikel SEO berdasarkan data berikut.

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

Strategi SEO:
{seo_strategy}

Struktur artikel wajib:

# Judul

## Pendahuluan

## Peluang Pasar

## Tantangan

## Strategi

## Kesimpulan

## Call to Action

Ketentuan:
- Gunakan bahasa Indonesia yang natural.
- Panjang maksimal 500 kata.
- Gunakan format Markdown.
- Semua isi harus sesuai topik "{query}".
- Gunakan keyword secara alami.
- Semua fakta wajib berasal dari ringkasan riset.
- Jangan membuat angka, lokasi, pihak, manfaat, atau hasil baru.
- Jangan mengubah prediksi atau indikasi menjadi fakta pasti.
- Jangan mengarang hubungan bisnis atau keberhasilan.
- Jangan menawarkan kursus, konsultasi, atau layanan.
- Jangan membuat internal link.
- Jangan menulis kata H1, H2, atau H3 pada heading.
- Jangan menampilkan kembali instruksi prompt.
- Jangan mengulang heading atau paragraf.
- Kesimpulan wajib satu paragraf.
- Call to Action maksimal dua kalimat.
- Keluarkan hanya artikel final.
"""

    response = llm.invoke(prompt)

    return {
        "content_draft": response.content.strip(),
        "current_agent": "content_writer_agent",
        "status": "content_draft_completed",
    }