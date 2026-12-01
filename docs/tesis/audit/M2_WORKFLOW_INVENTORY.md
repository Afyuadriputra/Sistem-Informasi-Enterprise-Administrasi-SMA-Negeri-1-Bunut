# M2 — WORKFLOW INVENTORY

| Kode | Nama Alur Kerja | Aktor Terlibat | Status & Transisi Utama | Bukti Kode (`services.py` / `tests/`) |
|---|---|---|---|---|
| **WF-01** | Autentikasi, Refresh Rotasi & Logout | Semua 6 Peran | `Login -> JWT Issue -> Refresh Rotate -> Blacklist Logout` | `apps/accounts/services.py`, `test_jwt_security.py` |
| **WF-02** | Pengelolaan Master Akademik & Penempatan | Administrator | `AcademicYear -> SchoolClass -> Student -> Enrollment -> ClassAssignment` | `apps/master_data/services.py`, `test_master_data.py` |
| **WF-03** | Pencatatan & Koreksi Presensi Massal | Guru, Wali Kelas | `Pilih Kelas & Tanggal -> Load Roster -> Simpan Massal Atomik -> Koreksi <=24h` | `apps/attendance/services.py`, `test_attendance_concurrency.py` |
| **WF-04** | Penanganan Kasus Kesiswaan & Konseling | Guru, Wali Kelas, Kesiswaan | `BARU -> DIPROSES -> SELESAI / DIBATALKAN` (+ OCC `version` & masking BK) | `apps/student_affairs/services.py`, `test_privacy_dec_tech_18.py` |
| **WF-05** | Pelayanan Persuratan & Disposisi Pimpinan | Tata Usaha, Pimpinan | `DIAJUKAN -> DIPROSES -> MENUNGGU_PERSETUJUAN -> DISETUJUI/DITOLAK -> SELESAI` | `apps/administration/services.py`, `test_administration.py` |
| **WF-06** | Pelaporan Terpadu & Ekspor XLS/PDF | Guru, Tata Usaha, Pimpinan | `Dashboard KPI -> Filter Rekap -> Ekspor Excel/PDF` | `apps/reports/services.py`, `test_reports.py` |
