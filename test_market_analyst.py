from agents.market_analyst import market_analyst_agent
from graph.state import ResearchState


def main() -> None:
    test_state: ResearchState = {
        "query": "peluang pasar dan ekspor kopi Indonesia",
        "target_audience": "pelaku UMKM kopi",
        "content_goal": "artikel edukasi SEO",
        "research_summary": """
Ringkasan tren berdasarkan judul berita:

Topik yang muncul:
- Judul Sumber 1 menyebutkan: Kopi Indonesia Punya Daya Saing Tinggi di Pasar Global - detikFinance
- Judul Sumber 2 menyebutkan: Kopi Indonesia diminati pembeli global, potensi transaksi US$10,8 juta - IDNFinancials
- Judul Sumber 3 menyebutkan: 38,4 Ton Kopi Indonesia Tembus Pasar Tiongkok dan Maroko - Majalah HORTUS Archipelago
- Judul Sumber 4 menyebutkan: Produktivitas Kopi Indonesia Diprediksi Menurun akibat El Nino - Kompas.com
- Judul Sumber 5 menyebutkan: Kementan Pacu Hilirisasi Kopi Indonesia - Media Perkebunan

Indikasi peluang:
- Beberapa judul menyebutkan daya saing, minat pembeli global, transaksi, hilirisasi, atau akses pasar luar negeri.

Indikasi risiko:
- Salah satu judul menyebutkan prediksi penurunan produktivitas akibat El Nino.

Keterbatasan data:
- Isi artikel tidak tersedia.
- Penyebab, dampak, mekanisme, dan efektivitasnya belum dapat diverifikasi.
""",
        "status": "research_completed",
    }

    result = market_analyst_agent(test_state)

    print("Agent  :", result["current_agent"])
    print("Status :", result["status"])
    print()
    print("=== ANALISIS PASAR ===")
    print(result["market_analysis"])


if __name__ == "__main__":
    main()