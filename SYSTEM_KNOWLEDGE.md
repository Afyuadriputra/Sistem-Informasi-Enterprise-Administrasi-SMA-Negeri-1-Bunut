# Master System Knowledge Base

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Basis Pengetahuan | **v1.0.0** |
| Tanggal Kompilasi | 16 November 2026 |
| Arsitektur Sistem | **Modular Monolith Django Ninja + React TypeScript Atomic Design SPA** |
| Basis Data | **SQLite WAL (Dev/Test) & PostgreSQL 17 (Production Ready)** |
| Kontrak API | **OpenAPI v1.1.0 (49 Operasi Kontrak, 55 Endpoint Backend)** |
| Skema Basis Data | **DBML v1.0.0 (18 Tabel Basis Data)** |
| Status Integrasi | **READY — LOCAL_STARTUP_VERIFIED_AND_DATA_PRESERVED** |

---

## 1. Ikhtisar & Pintu Masuk Pengetahuan Sistem

Selamat datang di **Master System Knowledge Base** Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut. Dokumen ini adalah gerbang utama (*single entry point*) menuju seluruh dokumentasi arsitektur, proses bisnis, modul backend, komponen frontend, kontrak API, skema basis data, dan tata kelola keamanan sistem.

Basis pengetahuan ini dirancang untuk dapat dipahami, ditelusuri, dan diverifikasi secara langsung oleh:
1. **Developer Baru:** Memahami arsitektur dan memulai pengembangan dalam hitungan menit tanpa tersesat.
2. **AI Coding Agent:** Memahami batasan file, aturan kepemilikan, alur eksekusi, serta cara memverifikasi kode secara aman.
3. **System Analyst & Software Architect:** Menilai keselarasan arsitektur terhadap spesifikasi DSRM, PRD, BSD, dan DBD.
4. **Administrator & Pengguna:** Memahami operasional harian, tata kelola akun, dan navigasi peran.
5. **Tim Quality Assurance & Maintenance:** Memahami cakupan pengujian, matriks keterlacakan, dan analisis dampak perubahan (*blast radius*).

---

## 2. Struktur Repositori Dokumentasi (`docs/system-knowledge/`)

Seluruh dokumen teknis terperinci tersimpan secara modular pada direktori [docs/system-knowledge/](docs/system-knowledge/00_DOCUMENTATION_INDEX.md):

```text
PROJECT ROOT/
│
├── SYSTEM_KNOWLEDGE.md                          <- [Pintu Masuk Utama]
│
├── docs/
│   └── system-knowledge/
│       ├── 00_DOCUMENTATION_INDEX.md            <- Indeks Direktori & Urutan Baca
│       ├── 01_SYSTEM_OVERVIEW.md                <- Gambaran Umum & Lingkup Sistem
│       ├── 02_REPOSITORY_STRUCTURE.md           <- Struktur Repositori & Kepemilikan File
│       ├── 03_SYSTEM_ARCHITECTURE.md            <- Arsitektur Modular Monolith & Infrastruktur
│       ├── 04_BUSINESS_PROCESS_WORKFLOW.md      <- Alur Proses Bisnis & Diagram Sekuensial
│       ├── 05_ROLE_AND_PERMISSION_MATRIX.md     <- Matriks RBAC & Resolusi Multi-Peran
│       ├── 06_USER_JOURNEY_AND_USER_GUIDE.md    <- Panduan Peran & Perjalanan Pengguna
│       ├── 07_BACKEND_ARCHITECTURE.md           <- Arsitektur Django Ninja & Layering
│       ├── 08_BACKEND_REQUEST_LIFECYCLE.md      <- Siklus Hidup Permintaan HTTP Backend
│       ├── 09_DATABASE_ARCHITECTURE.md          <- Skema Relasional, ERD & Integritas Data
│       ├── 10_DATA_DICTIONARY.md                <- Kamus Data 18 Tabel & 7 Enum
│       ├── 11_API_CONTRACT_CATALOG.md           <- Katalog Lengkap 55 Endpoint & Skema
│       ├── 12_FRONTEND_ARCHITECTURE.md          <- Arsitektur React, Vite & Atomic Design
│       ├── 13_FRONTEND_PAGE_INVENTORY.md        <- Inventori 18 Halaman Aplikasi Web
│       ├── 14_FRONTEND_COMPONENT_INVENTORY.md   <- Inventori Komponen UI (Atoms-Templates)
│       ├── 15_END_TO_END_SYSTEM_WORKFLOW.md     <- Penelusuran Alur Kerja Bisnis End-to-End
│       ├── 16_FEATURE_TRACEABILITY_MATRIX.md    <- Matriks Keterlacakan Fitur Lengkap
│       ├── 17_ENTITY_STATE_MACHINES.md          <- Mesin Status Kasus & Persuratan
│       ├── 18_DASHBOARD_DATA_MAPPING.md         <- Pemetaan Metrik & Formula Dashboard
│       ├── 19_AUTHENTICATION_AND_SECURITY.md    <- Keamanan, JWT, Argon2, Redis & Privasi
│       ├── 20_DEPENDENCY_AND_IMPACT_MAP.md      <- Analisis Dampak & Blast Radius
│       ├── 21_TESTING_AND_VERIFICATION.md       <- Pemetaan Pengujian (Pytest, Vitest, E2E)
│       ├── 22_CONTRACT_ALIGNMENT_AUDIT.md       <- Audit Keselarasan Kontrak Tiga Arah
│       ├── 23_KNOWN_GAPS_AND_RISKS.md           <- Kesenjangan & Mitigasi Risiko Sistem
│       ├── 24_DEVELOPER_ONBOARDING_GUIDE.md     <- Panduan Penyiapan Developer Baru
│       ├── 25_AI_AGENT_PROJECT_HANDOFF.md       <- Panduan Khusus AI Coding Agent
│       ├── 26_DOCUMENTATION_MAINTENANCE.md      <- Protokol Pemeliharaan Dokumentasi
│       └── 27_FINAL_KNOWLEDGE_AUDIT_REPORT.md   <- Laporan Audit Kelengkapan Pengetahuan
│
├── backend/                                     <- Django Ninja Backend
├── contracts/                                   <- OpenAPI Spec & DBML Schema
├── frontend/                                    <- React TypeScript Vite Frontend
├── .codegraph/                                  <- Indeks CodeGraph MCP
└── .trail/                                      <- Memori Pengetahuan Trail-Code
```

---

## 3. Ringkasan Eksekutif Sistem

### 3.1. Identitas Proyek
- **Nama Sistem:** Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut
- **Institusi Sasaran:** SMA Negeri 1 Bunut, Kabupaten Pelalawan, Riau
- **Tujuan Pengembangan:** Mengotomatiskan dan mengintegrasikan administrasi akademik sekolah, meliputi pencatatan absensi harian kelas berkecepatan tinggi, penanganan kasus kesiswaan dan konseling BK terproteksi privasi, serta penerbitan surat dinas tata usaha dengan alur persetujuan pimpinan berjenjang.

### 3.2. Pilar Teknologi
- **Backend:** Python 3.12, Django 5.x, Django Ninja 1.3, Pydantic v2, Django Ninja Extra & JWT, Argon2 password hasher, Django Simple History.
- **Frontend:** React 18, TypeScript 5.x, Vite 5.x, Tailwind CSS, Radix UI primitives, Lucide React, Zustand (Auth Store), TanStack Query v5, Axios (Memory-Only Token Interceptor).
- **Runtime & Infrastruktur:** Granian ASGI HTTP Runner, Redis 7 (WSL2 Ubuntu) untuk token blacklist dan rate limiting fail-closed, SQLite WAL untuk dev/test berkecepatan tinggi, PostgreSQL 17 untuk lingkungan produksi.

---

## 4. Panduan Urutan Membaca (Reading Order)

### Untuk Pengembang Manusia Baru:
1. Mulai dari [01_SYSTEM_OVERVIEW.md](docs/system-knowledge/01_SYSTEM_OVERVIEW.md) untuk memahami konteks sekolah dan tujuan sistem.
2. Lanjutkan ke [24_DEVELOPER_ONBOARDING_GUIDE.md](docs/system-knowledge/24_DEVELOPER_ONBOARDING_GUIDE.md) untuk menjalankan aplikasi secara lokal dalam 5 langkah mudah.
3. Pelajari [03_SYSTEM_ARCHITECTURE.md](docs/system-knowledge/03_SYSTEM_ARCHITECTURE.md) dan [08_BACKEND_REQUEST_LIFECYCLE.md](docs/system-knowledge/08_BACKEND_REQUEST_LIFECYCLE.md).

### Untuk AI Coding Agent:
1. Wajib membaca [AGENTS.md](AGENTS.md) terlebih dahulu untuk batasan kewenangan file (*file ownership boundaries*).
2. Baca [25_AI_AGENT_PROJECT_HANDOFF.md](docs/system-knowledge/25_AI_AGENT_PROJECT_HANDOFF.md) untuk protokol kerja sesi AI.
3. Gunakan [20_DEPENDENCY_AND_IMPACT_MAP.md](docs/system-knowledge/20_DEPENDENCY_AND_IMPACT_MAP.md) sebelum memodifikasi kode guna menganalisis *blast radius*.
4. Gunakan tool MCP `codegraph_explore` untuk navigasi simbol dan pembacaan kode tanpa menebak.

---

## 5. Status Verifikasi Sistem

Berdasarkan audit komprehensif pada 16 November 2026:
- **Pengujian Backend:** 114 PASSED, 1 SKIPPED (Dual-Engine PostgreSQL) dari 115 tests.
- **Pengujian Frontend:** 74 PASSED (15 test suites Vitest).
- **Pengujian Browser E2E:** 7 PASSED (7 skenario peran Playwright Chromium).
- **Gerbang Integrasi:** 8 dari 8 gerbang integrasi (`INT-M1` s/d `INT-M8`) dan 20 N2N checks 100% PASSED.
- **Data Tersimpan Aman:** 533 siswa, 50 pegawai, 45 pengguna, 11.376 data presensi siswa, 74 kasus kesiswaan, 170 permohonan surat, dan 130 dokumen arsip fisik.
