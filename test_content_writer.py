from agents.content_writer import content_writer_agent


state = {
    "query": "peluang pasar dan ekspor kopi Indonesia",
    "target_audience": "pelaku UMKM kopi",
    "content_goal": (
        "artikel edukasi SEO tentang peluang pasar, "
        "tantangan, dan strategi ekspor kopi Indonesia"
    ),
    "research_summary": """
Ringkasan tren berdasarkan judul berita:

Topik yang muncul:
- Judul Sumber 1 menyebutkan: Kopi Indonesia Punya Daya Saing Tinggi di Pasar Global.
- Judul Sumber 2 menyebutkan: Kopi Indonesia diminati pembeli global, potensi transaksi US$10,8 juta.
- Judul Sumber 3 menyebutkan: 38,4 Ton Kopi Indonesia Tembus Pasar Tiongkok dan Maroko.
- Judul Sumber 4 menyebutkan: Produktivitas Kopi Indonesia Diprediksi Menurun akibat El Nino.
- Judul Sumber 5 menyebutkan: Kementan Pacu Hilirisasi Kopi Indonesia.

Keterbatasan data:
- Isi artikel tidak tersedia.
- Penyebab, dampak, mekanisme, dan efektivitas belum dapat diverifikasi.
""".strip(),
    "market_analysis": """
Analisis pasar berdasarkan judul berita:

1. Topik pasar yang muncul dari judul
- Judul berita menyebutkan daya saing kopi Indonesia di pasar global.
- Judul berita menyebutkan minat pembeli global.
- Judul berita menyebutkan akses pasar ke Tiongkok dan Maroko.
- Judul berita menyebutkan prediksi penurunan produktivitas akibat El Nino.
- Judul berita menyebutkan upaya hilirisasi kopi Indonesia.

2. Keterbatasan analisis
- Isi artikel tidak tersedia.
- Analisis hanya berdasarkan judul berita.
""".strip(),
    "seo_strategy": """
1. Search intent utama
- Informasional.

2. Keyword utama
- peluang ekspor kopi Indonesia

3. Judul artikel SEO
- Peluang Pasar, Tantangan, dan Strategi Ekspor Kopi Indonesia

4. Struktur heading
- H1: Peluang Pasar, Tantangan, dan Strategi Ekspor Kopi Indonesia
- H2: Pendahuluan
- H2: Peluang Pasar
- H2: Tantangan
- H2: Strategi
- H2: Kesimpulan
- H2: Call to Action
""".strip(),
}


result = content_writer_agent(state)

print(f"Agent  : {result['current_agent']}")
print(f"Status : {result['status']}")
print()
print("=== DRAF KONTEN ===")
print(result["content_draft"])