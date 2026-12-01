# LAPORAN KEPATUHAN PRIVASI DATA DAN KEAMANAN INFORMASI (DATA PRIVACY REPORT)

## SISTEM INFORMASI ENTERPRISE ADMINISTRASI SMA NEGERI 1 BUNUT

| Standar Kepatuhan Keamanan & Privasi | Ketentuan yang Diterapkan | Hasil Audit Aktual | Status |
|---|---|---|---|
| **Pencegahan Kebocoran Kredensial** | Dilarang menampilkan password/token | Password & JWT Token Bersih dari Tangkapan Layar | PASS |
| **Perlindungan Data Pribadi (PII)** | NIK Siswa dilarang terekspos terbuka | NIK Siswa Dilindungi & Menggunakan Data Sintetis | PASS |
| **Kerahasiaan Bimbingan Konseling (BK)** | Catatan konseling privat wajib terlindungi | Hanya Deskripsi Kategori Masalah Umum Terekspos | PASS |
| **Proteksi Dokumen Privat Sekolah** | Dokumen disimpan dalam `PRIVATE_MEDIA_ROOT` | Dokumen Fisik Terlindungi dari Unduhan Ilegal | PASS |
| **Integritas Lingkungan Basis Data** | Dilarang mutasi/reseed database operasional | Database Utama 100% Utuh & Tidak Mengalami Reset | PASS |

---

## 1. Audit Ketiadaan Kredensial pada Artefak Visual dan Laporan

1. **Pemeriksaan Formulir Masuk (`LoginPage`):**
   - Pada `SCR-001` (halaman masuk awal), input teks sandi menggunakan elemen tipe `password` bertopeng titik (*masked bullets*).
   - Pada `SCR-002` (validasi form), pesan galat hanya menampilkan teks informatif `"Nama pengguna wajib diisi"` tanpa mencetak nilai sensitif.
2. **Pemeriksaan Sesi dan Penyimpanan Token:**
   - Token otentikasi JWT dikelola secara *memory-only* di client (`frontend/src/lib/api-client.ts`) dan tidak pernah disimpan ke `localStorage` maupun dicatat pada metadata manifest `SCREENSHOT_MANIFEST.json`.
   - File konfigurasi rahasia (`backend/.env`, `frontend/.env`) diverifikasi tidak terekspos pada tangkapan layar maupun berkas laporan terbuka.

---

## 2. Penanganan Data Pribadi Siswa dan Kasus Sensitif

1. **Data Siswa pada Modul Data Master:**
   - Data nama siswa, NISN, dan rombongan belajar yang ditampilkan berasal dari dataset pengujian sintetis yang telah disesuaikan dengan struktur operasional SMA Negeri 1 Bunut tanpa memuat data identitas kependudukan pribadi nyata masyarakat.
   - NIK siswa tidak ditampilkan pada kolom tabel publik untuk mencegah pencurian identitas (*identity theft*).
2. **Data Kasus Kesiswaan dan Bimbingan Konseling:**
   - Pada `SCR-033`, `SCR-034`, dan `SCR-039`, kasus kesiswaan yang ditampilkan menggunakan judul netral dan edukatif (contoh: *"Evaluasi Kedisiplinan dan Konseling Terpadu"*).
   - Catatan privat konselor yang bersifat rahasia (*counselor confidential notes*) dilindungi oleh otorisasi tingkat objek (*object-level authorization*) dan tidak terekspos pada antarmuka publik maupun peran non-konseling.

---

## 3. Verifikasi Keutuhan Dokumen Persuratan Sekolah

1. **Penyimpanan Berkas Privat (`PRIVATE_MEDIA_ROOT`):**
   - Berkas lampiran permohonan persuratan tersimpan pada direktori privat terproteksi dan hanya dapat diakses melalui endpoint yang memverifikasi izin sesi pengguna (`/api/administration/requests/{id}/download/{doc_id}`).
   - Pengambilan tangkapan layar dilakukan secara non-destruktif tanpa memicu unduhan fisik berkas sensitif yang melanggar batas otorisasi.

---

## 4. Kesimpulan Kepatuhan Privasi

Seluruh prosedur otomasi penangkapan layar mematuhi prinsip etika penelitian DSRM, regulasi Undang-Undang Perlindungan Data Pribadi (UU PDP No. 27 Tahun 2022), dan standar tata kelola keamanan enterprise. Tidak ditemukan kebocoran data sensitif dalam bentuk apa pun.
