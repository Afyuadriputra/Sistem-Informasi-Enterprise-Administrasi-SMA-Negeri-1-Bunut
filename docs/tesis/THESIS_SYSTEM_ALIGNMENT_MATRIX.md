# MATRIKS KESELARASAN PROPOSAL DENGAN IMPLEMENTASI AKTUAL SISTEM (THESIS SYSTEM ALIGNMENT MATRIX)

**Proyek:** Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut  
**Dokumen Proposal:** `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.docx`  
**Baseline Implementasi:** Backend Django Ninja (BE-M9.1), Frontend React SPA (FE-M10.1), Full System Integration (INT-M8.1), Centralized Env Configuration  
**Tanggal Verifikasi:** 16 Februari 2026  

---

## 1. Ikhtisar Penyelarasan

Tujuan dari matriks ini adalah membuktikan secara transparan bahwa setiap pernyataan teknis, arsitektural, proses bisnis, dan skema data yang tertulis dalam dokumen proposal tesis **benar-benar selaras 100% dengan implementasi perangkat lunak aktual** yang ada di dalam repositori proyek, serta didukung oleh bukti berkas sumber kode (evidence files) yang dapat ditelusuri.

---

## 2. Matriks Penyelarasan Menyeluruh

| Bagian Proposal | Pernyataan dalam Naskah Proposal | Implementasi Aktual Sistem | Evidence File / Symbol | Status | Tindakan Penyelarasan |
|---|---|---|---|---|---|
| **Bab I: 1.4 Ruang Lingkup** | Sistem melayani 6 peran pengguna: Admin, Kepala Sekolah, Wakasek (Kurikulum/Kesiswaan), Wali Kelas/Guru, Guru BK, dan Tata Usaha | Sistem mengimplementasikan RBAC dengan 6 peran utama terdaftar pada basis data dan antarmuka | `backend/apps/users/models.py`, `docs/RBAC_MATRIX.md`, `frontend/src/types/auth.ts` | `ALIGNED` | Menyelaraskan teks narasi proposal dengan 6 peran aktual sistem |
| **Bab I: 1.4 Ruang Lingkup** | Sistem mencakup 7 modul layanan bisnis operasional terpadu | Sistem memiliki 7 router domain modular: Auth, Master Data, Presensi, Kesiswaan/BK, Persuratan, Laporan, dan Audit | `backend/apps/`, `contracts/openapi.v1.yaml` (49 operations) | `ALIGNED` | Menyelaraskan penamaan modul pada Bab I, II, dan III |
| **Bab I: 1.4 Batasan Sistem** | Sistem tidak mencakup modul LMS e-learning dan tidak mengelola keuangan BOS/komite | Backend dan frontend difokuskan 100% pada administrasi non-akademik murni | `contracts/openapi.v1.yaml`, `backend/config/urls.py` | `ALIGNED` | Menegaskan batasan out-of-scope pada naskah proposal |
| **Bab II: 2.1.7 Arsitektur Backend** | Backend menggunakan arsitektur Modular Monolith dengan framework Django 5.x dan Django Ninja 1.3 REST API | Backend Django Ninja dengan Granian ASGI runner, router modular, dan skema Pydantic v2 | `backend/config/api.py`, `backend/requirements.txt`, `backend/apps/attendance/api.py` | `ALIGNED` | Menghapus seluruh residu penyebutan FastAPI pada draf lama |
| **Bab II: 2.1.8 Arsitektur Frontend** | Frontend menggunakan Single Page Application (SPA) React 18, TypeScript, Tailwind CSS, Shadcn/UI, dan Atomic Design | Frontend Vite SPA dengan komponen terstruktur (atoms, molecules, organisms), TanStack Query v5, dan Axios interceptors | `frontend/src/components/ui/`, `frontend/package.json`, `frontend/src/lib/api-client.ts` | `ALIGNED` | Menyajikan hierarki Atomic Design dan TanStack Query |
| **Bab II: 2.1.9 Basis Data Relasional** | Basis data menggunakan PostgreSQL 17 dengan 18 tabel domain ternormalisasi 3NF dan integritas kunci asing | Basis data PostgreSQL 17 dengan 18 domain models Django ORM, skema DBML, dan migrasi terverifikasi | `contracts/database.dbml`, `backend/apps/*/models.py`, `backend/core/database.py` | `ALIGNED` | Memvalidasi integritas 18 tabel domain aktual |
| **Bab II: 2.1.10 In-Memory Cache** | Cache dan blacklist token menggunakan Redis 7 dengan Fail-Closed Security Policy | Redis 7 digunakan untuk token revocation blacklist dan rate limiting dengan penanganan fail-closed | `backend/core/redis.py`, `backend/config/settings.py` (fail-closed check) | `ALIGNED` | Menjelaskan mekanisme fail-closed security pada Bab II & III |
| **Bab II: 2.1.11 Keamanan Akses** | Penerapan Role-Based Access Control (RBAC) dengan prinsip Deny-by-Default dan otorisasi level objek | Middleware otentikasi JWT Bearer, dekorator wewenang peran, dan validasi kepemilikan objek pada API | `backend/apps/common/permissions.py`, `backend/apps/users/services.py` | `ALIGNED` | Mendokumentasikan RBAC policy secara konsisten |
| **Bab III: 3.1.5 BPMN Presensi** | Pencatatan presensi kelas massal secara atomik menggunakan bulk create with history | Endpoint `POST /api/v1/attendance/bulk` mengeksekusi `@transaction.atomic` dan `bulk_create_with_history` | `backend/apps/attendance/services.py`, `backend/apps/attendance/api.py` | `ALIGNED` | Memodelkan alur BPMN To-Be Gambar 3.4 sesuai kode service |
| **Bab III: 3.1.5 BPMN Kesiswaan** | Evaluasi akumulasi poin pelanggaran siswa memicu notifikasi otomatis saat poin >= 30 | Logika service kesiswaan mengevaluasi threshold akumulasi poin dan menerbitkan record kasus BK | `backend/apps/student_affairs/services.py`, `backend/apps/student_affairs/models.py` | `ALIGNED` | Memodelkan alur BPMN To-Be Gambar 3.5 sesuai logika bisnis |
| **Bab III: 3.1.5 BPMN Persuratan** | Pengajuan surat online, verifikasi berkas privat, persetujuan digital Kepsek, dan penomoran otomatis | Modul persuratan menangani workflow status DRAFT -> SUBMITTED -> VERIFIED -> APPROVED dengan nomor surat | `backend/apps/letters/services.py`, `backend/apps/letters/api.py` | `ALIGNED` | Memodelkan alur BPMN To-Be Gambar 3.6 sesuai siklus status |
| **Bab III: 3.1.6 Arsitektur Data** | Integrasi data berbasis Single Source of Truth berpusat pada entitas Master Siswa dan Master Pegawai | Model `Student` dan `Teacher` menjadi referensi FK mutlak bagi presensi, kasus, konseling, dan surat | `backend/apps/academic/models.py`, `contracts/database.dbml` | `ALIGNED` | Menampilkan ERD aktual Gambar 3.8 dan Integrasi Data Gambar 3.9 |
| **Bab III: 3.1.8 Arsitektur Teknologi** | Deployment lokal menggunakan Granian ASGI multi-worker, PostgreSQL 17, Redis 7, dan Vite Proxy | Skrip startup otomatis `scripts/start-local.ps1` menjalankan Granian ASGI dan Vite dengan environment terpusat | `scripts/start-local.ps1`, `backend/.env`, `frontend/.env` | `ALIGNED` | Menyajikan arsitektur teknologi Gambar 3.12 dan Sequence Gambar 3.13 |
| **Bab III: 3.1.10 Desain Evaluasi** | Evaluasi fungsional menggunakan Black Box Testing pada 49 endpoint dan 18 screen groups | Repositori memiliki 114 backend tests, 74 frontend tests, 7 Playwright tests, dan 8 integration gates | `backend/tests/`, `frontend/src/**/*.test.ts`, `tests/integration/` | `ALIGNED` | Menggunakan angka riil 49 endpoint dan 18 screen groups |
| **Bab III: 3.2.2 Populasi Sekolah** | Populasi sasaran: 533 siswa, 50 GTK, 51 rombongan belajar di SMAN 1 Bunut | Database seeder aktual menampung 533 data siswa, 50 data pegawai, dan 51 rombel riil | `backend/apps/common/management/commands/seed_local_data.py` | `ALIGNED` | Menyelaraskan angka populasi proposal dengan seed data riil |
| **Bab III: 3.2.4 Sampel Responden** | Sampel evaluasi UAT dan SUS berjumlah 30 responden dari 6 peran pengguna | Skenario pengujian pengguna dirancang proporsional (Kepsek, Wakasek, TU, BK, Wali Kelas, Guru Mapel) | Dokumen instrumen `Lampiran 4` dan `Lampiran 5` | `ALIGNED` | Menyajikan tabel distribusi sampel 30 responden |
| **Bab III: 3.4.6 Uji Efisiensi Waktu** | Pengujian efisiensi durasi kerja berpasangan menggunakan Paired Samples t-test / Wilcoxon | Form pencatatan stopwatch durasi As-Is vs To-Be disiapkan untuk 10 tugas operasional standar | Dokumen instrumen `Lampiran 7` | `ALIGNED` | Menyajikan rumus matematis formal t-test dan Wilcoxon |
| **Bab III: 3.4.7 Konsistensi Data** | Verifikasi konsistensi data lintas modul (Zero Disparity) | Matriks validasi 7 skenario propagasi entitas disiapkan pada instrumen evaluasi | Dokumen instrumen `Lampiran 8` | `ALIGNED` | Menyajikan matriks verifikasi integritas data |

---

## 3. Kesimpulan Penyelarasan Sistem

1. **Konsistensi Arsitektur:** Seluruh deskripsi teknologi dalam naskah proposal telah diselaraskan secara absolut dengan arsitektur Modular Monolith Django Ninja 1.3, React 18 TypeScript SPA Atomic Design, PostgreSQL 17, dan Redis 7. Tidak ada lagi referensi usang atau teknologi fiktif yang tidak digunakan.
2. **Kesesuaian Ruang Lingkup:** Ruang lingkup 6 peran, 7 modul, 18 tabel domain, dan 49 endpoint API pada proposal mencerminkan kapasitas operasional sistem riil yang telah terverifikasi melalui serangkaian pengujian integrasi (INT-M8.1).
3. **Kesiapan Evaluasi Empiris:** Desain evaluasi pada Bab III dan Lampiran 1 s/d 11 telah siap secara operasional untuk diuji coba di lingkungan SMA Negeri 1 Bunut tanpa memerlukan perubahan kode atau arsitektur sistem.
