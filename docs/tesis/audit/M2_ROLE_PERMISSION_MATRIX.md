# M2 — ROLE & PERMISSION MATRIX

Prinsip penegakan: **Deny-by-Default**, **Object-Level Authorization**, dan **Multi-Role Additive Union** (`Effective = ⋃ Permissions(r)`).

| Fitur / Rute | Administrator | Guru | Wali Kelas | Kesiswaan | Tata Usaha | Pimpinan |
|---|---|---|---|---|---|---|
| Login & Profil (`/login`, `/profile`) | ALLOWED | ALLOWED | ALLOWED | ALLOWED | ALLOWED | ALLOWED |
| Dashboard Terpadu (`/dashboard`) | ALLOWED | ALLOWED | ALLOWED | ALLOWED | ALLOWED | ALLOWED |
| Manajemen Akun (`/accounts`) | ALLOWED | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) |
| Data Siswa (`/students`) | ALLOWED (CRUD) | ALLOWED (Read/Scope) | ALLOWED (Read/Scope) | ALLOWED (Read) | ALLOWED (Read) | ALLOWED (Read) |
| Akademik & Penugasan (`/academic`, `/assignments`) | ALLOWED (CRUD) | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) |
| Catat & Rekap Presensi (`/attendance/*`) | DENIED (403) | ALLOWED (Assigned) | ALLOWED (Binaan) | DENIED (403) | DENIED (403) | DENIED (403) |
| Kasus Kesiswaan (`/cases`, `/cases/:id`) | DENIED (403) | ALLOWED (Lapor/Scope) | ALLOWED (Masked BK) | ALLOWED (Full BK) | DENIED (403) | DENIED (403) |
| Permohonan Persuratan (`/requests`, `/requests/new`) | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) | ALLOWED | DENIED (403) |
| Antrean Disposisi (`/approvals`) | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) | ALLOWED |
| Arsip Dokumen Privat (`/documents`) | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) | ALLOWED | ALLOWED |
| Laporan Terpadu (`/reports`) | DENIED (403) | ALLOWED | DENIED (403) | DENIED (403) | ALLOWED | ALLOWED |
| Log Jejak Audit (`/audit-logs`) | ALLOWED | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) | DENIED (403) |
