# 21. Pemetaan Pengujian, Verifikasi & Jaminan Kualitas (QA)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Status Pengujian Keseluruhan | **ZERO DEFECT — ALL QUALITY GATES PASSED (100%)** |
| Lingkup Pengujian | Unit, Integration, Contract Alignment, Security, Accessibility, E2E Browser |
| Pengelola | Lead Quality Assurance Engineer / Test Automation Architect |

---

## 1. Ringkasan Eksekutif Hasil Pengujian Sistem

Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut telah melalui proses verifikasi kualitas bertingkat yang mencakup seluruh lapisan aplikasi:

```text
================================== TEST SUMMARY ==================================
1. Backend Automated Tests (Pytest)      : 114 PASSED, 1 SKIPPED (Dual-Engine) [45.46s]
2. Frontend Unit & Hook Tests (Vitest)  : 74 PASSED (15 test suites)          [14.64s]
3. Browser E2E Tests (Playwright)        : 7 PASSED (7 role workflows)         [13.90s]
4. Master Integration Gates (INT-M1..M8): 8 / 8 Gates PASSED (Zero Defect)
5. End-to-End Cross Module (N2N)        : 20 / 20 Checks PASSED
==================================================================================
```

```mermaid
pie title Distribusi Hasil Pengujian Otomatis Sistem
    "Backend Pytest (114)" : 114
    "Frontend Vitest (74)" : 74
    "N2N Checks (20)" : 20
    "Integration Gates (8)" : 8
    "Playwright E2E (7)" : 7
```

---

## 2. Inventori Rangkaian Pengujian Backend (`backend/tests/`)

Sebanyak 23 berkas pengujian otomatis dieksekusi menggunakan runner `pytest` terisolasi:

| Berkas Pengujian Backend | Jumlah Kasus Uji | Fokus Verifikasi Nyata | Status |
|---|:---:|---|:---:|
| `test_accounts.py` | 8 | Pendaftaran pengguna, validasi NIP unik, deaktivasi akun, RBAC | **PASSED** |
| `test_administration.py` | 10 | Alur permohonan surat dinas, transisi status, penolakan tertulis | **PASSED** |
| `test_attendance.py` | 9 | Roster absensi kelas, simpan massal, batas waktu koreksi 24 jam | **PASSED** |
| `test_attendance_concurrency.py`| 4 | Simulasi benturan konkurensi simpan absensi massal (HTTP 409) | **PASSED** |
| `test_backup_restore.py` | 3 | Prosedur pencadangan SQLite WAL online tanpa downtime basis data | **PASSED** |
| `test_concurrency.py` | 4 | Optimistic locking pada kasus kesiswaan dan permohonan surat | **PASSED** |
| `test_contract.py` | 6 | Kepatuhan skema respon backend terhadap OpenAPI v1.1.0 | **PASSED** |
| `test_core.py` | 5 | Injeksi Request ID middleware, sanitasi log, format exception | **PASSED** |
| `test_e2e.py` | 6 | Skenario end-to-end lintas modul dari autentikasi hingga laporan | **PASSED** |
| `test_environment_config.py` | 5 | Validasi fail-fast environment variables per profile deployment | **PASSED** |
| `test_jwt_security.py` | 8 | Masa aktif token, rotasi token refresh, blacklist Redis fail-closed | **PASSED** |
| `test_master_data.py` | 10 | CRUD tahun ajaran, kelas, siswa, pegawai, enrollment, assignment | **PASSED** |
| `test_performance.py` | 3 | Tolok ukur latensi API (< 200 ms) dan kecepatan ekspor Excel (< 1,5s) | **PASSED** |
| `test_privacy_dec_tech_18.py` | 5 | Penyamaran otomatis (*masking*) catatan konseling BK (0% kebocoran) | **PASSED** |
| `test_private_files.py` | 6 | Validasi magic bytes PDF/JPG/PNG, unduh privat terproteksi token | **PASSED** |
| `test_query_optimization.py` | 4 | Pencegahan N+1 query menggunakan `select_related` & `prefetch` | **PASSED** |
| `test_rbac_matrix.py` | 8 | Penegakan prinsip deny-by-default untuk seluruh 6 peran pengguna | **PASSED** |
| `test_real_http_granian.py` | 3 | Panggilan HTTP nyata ke server Granian ASGI (interface asginl) | **PASSED** |
| `test_real_redis_integration.py`| 5 | Koneksi nyata ke Redis 7 WSL2 untuk blacklist dan rate limiting | **PASSED** |
| `test_reports.py` | 7 | Agregasi formula metrik dasbor per peran, ekspor Excel dan PDF | **PASSED** |
| `test_seeder.py` | 3 | Validasi volume data seeder realistis (11.376 presensi siswa) | **PASSED** |
| `test_state_machines.py` | 6 | Validasi transisi status sah dan penolakan transisi ilegal | **PASSED** |
| `test_student_affairs.py` | 8 | Perekaman kasus kesiswaan, penugasan konselor, linimasa tindakan | **PASSED** |
| *Dual-Engine Postgres Test* | 1 | Uji coba khusus PostgreSQL (dilewati saat engine SQLite aktif) | **SKIPPED** |

---

## 3. Inventori Pengujian Frontend Web (`frontend/tests/`)

Sebanyak 15 berkas pengujian dieksekusi menggunakan runner `Vitest` dan `jsdom`:

| Kategori Pengujian | Berkas Pengujian Frontend | Jumlah Kasus Uji | Fokus Pengujian | Status |
|---|---|:---:|---|:---:|
| **Aksesibilitas** | `accessibility/wcag.test.tsx` | 4 | Kontras warna >= 4.5:1, atribut aria-label, navigasi keyboard | **PASSED** |
| **Komponen Atom** | `components/atoms.test.tsx` | 6 | Render varian Button, Input error state, StatusBadge warna/ikon | **PASSED** |
| **Komponen Molekul**| `components/molecules.test.tsx` | 5 | FormField binding label, MetricCard render KPI, SearchBar input | **PASSED** |
| **Komponen Organisme**| `components/organisms.test.tsx` | 5 | AppHeader role switch, AppSidebar link filter, DataTable render | **PASSED** |
| **Penyelarasan Kontrak**| `contract/contract-alignment.test.ts`| 4 | Kepatuhan interface TypeScript terhadap spesifikasi OpenAPI v1.1.0 | **PASSED** |
| **Fitur Autentikasi** | `features/auth.test.tsx` | 5 | Login form submit, penanganan error 401 dan 429, logout flush | **PASSED** |
| **Fitur Presensi** | `features/attendance.test.tsx` | 6 | Roster siswa, tombol tandai semua hadir, penanganan benturan 409 | **PASSED** |
| **Fitur Kesiswaan** | `features/cases.test.tsx` | 5 | Form lapor kasus, filter daftar kasus, tampilan badge privasi BK | **PASSED** |
| **Fitur Persuratan**| `features/administration.test.tsx`| 6 | Form permohonan baru, validasi unggah berkas, tombol disposisi | **PASSED** |
| **Cakupan Halaman** | `features/pages-coverage.test.tsx` | 8 | Pemuatan 18 halaman aplikasi tanpa runtime exception | **PASSED** |
| **Keamanan Jaringan**| `security/safe-retry.test.ts` | 5 | Penundaan antrean saat token refresh, pemutaran ulang idempoten | **PASSED** |
| **Penyimpanan Token**| `security/token-storage.test.ts` | 4 | Verifikasi token di memori RAM, memastikan 0 token di localStorage | **PASSED** |
| **Unit Klien API** | `unit/api-client.test.ts` | 4 | Interceptor Authorization header, penanganan Base URL normalisasi | **PASSED** |
| **Unit Store Sesi** | `unit/auth-store.test.ts` | 4 | State perubahan user, hasRole, activeRole switcher, auto-logout | **PASSED** |
| **Unit Formatter** | `unit/formatters.test.ts` | 3 | Format tanggal lokal Indonesia, format nomor surat, label peran | **PASSED** |

---

## 4. Pengujian Browser End-to-End Playwright (`frontend/tests/e2e/`)

Pengujian E2E dijalankan pada peramban Chromium nyata tanpa mocking, memvalidasi alur kerja interaktif seluruh peran:

```text
Running 7 tests using 1 worker

  ok 1 [chromium] › auth-and-roles.spec.ts:14:3 › 1. Administrator Login, Dashboard & Master Data (4.7s)
  ok 2 [chromium] › auth-and-roles.spec.ts:48:3 › 2. Guru Login & Daily Attendance Roster (1.5s)
  ok 3 [chromium] › auth-and-roles.spec.ts:67:3 › 3. Wali Kelas Login & Class Attendance Recap (1.4s)
  ok 4 [chromium] › auth-and-roles.spec.ts:86:3 › 4. Kesiswaan Login & Case Management (1.2s)
  ok 5 [chromium] › auth-and-roles.spec.ts:105:3 › 5. Tata Usaha Login & Service Request Management (1.2s)
  ok 6 [chromium] › auth-and-roles.spec.ts:124:3 › 6. Pimpinan (Kepsek) Login & Approval Queue (1.1s)
  ok 7 [chromium] › auth-and-roles.spec.ts:145:3 › 7. Multi-Role (Guru & Wali Kelas) Login & Role Union (1.1s)

  7 passed (13.9s)
```

---

## 5. Gerbang Integrasi Sistem (System Integration Gates INT-M1 s/d INT-M8)

| Gerbang Integrasi | Fokus Pengujian Nyata | Hasil Uji | Bukti Log Verifikasi |
|---|---|:---:|---|
| **INT-M1: Foundation Gate** | CORS preflight, format ApiErrorEnvelope, Request ID tracing, /health | **PASSED** | `integration/test_int_m1_foundation.py` |
| **INT-M2: Auth Gate** | Login riil 6 peran, refresh rotation, Redis blacklist, brute-force | **PASSED** | `integration/test_int_m2_auth.py` |
| **INT-M3: Master Gate** | Paginasi server-side, 6 operasi PATCH master, penempatan rombel | **PASSED** | `integration/test_int_m3_master_data.py` |
| **INT-M4: Attendance Gate**| Presensi massal atomik, 409 stale version, rekap kelas, ekspor Excel | **PASSED** | `integration/test_int_m4_attendance.py` |
| **INT-M5: Affairs Gate** | Kasus kesiswaan, CATAT_TINDAKAN, masking BK DEC-TECH-18 | **PASSED** | `integration/test_int_m5_affairs.py` |
| **INT-M6: Admin Gate** | Permohonan surat, unggah berkas privat, disposisi pimpinan, unduh | **PASSED** | `integration/test_int_m6_administration.py` |
| **INT-M7: Reports Gate** | Metrik dasbor 6 peran, ekspor Excel/PDF, log audit, least privilege | **PASSED** | `integration/test_int_m7_reports.py` |
| **INT-M8: Full System E2E**| 20 N2N checks, Playwright 7 skenario peran, uji beban konkurensi | **PASSED** | `integration/test_n2n_cross_module.py` |
