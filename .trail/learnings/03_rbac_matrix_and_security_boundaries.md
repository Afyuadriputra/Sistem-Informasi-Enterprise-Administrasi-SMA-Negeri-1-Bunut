# Learning: RBAC Architecture, Multi-Role Resolution & DEC-TECH-18 Privacy

## Context & Decision
Sistem mendukung 6 peran operasional sekolah (`Administrator`, `Guru`, `Wali Kelas`, `Kesiswaan`, `Tata Usaha`, `Pimpinan`). Banyak guru memegang peran ganda (contoh: Guru Matematika yang juga menjadi Wali Kelas X-1).
Otorisasi diselesaikan menggunakan prinsip **Deny-by-Default** dan **Multi-Role Additive Union Algorithm**:
$$\text{Effective Permissions} = \bigcup_{r \in \text{User.roles}} \text{Permissions}(r)$$
Hak akses bersifat menambah (*additive*); peran dengan wewenang lebih rendah tidak membatalkan peran yang lebih tinggi, namun tetap tunduk pada batasan keamanan global (*global security invariants*).

## Verified Implementation
- Penegakan otorisasi tingkat objek (*object-level scoping*): Guru hanya dapat mengakses kelas penugasannya; Wali Kelas hanya mengakses kelas binaannya; Tata Usaha dilarang mengakses modul absensi.
- Kebijakan **DEC-TECH-18**: Catatan konseling pribadi bimbingan konseling diisolasi ketat. Wali Kelas hanya menerima ringkasan rekomendasi non-privat dengan catatan konseling yang disamarkan (*masked* via `[CATATAN_TERLINDUNGI_PRIVASI_BK]`). Guru mapel lain dan Administrator ditolak (HTTP 403 Forbidden).
- Item bertanda `PENDING_APPROVAL` pada RBAC Matrix secara otomatis ditegakkan sebagai `DENIED` di tingkat runtime backend.

## What to Watch Out For
- Administrator sistem dilarang memiliki akses bypass universal ke catatan konseling BK atau arsip berkas dinas privat TU (*Separation of Duties*).
- Jangan memvalidasi izin hanya berdasarkan peran aktif UI; token JWT di backend selalu mengevaluasi totalitas hak pengguna.

## References
- Source: `backend/apps/core/security.py`, `backend/apps/student_affairs/selectors.py`
- Tests: `backend/tests/test_rbac_matrix.py` (PASS), `backend/tests/test_privacy_dec_tech_18.py` (PASS)
- Documentation: `docs/system-knowledge/05_ROLE_AND_PERMISSION_MATRIX.md`, `19_AUTHENTICATION_AND_SECURITY.md`
