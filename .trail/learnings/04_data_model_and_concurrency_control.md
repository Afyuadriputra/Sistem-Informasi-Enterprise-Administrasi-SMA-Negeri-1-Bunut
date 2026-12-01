# Learning: Relational Data Model, Optimistic Concurrency & Audit Trail

## Context & Decision
Sistem mengelola 18 tabel basis data dengan integritas relasional tinggi. Dua masalah kritis yang diatasi:
1. **Pencegahan Lost Updates pada Presensi dan Persuratan:** Jika dua pengguna membuka data yang sama, mutasi simultan tidak boleh saling menimpa secara diam-diam.
2. **Audit Akuntabilitas Presensi:** Setiap perubahan presensi wajib dapat dilacak siapa pelakunya dan status sebelumnya.

## Verified Implementation
- Basis Data ganda: SQLite WAL untuk pengembangan dan pengujian lokal cepat; PostgreSQL 17 untuk lingkungan produksi.
- **Optimistic Concurrency Control:**
  - Endpoint `POST /api/attendance/bulk` memverifikasi `expected_roster_version` terhadap `roster_version` basis data. Benturan data mengembalikan HTTP 409 Conflict.
  - Entitas `StudentCase` dan `ServiceRequest` menyertakan kolom `version` bertipe integer yang dinaikkan secara atomik pada setiap transisi status.
- **Audit Trail Terpadu:**
  - Model `Attendance` diaudit secara otomatis menggunakan `django-simple-history` ke tabel `historical_attendances`, mencatat tipe aksi (`+`, `~`, `-`), stempel waktu, dan user ID pelaku.
  - Seluruh mutasi persuratan dan kasus kesiswaan mencatat linimasa ke tabel `service_events` dan `case_events`.

## What to Watch Out For
- Transaksi presensi massal wajib atomik (`@transaction.atomic`). Jangan memisahkan loop penyimpanan siswa menjadi query terpisah.
- Dilarang keras melakukan hard delete pada tabel transaksional; gunakan soft cancellation atau penonaktifan tanggal `end_date`.

## References
- Source: `backend/apps/attendance/services.py`, `backend/apps/administration/services.py`
- Tests: `backend/tests/test_attendance_concurrency.py` (PASS), `backend/tests/test_concurrency.py` (PASS)
- Documentation: `docs/system-knowledge/09_DATABASE_ARCHITECTURE.md`, `17_ENTITY_STATE_MACHINES.md`
