# M6–M8 — CHAPTER REVIEWS (BAB I, BAB II, BAB III)

## M6 — BAB I PENDAHULUAN (`M6_CHAPTER_1_REVIEW.md` Equivalent)
- **Struktur:** Menggunakan penomoran desimal sesuai Lampiran 16 Magister Ilmu Komputer (`1.1 Latar Belakang`, `1.2 Perumusan Masalah`, `1.3 Tujuan Penelitian`, `1.4 Ruang Lingkup Penelitian`).
- **Grounding & Kejujuran Ilmiah:** Menjelaskan konteks SMA Negeri 1 Bunut, kesenjangan penelitian dari literatur terverifikasi (2019–2026), integrasi DSRM + TOGAF ADM, serta kedudukan *initial prototype* sebagai artefak awal DSRM yang akan divalidasi dan dievaluasi di lapangan (tanpa mengklaim hasil lapangan selesai).
- **Sitasi Native:** Seluruh klaim ilmiah terhubung ke Word `CITATION` fields.

## M7 — BAB II TINJAUAN PUSTAKA (`M7_CHAPTER_2_REVIEW.md` Equivalent)
- **Struktur:** `2.1 Kajian Teori` (6 sub-kajian terstruktur: SIE & Tata Kelola Sekolah, EA & TOGAF ADM, DSRM, Integrasi/BPMN/Konsistensi Data, Modular Monolith & RBAC, Evaluasi Sistem), `2.2 Penelitian Terdahulu` (Tabel 2.1 komparasi 16 studi terverifikasi + posisi penelitian ini dengan kategori *Dilaporkan / Tidak dilaporkan*), dan `2.3 Kerangka Pemikiran` (Gambar 2.1 & Gambar 2.2).

## M8 — BAB III METODE PENELITIAN (`M8_CHAPTER_3_REVIEW.md` Equivalent)
- **Struktur:** `3.1 Jenis Penelitian dan Kerangka Rancangan`, `3.2 Populasi, Informan, dan Sampel Penelitian`, `3.3 Teknik dan Instrumen Pengumpulan Data`, `3.4 Teknik Analisis Data dan Indikator Keberhasilan`.
- **Teknologi & Artefak:** Selaras 100% dengan repositori aktual (Django 5.x, Django Ninja 1.3, PostgreSQL 17 / SQLite WAL, Redis 7, React 18, TypeScript, 7 modul, 18 tabel, 49 operasi API, RBAC deny-by-default).
- **Integritas Data:** Tidak mengarang jumlah GTK/siswa atau baseline waktu lapangan; memisahkan tegas pengujian teknis repositori (114 Pytest, 74 Vitest, 7 Playwright E2E) dari evaluasi empiris pengguna sekolah.
