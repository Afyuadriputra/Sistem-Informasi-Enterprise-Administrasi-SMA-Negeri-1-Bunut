# M2 — SYSTEM GROUNDING REPORT

**Proyek:** Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut  
**Basis Verifikasi:** Source code `backend/`, `frontend/`, `contracts/`, `docs/system-knowledge/`, Trail MCP, CodeGraph MCP  
**Status:** `SYSTEM_GROUNDING_PASS`

---

## 1. Business Architecture
- **Tujuan Sistem:** Mengintegrasikan tata kelola administrasi sekolah lintas unit (Kurikulum/Guru, Wali Kelas, Kesiswaan/BK, Tata Usaha, Pimpinan, dan Administrator TI) dalam satu platform terpadu.
- **6 Aktor/Peran Resmi:** `Administrator`, `Guru`, `Wali Kelas`, `Kesiswaan`, `Tata Usaha`, `Pimpinan`.
- **Proses Bisnis Utama:** Manajemen Akun & Otorisasi Multi-Role (Additive Union), Pengelolaan Master Akademik (Tahun Ajaran, Rombel, Siswa, Pegawai, Enrollment, Penugasan), Presensi Harian Massal & Rekapitulasi, Penanganan Kasus Kesiswaan & Konseling Terproteksi (DEC-TECH-18), Layanan Persuratan & Disposisi Pimpinan, serta Pelaporan Terpadu & Audit Trail.

## 2. Data Architecture
- **Total Entitas Relasional:** **18 tabel** pada `contracts/database.dbml` dan Django ORM (`users`, `roles`, `user_roles`, `activity_logs`, `employees`, `academic_years`, `school_classes`, `students`, `enrollments`, `class_assignments`, `attendances`, `historical_attendances`, `student_cases`, `case_events`, `service_types`, `service_requests`, `service_events`, `documents`).
- **Integritas & Konkurensi:** Foreign keys aktif (`PRAGMA foreign_keys = ON` pada SQLite WAL; ACID penuh pada PostgreSQL 17), `version` integer untuk Optimistic Locking (`HTTP 409 Conflict`), dan audit trail otomatis via `django-simple-history` (`historical_attendances`) serta `activity_logs`.
- **Penyimpanan Privat:** Lampiran surat disimpan di luar web root (`PRIVATE_MEDIA_ROOT`) dengan `storage_key` UUID dan validasi magic bytes.

## 3. Application Architecture
- **Backend:** Modular Monolith dengan 7 app Django (`core`, `accounts`, `master_data`, `attendance`, `student_affairs`, `administration`, `reports`) + Django Ninja 1.3 (`49` operasi API pada `contracts/openapi.v1.yaml`). Pola pemisahan `api.py` (router), `schemas.py` (Pydantic v2), `services.py` (write/business logic), `selectors.py` (read/object-level authorization).
- **Frontend:** Single Page Application (SPA) React 18 + TypeScript 5.x + Vite 5.4.14 dengan struktur Atomic Design (`atoms`, `molecules`, `organisms`, `templates`, `pages` — 19 halaman), TanStack React Query v5, Zustand (auth store *memory-only*, 0 token di `localStorage`), Tailwind CSS + Radix UI.
- **Keamanan:** JWT (`ninja_jwt`) dengan rotasi refresh token, Argon2 password hashing, Redis fail-closed token blacklist & login rate limiter (`LoginRateLimiter`), deny-by-default RBAC (`require_roles`).

## 4. Technology Architecture
- **Runtime:** Python 3.12, Granian 2.8.8 ASGI (`asginl`), Node 24 / Vite.
- **Database:** PostgreSQL 17 (target produksi & integrasi) dan SQLite 3 WAL (pengembangan lokal).
- **Cache/Session Security:** Redis 7 (WSL2 Ubuntu).
- **Testing Infrastructure:** Pytest (`backend/tests/`), Vitest (`frontend/tests/`), Playwright (`frontend/tests/e2e/`).

## 5. Ringkasan Status Implementasi
Seluruh 7 modul backend dan 19 halaman frontend berstatus **`IMPLEMENTED_AND_VERIFIED`** di tingkat pengujian teknis (unit, integrasi, kontrak OpenAPI, dan E2E browser). Kebijakan yang masih menunggu SOP resmi sekolah (`PENDING_APPROVAL` seperti pendaftaran siswa oleh TU atau koreksi absen >24 jam) tetap ditegakkan sebagai `DENIED` (HTTP 403/422) secara *deny-by-default*.
