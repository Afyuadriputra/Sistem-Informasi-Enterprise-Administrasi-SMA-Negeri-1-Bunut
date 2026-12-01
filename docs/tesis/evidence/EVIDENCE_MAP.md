# PETA BUKTI KETERLACAKAN SISTEM (SYSTEM EVIDENCE MAP)

**Dokumen:** Pemetaan Bukti Teknis Implementasi Aktual terhadap Klaim Naskah Proposal Tesis  
**Lokasi Dokumen Proposal:** `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.docx`  
**Institusi:** Program Studi Magister Ilmu Komputer, Universitas Lancang Kuning  
**Tanggal:** 16 Februari 2026  

---

## 1. Bukti Arsitektur Backend & API

| No | Pernyataan Teknis pada Proposal | Bukti Repositori (File & Simbol) | Verifikasi Fungsional |
|---|---|---|---|
| 1 | Framework Modular Monolith Django 5.x & Django Ninja 1.3 | `backend/config/api.py`, `backend/requirements.txt` | NinjaAPI instance dengan prefix `/api/v1` |
| 2 | 49 Endpoint API Terstandarisasi OpenAPI 3.0 | `contracts/openapi.v1.yaml`, `backend/apps/*/api.py` | 49 operationId unik dengan validasi skema Pydantic v2 |
| 3 | Runner Server Granian High-Performance ASGI | `scripts/start-local.ps1`, `backend/config/asgi.py` | Granian worker melayani request asinkronus |
| 4 | Transaksi Atomik Presensi Massal | `backend/apps/attendance/services.py` (`bulk_create_with_history`) | `@transaction.atomic` menjamin integritas all-or-nothing |
| 5 | Evaluasi Ambang Batas Poin Kesiswaan | `backend/apps/student_affairs/services.py` | Evaluasi threshold poin $\ge 30$ menerbitkan record konseling |
| 6 | Siklus Persuratan & Disposisi Digital | `backend/apps/letters/services.py` | State machine DRAFT $\rightarrow$ SUBMITTED $\rightarrow$ APPROVED |
| 7 | Fail-Closed Security Policy pada Blacklist Redis | `backend/core/redis.py`, `backend/config/settings.py` | Menolak akses token jika koneksi Redis terputus |

---

## 2. Bukti Arsitektur Frontend & UI

| No | Pernyataan Teknis pada Proposal | Bukti Repositori (File & Simbol) | Verifikasi Fungsional |
|---|---|---|---|
| 1 | Single Page Application React 18 & TypeScript | `frontend/package.json`, `frontend/vite.config.ts` | React 18.3, TypeScript 5.5, Vite 5.4 |
| 2 | Atomic Design Pattern (Atoms, Molecules, Organisms) | `frontend/src/components/ui/`, `frontend/src/components/features/` | Hierarki komponen terstruktur tanpa duplikasi |
| 3 | 18 Screen Groups Melayani 6 Peran Pengguna | `frontend/src/pages/`, `frontend/src/routes/` | Rute terproteksi berdasarkan RBAC role pengguna |
| 4 | State Management & Cache TanStack Query v5 | `frontend/src/lib/api-client.ts`, `frontend/src/hooks/` | Query client cache data server dan invalidasi otomatis |
| 5 | Akses Terproteksi Dokumen Privat | `frontend/src/features/letters/`, `backend/core/storage.py` | Pengunduhan berkas melalui endpoint ber-token |

---

## 3. Bukti Basis Data Relasional PostgreSQL 17

| No | Pernyataan Teknis pada Proposal | Bukti Repositori (File & Simbol) | Verifikasi Fungsional |
|---|---|---|---|
| 1 | 18 Domain Tables Ternormalisasi 3NF | `contracts/database.dbml`, `backend/apps/*/models.py` | 18 model relasional dengan Foreign Key terikat |
| 2 | Single Source of Truth Siswa & Pegawai | `backend/apps/academic/models.py` (`Student`, `Teacher`) | Entitas presensi, kasus, surat merujuk FK yang sama |
| 3 | Optimistic Concurrency Control (Version Locking) | `backend/apps/common/models.py`, `contracts/database.dbml` | Kolom `version` mendeteksi konflik konkurensi (HTTP 409) |
| 4 | Audit Logging Transaksi Mutasi Data | `backend/apps/common/models.py` (`AuditLog`) | Riwayat pembuat, pengubah, dan waktu tersimpan permanen |

---

## 4. Bukti Hasil Pengujian Sistem (Automated Tests Baseline)

| Kategori Pengujian | Lingkup Pengujian | Jumlah Test Suite | Status Hasil Aktual |
|---|---|---|---|
| **Backend Unit & Integration Tests** | Django Ninja API, Services, Models | 115 Tests | **114 PASS, 1 SKIPPED** |
| **Frontend Unit & Component Tests** | Vitest UI Components, Hooks, State | 74 Tests | **74 PASS (100%)** |
| **End-to-End Browser Tests** | Playwright Chromium Workflows | 7 Tests | **7 PASS (100%)** |
| **Integration Quality Gates** | Full System Connectivity, Auth, Seed | 8 Gates | **8 PASS (100%)** |
| **N2N System Checks** | Multi-role workflow simulation | 20 Checks | **20 PASS (100%)** |

---

*Peta bukti ini mendokumentasikan keaslian teknis artefak yang menjadi objek kajian dalam naskah proposal tesis.*
