from __future__ import annotations

from typing import Any

from agents.llm import get_llm
from graph.state import ResearchState
from rag.vector_store import search_similar


def format_sources(
    results: list[dict[str, Any]],
) -> str:
    if not results:
        return "Tidak ada sumber relevan yang ditemukan."

    source_lines: list[str] = []

    for index, result in enumerate(results, start=1):
        payload = result.get("payload", {})

        evidence = (
            payload.get("content")
            or payload.get("summary")
            or payload.get("snippet")
            or payload.get("description")
            or payload.get("text")
            or ""
        )

        if not evidence:
            evidence = (
                "Isi sumber tidak tersedia. "
                "Data hanya berupa judul berita."
            )

        source_lines.append(
            "\n".join(
                [
                    f"Sumber {index}:",
                    f"Judul: {payload.get('title', '-')}",
                    f"Isi sumber: {evidence}",
                    (
                        "Tingkat bukti: "
                        f"{payload.get('evidence_level', 'tidak diketahui')}"
                    ),
                    f"Jenis: {payload.get('source_type', '-')}",
                    f"Waktu: {payload.get('published_at', '-')}",
                    f"Freshness: {payload.get('freshness_status', '-')}",
                    f"Skor relevansi: {result.get('score', 0)}",
                    f"URL: {payload.get('url', '-')}",
                ]
            )
        )

    return "\n\n".join(source_lines)


def get_title(
    item: dict[str, Any],
) -> str:
    """
    Mengambil judul sumber dengan aman.
    """

    return str(
        item.get("payload", {}).get("title", "")
    ).strip()


def find_matching_titles(
    results: list[dict[str, Any]],
    keywords: list[str],
) -> list[str]:
    """
    Mencari judul yang mengandung salah satu keyword.
    """

    matching_titles: list[str] = []

    for item in results:
        title = get_title(item)
        title_lower = title.lower()

        if any(
            keyword.lower() in title_lower
            for keyword in keywords
        ):
            matching_titles.append(title)

    return matching_titles


def build_title_only_summary(
    results: list[dict[str, Any]],
) -> str:
    """
    Membuat ringkasan netral jika semua sumber hanya berupa judul.
    """

    lines: list[str] = [
        "Ringkasan tren berdasarkan judul berita:",
        "",
        "Topik yang muncul:",
    ]

    for index, result in enumerate(results, start=1):
        title = get_title(result) or "-"

        lines.append(
            f"- Judul Sumber {index} menyebutkan: {title}"
        )

    opportunity_keywords = [
        "berkembang",
        "pertumbuhan",
        "tumbuh",
        "meningkat",
        "kenaikan",
        "terpopuler",
        "favorit",
        "memimpin",
        "pimpin",
        "dominasi",
        "bersinar",
        "peluang",
        "potensi",
        "inovasi",
        "ekspansi",
        "permintaan",
        "peminat",
        "daya saing",
        "transaksi",
        "hilirisasi",
        "pasar global",
        "pembeli global",
        "tembus pasar",
        "produk lokal",
        "mulai dilirik",
        "dilirik",
        "pangsa pasar",
        "kuasai",
        "menguasai",
        "penjualan",
    ]

    risk_keywords = [
        "persaingan",
        "tantangan",
        "risiko",
        "ancaman",
        "menurun",
        "penurunan",
        "turun",
        "melemah",
        "impor",
        "krisis",
        "hambatan",
        "kendala",
        "gagal",
        "el nino",
        "perang harga",
    ]

    opportunity_titles = find_matching_titles(
        results=results,
        keywords=opportunity_keywords,
    )

    risk_titles = find_matching_titles(
        results=results,
        keywords=risk_keywords,
    )

    lines.extend(
        [
            "",
            "Indikasi peluang:",
        ]
    )

    if opportunity_titles:
        for title in opportunity_titles:
            lines.append(
                "- Judul berikut menunjukkan indikasi peluang "
                f'atau perkembangan positif: "{title}"'
            )

        lines.append(
            "- Indikasi tersebut masih perlu diverifikasi "
            "melalui isi artikel lengkap."
        )
    else:
        lines.append(
            "- Belum ada indikasi peluang yang cukup jelas "
            "dari judul sumber."
        )

    lines.extend(
        [
            "",
            "Indikasi risiko:",
        ]
    )

    if risk_titles:
        for title in risk_titles:
            lines.append(
                "- Judul berikut menunjukkan indikasi risiko "
                f'atau tantangan: "{title}"'
            )

        lines.append(
            "- Penyebab, tingkat risiko, dan dampaknya belum "
            "dapat dipastikan tanpa membaca isi artikel."
        )
    else:
        lines.append(
            "- Belum ada indikasi risiko yang cukup jelas "
            "dari judul sumber."
        )

    lines.extend(
        [
            "",
            "Keterbatasan data:",
            (
                "- Isi artikel tidak tersedia. Penyebab, dampak, "
                "mekanisme, dan efektivitasnya belum dapat diverifikasi."
            ),
            (
                "- Ringkasan ini hanya menggambarkan topik dan indikasi "
                "yang tampak langsung pada judul berita."
            ),
        ]
    )

    return "\n".join(lines)


def research_agent(
    state: ResearchState,
) -> dict[str, Any]:
    query = state.get(
        "query",
        "",
    ).strip()

    if not query:
        raise ValueError(
            "Research Agent membutuhkan query penelitian."
        )

    results = search_similar(
        query=query,
        limit=5,
    )

    if not results:
        return {
            "retrieved_context": [],
            "research_summary": (
                "Tidak ada sumber relevan yang ditemukan "
                f'untuk topik "{query}".'
            ),
            "current_agent": "research_agent",
            "status": "research_no_sources",
        }

    all_title_only = all(
        item.get("payload", {}).get("evidence_level")
        == "title_only"
        for item in results
    )

    if all_title_only:
        return {
            "retrieved_context": results,
            "research_summary": build_title_only_summary(
                results
            ),
            "current_agent": "research_agent",
            "status": "research_completed",
        }

    source_context = format_sources(results)

    llm = get_llm(
        temperature=0.0,
        num_predict=500,
    )

    prompt = f"""
Anda adalah Research Agent untuk analisis tren berita.

PENTING:
Sebagian sumber mungkin hanya memiliki judul berita.
Judul bukan isi artikel lengkap.

Topik riset:
{query}

Sumber:
{source_context}

Tugas:
1. Buat analisis hanya berdasarkan teks yang benar-benar tersedia.
2. Jangan menganggap judul sebagai bukti penjelasan yang lebih luas.
3. Jangan menambahkan penyebab, dampak, manfaat, strategi, atau hubungan
   bisnis yang tidak tertulis pada sumber.
4. Jangan mengubah kata "diprediksi" menjadi fakta yang sudah terjadi.
5. Angka, negara, perusahaan, dan produk hanya boleh disebut jika
   tertulis langsung pada sumber.
6. Pisahkan hasil menjadi:
   - Topik yang muncul
   - Indikasi peluang
   - Indikasi risiko
   - Keterbatasan data
7. Maksimal 350 kata.
8. Hindari pengulangan.
9. Sebutkan nomor sumber.
10. Gunakan bahasa Indonesia yang singkat, netral, dan hati-hati.
11. Jangan mengarang fakta untuk melengkapi bagian yang kosong.
12. Jelaskan dengan tegas jika informasi hanya berupa indikasi dari judul.

Keluarkan hanya ringkasan riset.
"""

    response = llm.invoke(prompt)

    return {
        "retrieved_context": results,
        "research_summary": response.content.strip(),
        "current_agent": "research_agent",
        "status": "research_completed",
    }