# 02. Struktur Repositori & Batas Kepemilikan Berkas

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Acuan Kebijakan | Root `AGENTS.md` (Tata Kelola Multi-Agent & File Ownership) |
| Pengelola | Coordinator / System Architect |

---

## 1. Peta Dekomposisi Repositori Tingkat Tinggi

Repositori proyek diorganisasikan dengan prinsip pemisahan tanggung jawab yang ketat (*strict separation of concerns*) antara kontrak API, backend modular monolith, frontend SPA, konfigurasi orkestrasi, dan basis pengetahuan sistem:

```text
D:\Kuliah\joki\radit\PROJEK istri bg givo\
│
├── SYSTEM_KNOWLEDGE.md                 <- Pintu gerbang utama seluruh dokumentasi sistem
├── AGENTS.md                           <- Master aturan AI multi-agent & batas kepemilikan
├── README.md                           <- Ringkasan proyek & panduan pengembang kilat
├── .gitignore                          <- Pengecualian berkas git & proteksi secrets
├── skills-lock.json                    <- Dependensi agentic skills
│
├── backend/                            <- Proyek backend Django Ninja & Python
│   ├── config/                         <- Konfigurasi inti Django (settings, env, api, urls)
│   ├── apps/                           <- 7 modul modular monolith
│   ├── tests/                          <- 23 berkas pengujian backend Pytest
│   ├── private_media/                  <- Direktori fisik penyimpanan dokumen privat (git-ignored)
│   ├── .env                            <- Environment file lokal (git-ignored)
│   ├── .env.example                    <- Templat konfigurasi environment aman
│   ├── manage.py                       <- CLI entry point Django
│   └── requirements.txt                <- Dependensi pustaka Python
│
├── frontend/                           <- Proyek frontend React TypeScript Vite
│   ├── src/                            <- Kode sumber UI (Atomic Design, Pages, Stores)
│   ├── tests/                          <- Vitest & Playwright E2E browser tests
│   ├── evidence/                       <- Tangkapan layar hasil pengujian visual E2E
│   ├── package.json                    <- Dependensi npm & skrip pengujian
│   ├── vite.config.ts                  <- Konfigurasi Vite & proxy backend lokal
│   ├── tailwind.config.js              <- Token warna Institusional Navy & Teal
│   └── tsconfig.json                   <- Konfigurasi tipe TypeScript strict
│
├── contracts/                          <- Sumber kebenaran kontrak API & skema basis data
│   ├── openapi.v1.yaml                 <- Kontrak OpenAPI v1.1.0 resmi (49 operasi)
│   ├── database.dbml                   <- Skema DBML v1.0.0 resmi (18 tabel)
│   └── README.md                       <- Panduan tata kelola kontrak
│
├── coordination/                       <- Status pelacakan multi-agent & handoff
│   ├── PROJECT_STATUS.md               <- Status master milestone proyek
│   ├── INTEGRATION_STATUS.md           <- Status gerbang integrasi (INT-M1 s/d INT-M8)
│   ├── BACKEND_STATUS.md               <- Catatan kerja Backend Agent
│   ├── FRONTEND_STATUS.md              <- Catatan kerja Frontend Agent
│   ├── DESIGN_STATUS.md                <- Catatan kerja UI/UX Design Agent
│   └── CONTRACT_CHANGE_REQUESTS.md     <- Log permohonan perubahan kontrak resmi
│
├── docs/                               <- Dokumentasi spesifikasi arsitektur & panduan
│   ├── system-knowledge/               <- Master basis pengetahuan 28 dokumen
│   ├── guide/                          <- Panduan teknis, pengguna, & akun lokal
│   ├── execution/                      <- Rencana eksekusi historis per milestone
│   └── (PRD, BSD, DBD, TRD, AFD, UID, RBAC_MATRIX, DECISION_LOG).md
│
├── scripts/                            <- Skrip otomatisasi & runner server lokal
│   └── start-local.ps1                 <- Skrip startup Granian & Vite dengan healthcheck
│
├── .codegraph/                         <- Basis data indeks AST & ketergantungan simbol CodeGraph
└── .trail/                             <- Indeks pemetaan repo & catatan pembelajaran Trail-Code
```

---

## 2. Rincian Direktori Backend (`backend/`)

Backend menggunakan arsitektur **Modular Monolith Django Ninja** dengan pemisahan tanggung jawab yang jelas per modul bisnis:

```mermaid
graph TD
    CONFIG["backend/config/"] --> APPS["backend/apps/"]
    
    subgraph MODUL_BACKEND ["7 Aplikasi Domain Bisnis"]
        CORE["core/<br/>Middleware, Exceptions, Security, Seeder"]
        ACC["accounts/<br/>Users, Roles, UserRole, ActivityLog"]
        MST["master_data/<br/>AcademicYear, Class, Student, Employee, Enrollments"]
        ATT["attendance/<br/>Attendance, HistoricalAttendance, Bulk Service"]
        SA["student_affairs/<br/>StudentCase, CaseEvent, Masking BK"]
        ADM["administration/<br/>ServiceType, ServiceRequest, ServiceEvent, Document"]
        REP["reports/<br/>Dashboard Metrics, Audit Logs, Export Excel/PDF"]
    end
    
    APPS --> CORE
    APPS --> ACC
    APPS --> MST
    APPS --> ATT
    APPS --> SA
    APPS --> ADM
    APPS --> REP
```

### 2.1. Berkas Konfigurasi Inti (`backend/config/`)
- `settings.py`: Konfigurasi terpusat Django 5.x. Membaca variabel lingkungan via `config.env`, memvalidasi prasyarat (*fail-fast validation*), mengatur basis data (SQLite WAL atau PostgreSQL 17), hash sandi Argon2, JWT, CORS, dan caching Redis.
- `env.py`: Modul pemuat konfigurasi lingkungan (`load_environment` dan `validate_environment`). Mencegah penggunaan rahasia default di lingkungan non-pengembangan.
- `api.py`: Instansiasi kelas `NinjaAPI` v1.1.0, penanganan error terpusat (`AppException`, `NinjaValidationError`, `HttpError`, `OperationalError`), endpoint `/health`, dan pendaftaran 8 sub-router modular.
- `urls.py`: Pintu masuk URL Django root. Memetakan `/admin/` ke Django Admin dan `/api/` ke Django Ninja API.
- `asgi.py` & `wsgi.py`: Konfigurasi server ASGI/WSGI standar untuk eksekusi server produksi maupun Granian.

### 2.2. Pembagian Lapisan pada Setiap Aplikasi (`apps/<module>/`)
Setiap modul di bawah `backend/apps/` mengikuti konvensi internal yang konsisten:
1. `models.py`: Deklarasi entitas ORM Django, relasi foreign key, constraint, indeks, dan kolom kontrol versi (*optimistic locking*).
2. `schemas.py`: Deklarasi skema Pydantic v2 untuk serialisasi input (*Request*) dan output (*Response*), selaras 100% dengan OpenAPI.
3. `services.py`: Lapisan logika bisnis murni (*pure business logic*), mutasi transaksi atomik basis data (`@transaction.atomic`), pencatatan event riwayat, dan penegakan validasi transisi status.
4. `selectors.py`: Lapisan kueri data baca murni (*pure read queries*), filter dinamis, agregasi metrik, dan optimasi kueri ORM (`select_related`, `prefetch_related`).
5. `api.py`: Deklarasi sub-router Ninja (`Router()`), pengikatan path HTTP, validasi otorisasi peran via `require_roles`, pemanggilan selector/service, dan pengembalian respon HTTP beramplop standar.

---

## 3. Rincian Direktori Frontend (`frontend/`)

Frontend dibangun menggunakan arsitektur **Atomic Design** yang terstruktur pada [frontend/src/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/):

```text
frontend/src/
├── components/
│   ├── atoms/                  <- Elemen UI paling dasar (Button, Input, Label, StatusBadge, Spinner)
│   ├── molecules/              <- Gabungan atom (FormField, MetricCard, PaginationControl, SearchBar)
│   ├── organisms/              <- Blok antarmuka fungsional (AppHeader, AppSidebar, DataTable, ConfirmDialog)
│   ├── templates/              <- Kerangka tata letak halaman (AppLayout, AuthLayout)
│   └── ProtectedRoute.tsx      <- Komponen pelindung rute berbasis autentikasi & peran
│
├── pages/                      <- 18 kelompok layar aplikasi berdasarkan alur pengguna
│   ├── auth/                   <- Layar masuk sistem (LoginPage)
│   ├── dashboard/              <- Dasbor dinamis adaptif 6 peran (DashboardPage)
│   ├── profile/                <- Layar ringkasan identitas pengguna (ProfilePage)
│   ├── accounts/               <- Pengelolaan akun & hak akses (AccountManagementPage)
│   ├── students/               <- Daftar siswa & penempatan (StudentListPage)
│   ├── academic/               <- Pengelolaan tahun ajaran & rombel (AcademicMasterPage)
│   ├── assignments/            <- Penugasan mengajar & wali kelas (AssignmentsPage)
│   ├── attendance/             <- Input presensi massal & rekapitulasi (RecordAttendancePage, AttendanceRecapPage)
│   ├── cases/                  <- Daftar kasus & detail penanganan BK (CaseListPage, CaseDetailPage)
│   ├── administration/         <- Permohonan surat, buat permohonan, detail, arsip dokumen, & antrean disposisi
│   ├── reports/                <- Unduh laporan resmi Excel dan PDF (ReportsPage)
│   ├── audit/                  <- Log aktivitas sistem bagi administrator (AuditLogsPage)
│   └── error/                  <- Layar penanganan rute tidak ditemukan (NotFoundPage)
│
├── lib/
│   ├── api-client.ts           <- Instansi Axios dengan memory-token interceptor & retry antrean refresh
│   ├── formatters.ts           <- Format mata uang, tanggal lokal Indonesia, dan status badge
│   └── utils.ts                <- Helper penggabungan kelas Tailwind (cn)
│
├── stores/
│   └── auth-store.ts           <- Zustand store autentikasi, profil pengguna aktif, & peran berjalan
│
└── types/
    └── api.generated.ts        <- Tipe TypeScript yang digenerasi otomatis dari OpenAPI v1.1.0
```

---

## 4. Batas Kepemilikan Berkas Multi-Agent (File Ownership Rules)

Untuk menjamin tidak terjadinya konflik penulisan (*merge conflicts*) atau regresi fungsional antar-agent pada pengembangan paralel berbasis kontrak, diterapkan batas kepemilikan file mutlak sesuai Bab 3 root `AGENTS.md`:

| Peran Agent | Tanggung Jawab Utama | Cakupan Boleh Ditulis (*Writable*) | Cakupan Hanya Baca (*Read-Only*) |
|---|---|---|---|
| **UI/UX Design Agent** | Visual wireframe, komponen UI, audit WCAG di Pencil MCP | `design/**`, `coordination/DESIGN_STATUS.md` | `docs/**`, `contracts/**`, `backend/**`, `frontend/**` |
| **Backend Agent** | Django Ninja, Models, Migrations, Services, Selectors, Redis, Pytest | `backend/**`, `coordination/BACKEND_STATUS.md` | `frontend/**`, `design/**`, `contracts/**`, `docs/**` |
| **Frontend Agent** | React Vite, TypeScript, Tailwind, Zustand, TanStack Query, Vitest | `frontend/**`, `coordination/FRONTEND_STATUS.md` | `backend/**`, `design/**`, `contracts/**`, `docs/**` |
| **Coordinator / Integration Agent** | Penyelarasan kontrak, gerbang integrasi, E2E test, dokumentasi terpusat | `contracts/**`, `coordination/*`, `docs/system-knowledge/**`, root `SYSTEM_KNOWLEDGE.md`, `integration/**` | Seluruh repositori (dengan izin analitis penuh) |

### Aturan Ketat Isolasi Berkas:
1. Backend Agent **DILARANG KERAS** mengubah berkas apa pun di dalam `frontend/**` atau `design/**`.
2. Frontend Agent **DILARANG KERAS** mengubah berkas apa pun di dalam `backend/**` atau `design/**`.
3. Design Agent **DILARANG KERAS** menyentuh logika kode aplikasi di `backend/**` atau `frontend/**`.
4. Berkas desain `.pen` (`design/master-canvas.pen`) adalah berkas terenkripsi milik Pencil MCP yang dikelola secara eksklusif menggunakan tool Pencil MCP, dan tidak boleh diedit secara manual sebagai berkas teks.
5. Perubahan kontrak (`contracts/openapi.v1.yaml` atau `contracts/database.dbml`) hanya boleh dilakukan melalui mekanisme resmi *Contract Change Request* (CCR) yang disetujui oleh Coordinator / Integration Agent.
