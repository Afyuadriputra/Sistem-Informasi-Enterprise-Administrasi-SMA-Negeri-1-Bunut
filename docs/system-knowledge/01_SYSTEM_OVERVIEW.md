# 01. Gambaran Umum Sistem & Ruang Lingkup

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Sasaran Organisasi | SMA Negeri 1 Bunut, Kabupaten Pelalawan, Provinsi Riau |
| Arsitektur Utama | Modular Monolith (Django Ninja Backend + React Vite SPA Frontend) |
| Status Kesiapan | **READY — LOCAL_STARTUP_VERIFIED_AND_DATA_PRESERVED** |

---

## 1. Latar Belakang & Konteks Organisasi

SMA Negeri 1 Bunut merupakan institusi pendidikan menengah atas negeri terakreditasi yang berlokasi di Kecamatan Bunut, Kabupaten Pelalawan, Riau. Dalam operasional sehari-hari, sekolah melayani ratusan siswa aktif, puluhan tenaga pendidik (guru mata pelajaran dan wali kelas), serta staf tenaga kependidikan (Tata Usaha dan Bimbingan Konseling) di bawah kepemimpinan Kepala Sekolah.

Sebelum implementasi sistem ini, proses administrasi operasional sekolah menghadapi tantangan nyata:
1. **Pencatatan Presensi Terfragmentasi:** Guru mencatat kehadiran siswa secara manual di lembaran kertas atau buku jurnal kelas. Rekapitulasi bulanan memakan waktu berhari-hari dan rawan ketidaksinkronan data antara wali kelas dan pihak kesiswaan.
2. **Kerahasiaan Catatan Konseling BK Rentan Bocor:** Catatan konseling kesiswaan dan bimbingan pribadi siswa bercampur dengan catatan pelanggaran disiplin umum, berisiko melanggar etika kerahasiaan bimbingan konseling dan menurunkan kepercayaan siswa terhadap guru BK.
3. **Birokrasi Pelayanan Persuratan Lambat:** Permohonan surat keterangan siswa aktif, surat rekomendasi, atau legalisasi dokumen oleh wali murid/siswa harus diproses manual bolak-balik antara staf Tata Usaha dan meja Kepala Sekolah, tanpa kejelasan status permohonan.
4. **Ketiadaan Visibilitas Eksekutif Real-Time:** Pimpinan sekolah tidak memiliki satu dasbor terpadu untuk melihat metrik kehadiran hari ini, permohonan yang menunggu tanda tangan/persetujuan, serta kasus kedisiplinan yang sedang berjalan.

---

## 2. Visi & Tujuan Sistem

Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut dibangun untuk menjawab seluruh tantangan di atas dengan menghadirkan satu platform digital terpadu berbasis web yang cepat, aman, berorientasi kontrak (*contract-first*), dan mudah digunakan pada berbagai perangkat kerja sekolah.

### Tujuan Utama:
1. **Otomasi Presensi Berkecepatan Tinggi:** Menyediakan antarmuka input presensi harian kelas massal dalam satu klik dengan eksekusi transaksi atomik (*all-or-nothing*) di backend dan deteksi benturan data secara optimistik (*optimistic locking*).
2. **Perlindungan Privasi Catatan Konseling (DEC-TECH-18):** Menerapkan isolasi data dan *privacy masking* di tingkat ORM/Serializer sehingga rincian konseling sensitif hanya dapat diakses oleh guru BK penanggung jawab, sementara Wali Kelas dan pihak luar hanya menerima status atau ringkasan rekomendasi non-privat.
3. **Digitalisasi Alur Kerja Persuratan Berjenjang:** Menyediakan antrean terstruktur mulai dari pencatatan permohonan oleh staf Tata Usaha, unggah berkas pendukung ke penyimpanan privat yang aman (*private storage outside web root*), pengajuan persetujuan pimpinan, hingga penyerahan dokumen fisik.
4. **Audit Trail Komprehensif & Akuntabilitas:** Mencatat setiap aktivitas penting sistem (login, mutasi status, unggah/unduh berkas privat, dan ekspor data) ke dalam tabel jejak audit (`activity_logs` dan `historical_attendances`).

---

## 3. Lingkup Domain Fungsional

Sistem terdiri dari enam domain bisnis modular yang saling terintegrasi secara modular monolitik:

```mermaid
mindmap
  root((Sistem Informasi Enterprise<br/>SMA Negeri 1 Bunut))
    Akun & Autentikasi
      Argon2 Password Hash
      JWT Dual Token Sesi
      Blacklist Redis Fail-Closed
      Manajemen 6 Peran
    Data Master
      Tahun Ajaran & Status Aktif
      Rombongan Belajar Kelas
      Biodata Siswa & NIS
      Pegawai & NIP
      Penempatan Rombel Siswa
      Penugasan Mengajar & Wali
    Presensi Akademik
      Roster Absensi Harian
      Simpan Massal Atomik
      Koreksi Transaksi 24 Jam
      Deteksi Benturan 409 Conflict
      Rekapitulasi Kelas & Siswa
      Ekspor Excel Cepat
    Kesiswaan & BK
      Pencatatan Kasus Siswa
      Alur Tindakan Konseling
      Proteksi Masking Privasi BK
      Timeline Riwayat Kasus
    Persuratan & Dokumen
      Katalog Jenis Layanan Surat
      Permohonan Surat Dinas
      Alur Disposisi Persetujuan
      Penyimpanan Berkas Privat
      Unduh Terproteksi Otorisasi
    Laporan & Audit
      Dasbor Berbasis Peran
      Ekspor Laporan PDF Resmi
      Ekspor Rekapitulasi Excel
      Log Jejak Aktivitas Sistem
```

---

## 4. Tumpukan Teknologi Aktual (Technology Stack)

Seluruh komponen teknologi dipilih berdasarkan pertimbangan performa tinggi, stabilitas jangka panjang, kepatuhan tipe ketat, dan keamanan kelas *enterprise*:

### 4.1. Lapisan Backend & API
- **Bahasa Pemrograman:** Python 3.12
- **Kerangka Kerja Inti:** Django 5.x
- **API Framework:** Django Ninja 1.3 (FastAPI-like performance di atas Django ORM)
- **Validasi Skema:** Pydantic v2 (Serialisasi cepat dan validasi tipe ketat)
- **Otentikasi & Sesi:** `ninja_jwt` dengan rotasi refresh token otomatis dan penandatanganan HMAC-SHA256
- **Pengamanan Sandi:** `Argon2PasswordHasher` (RFC 9106)
- **Audit Riwayat Model:** `django-simple-history`
- **Runner Server HTTP:** Granian 2.8.8 (Rust-based ASGI HTTP runner dengan dukungan interface `asginl`)

### 4.2. Lapisan Basis Data & Caching
- **Basis Data Pengembangan & Uji:** SQLite 3 dengan mode *Write-Ahead Logging* (WAL) dan `PRAGMA foreign_keys = ON`
- **Basis Data Produksi:** PostgreSQL 17
- **Caching & Blacklist Sesi:** Redis 7 (dijalankan via daemon WSL2 Ubuntu)
- **Penyimpanan Dokumen:** Berkas privat disimpan di luar web root publik (`PRIVATE_MEDIA_ROOT`) dengan penamaan berbasis UUID acak (`storage_key`)

### 4.3. Lapisan Frontend Web (SPA)
- **Kerangka Kerja UI:** React 18
- **Bahasa Antarmuka:** TypeScript 5.x (Strict mode)
- **Build Tool:** Vite 5.4.14
- **CSS & Desain Sistem:** Tailwind CSS, Radix UI Primitives, Lucide React Icons
- **Manajemen State Klien:** Zustand (Auth Store berbasis memori non-persist untuk mencegah kebocoran XSS)
- **Data Fetching & Cache Klien:** TanStack React Query v5
- **HTTP Client:** Axios dengan *single-flight refresh token queue* dan *idempotent retry interceptor*

---

## 5. Ringkasan Metrik Data & Status Operasional

Berdasarkan dataset aktual pada basis data per 16 November 2026:
- **Tahun Akademik Aktif:** 2026/2027 (ID: 1, `is_active: true`)
- **Total Siswa Terdaftar:** 533 siswa (485 siswa berstatus `AKTIF`, 469 siswa terdaftar dalam 18 rombongan belajar aktif)
- **Total Pegawai/Guru:** 50 pegawai
- **Total Akun Pengguna:** 45 pengguna yang mencakup 6 peran operasional
- **Total Data Presensi:** 11.376 baris data presensi harian siswa (8.136 pada 3 rombel utama sepanjang 75-76 hari sekolah, dan 3.240 pada 9 rombel paralel sepanjang 10 hari sekolah)
- **Total Kasus Kesiswaan:** 74 kasus dengan 192 event penanganan
- **Total Permohonan Surat:** 170 permohonan dengan 534 event riwayat persetujuan
- **Total Dokumen Privat:** 130 catatan dokumen dan 191 file PDF tersimpan di `private_media/`
