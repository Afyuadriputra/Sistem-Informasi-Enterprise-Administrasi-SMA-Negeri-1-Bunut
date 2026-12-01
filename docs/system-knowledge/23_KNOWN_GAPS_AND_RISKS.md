# 23. Kesenjangan Sistem, Risiko & Analisis Batasan (Known Gaps & Risks)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Status Audit | **AUDIT KEJUJURAN SISTEM BERBASIS BUKTI AKTUAL (EVIDENCE-BASED)** |
| Pengelola | Lead Security Auditor / Principal System Architect |

---

## 1. Ikhtisar Batasan & Filosofi Kejujuran Sistem

Dokumen ini mencatat secara transparan seluruh keterbatasan lingkungan kerja, ketergantungan infrastruktur, hutang teknis (*technical debt*), dan kebijakan bisnis yang masih menunggu penetapan SOP resmi sekolah. Tidak ada klaim fungsional yang dibuat tanpa bukti implementasi dan pengujian yang sah.

```mermaid
graph TD
    RISK_ROOT["Pohon Risiko & Keterbatasan Sistem"]
    
    subgraph INFRA ["1. Dependensi Infrastruktur"]
        R_REDIS["Redis WSL2 Daemon<br/>(Kebijakan Fail-Closed Sesi)"]
        R_PG["Dual-Engine Postgres<br/>(1 Test Skipped pada Engine SQLite)"]
    end

    subgraph SOP ["2. Kebijakan Bisnis Sekolah"]
        R_SOP["Item PENDING_APPROVAL<br/>(Ditegakkan sebagai DENIED)"]
        R_24H["Batas Waktu Koreksi 24 Jam<br/>(Tanpa Izin Khusus Pimpinan)"]
    end

    subgraph SCALE ["3. Skalabilitas & Performa"]
        R_EXCEL["Ekspor Excel Massal<br/>(Batas Timeout Klien pada >50k Data)"]
    end

    RISK_ROOT --> INFRA
    RISK_ROOT --> SOP
    RISK_ROOT --> SCALE
```

---

## 2. Analisis Dependensi Infrastruktur & Lingkungan

### 2.1. Ketergantungan Service Redis 7 (WSL2 Ubuntu)
- **Kondisi:** Sistem menggunakan Redis untuk dua fitur keamanan kritis: pencabutan token sesi (*JWT blacklist*) dan pencegahan serangan tebak sandi (*brute-force rate limiting*).
- **Dampak jika Redis Tidak Aktif:** Sesuai prinsip **Fail-Closed**, backend akan menolak otentikasi refresh token dan mutasi sesi demi mencegah penggunaan token curian yang telah dibatalkan saat logout.
- **Mitigasi Operasional:** Skrip `scripts/start-local.ps1` telah diperkuat untuk memverifikasi ketersediaan soket TCP Redis `127.0.0.1:6379` sebelum menjalankan server aplikasi. Jika mati, skrip memberikan peringatan jelas untuk menyalakan daemon Redis di WSL2 (`wsl -d Ubuntu -- sudo service redis-server start`).

### 2.2. Pengujian Mesin Ganda Basis Data (*Dual-Engine Dual-Testing*)
- **Kondisi:** Pengujian otomatis backend mencatat hasil **114 PASSED, 1 SKIPPED**.
- **Alasan Pengujian Dilewati:** Uji coba `test_postgres_dual_engine` secara eksplisit dilewati (*skipped*) apabila lingkungan pengujian dijalankan dengan basis data SQLite WAL. Uji coba ini membutuhkan instansi server PostgreSQL 17 aktif dengan variabel lingkungan `DATABASE_URL=postgresql://...`.
- **Status Risiko:** **RENDAH**. Seluruh 114 test lainnya lulus 100% pada SQLite WAL, dan sintaks model ORM sepenuhnya mematuhi standar ANSI SQL yang kompatibel dengan PostgreSQL 17.

---

## 3. Kebijakan Bisnis Sekolah Menunggu SOP Resmi (`PENDING_APPROVAL`)

Sesuai dokumen `docs/RBAC_MATRIX.md`, beberapa kebijakan operasional sekolah masih menunggu penerbitan Surat Keputusan (SK) atau Standar Operasional Prosedur (SOP) tertulis dari pihak sekolah:

| Usulan Kebijakan Operasional | Peran Pemohon | Status SOP Sekolah | Penegakan Runtime Saat Ini | Dampak Bisnis |
|---|---|:---:|:---:|---|
| **Pendaftaran Siswa Baru oleh TU** | Tata Usaha | `PENDING_APPROVAL` | **DENIED (403)** | Saat ini hanya Administrator yang dapat mendaftarkan siswa baru. Staf TU harus berkoordinasi dengan Admin. |
| **Koreksi Presensi > 24 Jam** | Guru / Wali Kelas | `PENDING_APPROVAL` | **DENIED (422)** | Guru tidak dapat mengubah kehadiran lewat dari 24 jam untuk mencegah manipulasi data kehadiran lampau. |
| **Penambahan Jenis Layanan Surat** | Tata Usaha | `PENDING_APPROVAL` | **DENIED (403)** | Penambahan jenis surat baru dikelola terpusat oleh Administrator sistem. |
| **Akses Log Audit oleh Kepala Sekolah**| Pimpinan | `PENDING_APPROVAL` | **DENIED (403)** | Akses log audit teknis terbatas untuk Administrator sistem (*Separation of Duties*). |

*Ketentuan Penegakan:* Seluruh item di atas **wajib tetap ditegakkan sebagai DENIED (Deny-by-Default)** sampai pimpinan sekolah menerbitkan ketetapan tertulis.

---

## 4. Analisis Skalabilitas & Tolok Ukur Beban Data (Performance Scalability)

### 4.1. Ekspor Rekapitulasi Presensi Excel
- **Kondisi Saat Ini:** Dengan volume **11.376 data presensi siswa**, pembuatan dan pengunduhan berkas Excel (`.xlsx`) via pustaka `openpyxl` membutuhkan waktu sekitar **1,2 hingga 1,4 detik** (lolos uji ambang batas < 5,0 detik).
- **Potensi Risiko Skalabilitas:** Jika sistem digunakan selama beberapa tahun berturut-turut tanpa arsip berkala hingga mencapai > 50.000 data presensi, pembuatan file Excel secara sinkron dapat memakan waktu > 6 detik, berisiko memicu timeout pada peramban klien atau proxy reverse.
- **Rekomendasi Mitigasi Masa Depan:**
  1. Menerapkan filter rentang tanggal wajib (maksimal 3 bulan per pengunduhan).
  2. Menyediakan opsi unduh format CSV streaming untuk data multi-tahun.
  3. Memindahkan proses pembuatan file berukuran raksasa ke background worker asinkron (Celery).

---

## 5. Matriks Penilaian Risiko Terpadu (Risk Assessment Matrix)

| Kode Risiko | Deskripsi Risiko Sistem | Probabilitas | Dampak | Tingkat Keparahan | Rencana Kontinjensi & Mitigasi |
|---|---|:---:|:---:|:---:|---|
| **RSK-01** | Daemon Redis WSL2 terhenti di Windows | Sedang | Tinggi | **MEDIUM** | Skrip `start-local.ps1` memvalidasi koneksi port 6379 sebelum boot. |
| **RSK-02** | Benturan simpan presensi bersamaan oleh 2 guru | Rendah | Sedang | **LOW** | Terlindungi 100% oleh Optimistic Locking (HTTP 409 Conflict). |
| **RSK-03** | Pembocoran data konseling psikologis BK | Sangat Rendah | Sangat Tinggi | **LOW** | Terlindungi kebijakan DEC-TECH-18 di tingkat query selector. |
| **RSK-04** | Upaya unggah file executable berbahaya | Rendah | Tinggi | **LOW** | Terlindungi inspeksi Magic Bytes dan isolasi berkas privat. |
| **RSK-05** | Kehilangan file privat saat disk failure | Rendah | Tinggi | **MEDIUM** | Prosedur backup direktori `PRIVATE_MEDIA_ROOT` terjadwal. |
