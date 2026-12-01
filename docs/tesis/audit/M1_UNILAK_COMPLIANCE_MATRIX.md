# M1 — AUDIT BUKU PEDOMAN UNILAK 2025 (COMPLIANCE MATRIX)

**Acuan Utama:** *Buku Panduan Penulisan Tesis Sekolah Pascasarjana Universitas Lancang Kuning — Edisi Revisi 2025 (28 Agustus 2025)*  
**Acuan Khusus Program Studi:** Lampiran 16 halaman 59 (*Metode Penelitian Ilmu Komputer — Konsentrasi Data Sains dan Sistem Informasi Enterprise*)  
**Baseline yang Diaudit:** `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISED.docx`

---

## 1. Catatan Ketidakkonsistenan Internal Pedoman & Keputusan Editorial

| No | Ketidakkonsistenan pada Buku Pedoman | Lokasi Pedoman | Keputusan Editorial yang Diterapkan | Perlu Konfirmasi Pembimbing? |
|---|---|---|---|---|
| 1 | Penomoran subbab huruf kapital (`A, B, C`) vs desimal (`1.1, 1.2, 1.3`) | Hal. 24 (F.5) vs Lampiran 16 Hal. 59 | Menggunakan **penomoran desimal** (`1.1`, `1.2`, `1.3`, `1.4`; `2.1`, `2.2`, `2.3`; `3.1`–`3.4`) sesuai format khusus Magister Ilmu Komputer (Lampiran 16). | Ya (konfirmasi formal) |
| 2 | Nomor subbab `1.3` tertulis dua kali pada Lampiran 16 (`1.3 Tujuan Penelitian` lalu `1.3 Hipotesis (Opsional)` sebelum `1.5 Ruang Lingkup`) | Lampiran 16 Hal. 59 | Karena penelitian DSRM tidak memaksakan hipotesis statistik formal, subbab BAB I disusun berurutan: `1.1 Latar Belakang`, `1.2 Perumusan Masalah`, `1.3 Tujuan Penelitian`, `1.4 Ruang Lingkup Penelitian`. | Tidak (koreksi editorial jelas) |
| 3 | Panjang judul maksimal 15 kata vs judul penelitian saat ini 19 kata | Hal. 11 & Lampiran 1 Hal. 32 | **Mempertahankan judul asli 19 kata** sesuai Aturan Non-Negotiable No. 20 (*"Jangan mengubah judul penelitian secara sepihak"*). Usulan pemendekan 15 kata dicatat sebagai opsi untuk konfirmasi pembimbing. | **Ya (Wajib konfirmasi pembimbing)** |
| 4 | Ukuran logo sampul `5 cm` (ketentuan umum) vs `4 × 4 cm` (Lampiran 1) | Ketentuan umum vs Lampiran 1 | Menggunakan proporsi `4 × 4 cm` sesuai contoh sampul Lampiran 1 dengan menjaga rasio aspek asli logo UNILAK. | Tidak |
| 5 | Batas kata Abstrak: `250–300 kata` (hlm. 5) vs maks. 2 halaman 1 spasi (hlm. 23) | Bagian I & III | Menyusun Abstrak (ID) dan Abstract (EN) masing-masing **1 halaman, spasi 1,0, 250–300 kata**, memuat tujuan, metode, rancangan evaluasi, dan luaran tanpa klaim hasil penelitian selesai. | Tidak |
| 6 | Format kertas `Kuartol` (hlm. 23 E.8) vs standar `A4` pada instruksi M14 | Hal. 23 vs M14 | Menggunakan **A4 (21,0 × 29,7 cm)** dengan margin kiri 4 cm, atas 3 cm, kanan 3 cm, bawah 3 cm. | Tidak |

---

## 2. Matriks Kepatuhan Pedoman UNILAK 2025

| ID | Ketentuan Pedoman | Lokasi / Hal. | Kondisi Dokumen Baseline (`REVISED.docx`) | Status Awal | Tindakan Perbaikan | Target Bukti Hasil Revisi |
|---|---|---|---|---|---|---|
| U-01 | Judul maksimal 15 kata, kapital, piramida terbalik | Hal. 11, Lamp. 1 | 19 kata, kapital, belum piramida terbalik | `PARTIAL` | Pertahankan judul asli 19 kata (Aturan 20), tata piramida terbalik, catat opsi 15 kata di audit | Halaman Sampul (i) & M11 Audit |
| U-02 | Sampul Depan & Sampul Dalam (judul, jenis, logo UNILAK, nama, NIM, prodi, pascasarjana, tahun) | Lampiran 1 (Hal. 32) | Logo & identitas masih placeholder `[...]` | `NON_COMPLIANT` | Lengkapi layout formal sesuai Lampiran 1; pasang logo resmi UNILAK (jika diperoleh resmi) atau placeholder terstruktur | Cover & Sampul Dalam |
| U-03 | Lembar Persetujuan (Pembimbing I kiri, Pembimbing II kanan, Kaprodi tengah bawah, tanpa border tabel) | Lampiran 2 (Hal. 33) | Nama pembimbing masih `[NAMA PEMBIMBING I/II]` | `NON_COMPLIANT` | Isi nama & gelar resmi Pembimbing I & II; buat tabel 2 kolom tanpa border; tandai NIDN/Kaprodi bila butuh konfirmasi | Lembar Persetujuan (ii) |
| U-04 | Kata Pengantar formal & berurutan | Lampiran 6 | Hanya 1 baris catatan draf | `NON_COMPLIANT` | Susun Kata Pengantar formal sesuai struktur akademik | Kata Pengantar |
| U-05 | Abstrak (ID) & Abstract (EN) 1 spasi, 250–300 kata, 3–5 kata kunci | Hal. 5, 19, Lamp. 7 | Sudah ada, namun perlu diselaraskan dengan sistem aktual | `PARTIAL` | Perbarui Abstrak ID & Abstract EN (miring) sesuai DSRM, TOGAF ADM, dan sistem aktual tanpa mengarang hasil | Abstrak & Abstract |
| U-06 | Daftar Isi, Daftar Tabel, Daftar Gambar otomatis (Word native fields) | Hal. 20–21 | Ada teks instruksi `[Perbarui field...]` dan TOC manual/tidak sinkron | `PARTIAL` | Gunakan field native `TOC`, `TOC \c "Tabel"`, `TOC \c "Gambar"` dan update via Word COM | Daftar Isi, Tabel, Gambar |
| U-07 | Sistematika BAB I mengikuti Lampiran 16 MIK (`1.1`–`1.4`) | Lampiran 16 (Hal. 59) | Menggunakan `A..H` (format lama) | `NON_COMPLIANT` | Restrukturisasi ke `1.1 Latar Belakang`, `1.2 Perumusan Masalah`, `1.3 Tujuan Penelitian`, `1.4 Ruang Lingkup Penelitian` | BAB I |
| U-08 | Sistematika BAB II mengikuti Lampiran 16 MIK (`2.1`–`2.3`) | Lampiran 16 (Hal. 59) | Menggunakan `A..G` | `NON_COMPLIANT` | Restrukturisasi ke `2.1 Kajian Teori`, `2.2 Penelitian Terdahulu`, `2.3 Kerangka Pemikiran` | BAB II |
| U-09 | Sistematika BAB III mengikuti Lampiran 16 MIK (`3.1`–`3.4`) | Lampiran 16 (Hal. 59) | Menggunakan `A..S` (terpecah 19 subbab) | `NON_COMPLIANT` | Konsolidasi menjadi `3.1 Jenis Penelitian`, `3.2 Populasi dan Sampel`, `3.3 Teknik Pengumpulan Data`, `3.4 Teknik Analisis Data` (plus jadwal & matriks keterkaitan proporsional) | BAB III |
| U-10 | Margin A4 (Kiri 4 cm, Atas 3 cm, Kanan 3 cm, Bawah 3 cm), TNR 12 pt, spasi 1,5, indentasi 1,25 cm | Hal. 23 (E.1–E.11) | Sebagian belum seragam | `PARTIAL` | Terapkan di seluruh section melalui Word Styles & `PageSetup` | Seluruh Dokumen |
| U-11 | Penomoran halaman: Awal = Romawi kecil tengah bawah; Isi = Arab kanan atas (kecuali halaman judul BAB tengah bawah) | Hal. 24 (F.1–F.3) | 4 sections ada di baseline, perlu verifikasi konsistensi | `PARTIAL` | Pisahkan section Awal vs Utama; aktifkan `Different First Page` pada setiap BAB | Header/Footer tiap Section |
| U-12 | Format Tabel: 3 garis horizontal utama, tanpa garis vertikal, judul di atas, repeat header row | Hal. 24–25 (G) | Beberapa tabel masih memiliki border penuh / tanpa repeat header | `PARTIAL` | Format ulang seluruh tabel dengan 3 garis horizontal, tanpa garis vertikal, `tblHeader` aktif | Seluruh Tabel |
| U-13 | Format Gambar: caption `Gambar` di bawah gambar, resolusi tajam, tidak melampaui margin | Hal. 24 (F.7–F.8) | 0 gambar di `REVISED.docx`, hanya placeholder teks | `NON_COMPLIANT` | Hasilkan diagram berbasis kode aktual & sisipkan dengan Word `SEQ` caption | Seluruh Gambar |
| U-14 | Sitasi & Daftar Pustaka APA 7th Edition menggunakan Native Word `CITATION` & `BIBLIOGRAPHY` | M12 & Pedoman | Sitasi teks biasa, bukan Word `CITATION` field | `NON_COMPLIANT` | Integrasikan `Word_Sources.xml` ke `customXml` + field `wdFieldCitation` + `wdFieldBibliography` | Seluruh Sitasi & Daftar Pustaka |
