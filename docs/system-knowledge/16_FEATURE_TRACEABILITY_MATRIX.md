# 16. Matriks Keterlacakan Fitur Lengkap (Feature Traceability Matrix)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Cakupan Matriks | **360° Traceability: Bisnis -> UI -> API -> Backend -> Database -> Test** |
| Total Fitur Terpetakan | **20 Fitur Operasional Utama** |
| Pengelola | Lead QA Engineer / Software Architect |

---

## 1. Matriks Keterlacakan Fitur Menyeluruh

Tabel matriks ini membuktikan keterhubungan nyata antara antarmuka pengguna, kontrak API, penangan backend, lapisan logika bisnis, tabel persistensi basis data, serta pengujian otomatis yang memvalidasinya:

| Fitur Bisnis | Role Berwenang | Frontend Route | Komponen UI | API Endpoint | Backend Handler | Service / Selector | Tabel Basis Data | Pengujian Otomatis (*Test Evidence*) |
|---|---|---|---|---|---|---|---|---|
| **Login Sesi** | Publik / Semua Staf | `/login` | `LoginPage` | `POST /api/auth/login` | `apps.accounts.api.auth_login` | `services.authenticate_user` | `users`, `activity_logs` | `test_jwt_security.py`, `test_int_m2_auth.py` |
| **Refresh Sesi** | Terautentikasi | - (Auto Axios) | `api-client.ts` | `POST /api/auth/refresh` | `apps.accounts.api.auth_refresh` | `services.refresh_user_token` | `users` (Redis Blacklist) | `test_jwt_security.py`, `safe-retry.test.ts` |
| **Logout Sesi** | Terautentikasi | `/profile` | `AppHeader` | `POST /api/auth/logout` | `apps.accounts.api.auth_logout` | `services.blacklist_token` | `activity_logs`, Redis | `test_jwt_security.py`, `test_int_m2_auth.py` |
| **Kelola Akun** | Administrator | `/accounts` | `AccountManagementPage` | `GET/POST /api/accounts/users` | `apps.accounts.api.accounts_router` | `services.create_user`, `selectors.list_users` | `users`, `roles`, `user_roles` | `test_accounts.py`, `auth-and-roles.spec.ts` |
| **Deaktivasi Akun** | Administrator | `/accounts` | `ConfirmDialog` | `PATCH /api/accounts/users/{id}` | `apps.accounts.api.update_user` | `services.update_user` | `users`, `activity_logs` | `test_accounts.py` |
| **Tahun Ajaran** | Administrator | `/academic` | `AcademicMasterPage` | `GET/POST/PATCH /api/master/academic-years` | `apps.master_data.api.master_router` | `services.create_academic_year` | `academic_years` | `test_master_data.py`, `test_int_m3_master_data.py` |
| **Rombel Kelas** | Administrator | `/academic` | `AcademicMasterPage` | `GET/POST/PATCH /api/master/classes` | `apps.master_data.api.master_router` | `services.create_class` | `school_classes` | `test_master_data.py`, `test_int_m3_master_data.py` |
| **Master Siswa** | Seluruh 6 Peran | `/students` | `StudentListPage` | `GET/POST/PATCH /api/master/students` | `apps.master_data.api.master_router` | `services.create_student`, `selectors.list_students` | `students` | `test_master_data.py`, `test_int_m3_master_data.py` |
| **Penempatan Rombel**| Administrator, TU | `/assignments` | `AssignmentsPage` | `GET/POST/PATCH /api/master/enrollments` | `apps.master_data.api.master_router` | `services.create_enrollment` | `enrollments` | `test_master_data.py`, `test_n2n_cross_module.py` |
| **Penugasan Guru** | Administrator | `/assignments` | `AssignmentsPage` | `GET/POST/PATCH /api/master/assignments` | `apps.master_data.api.master_router` | `services.create_class_assignment` | `class_assignments` | `test_master_data.py`, `test_n2n_cross_module.py` |
| **Roster Presensi** | Guru, Wali Kelas | `/attendance/record` | `RecordAttendancePage` | `GET /api/attendance/roster` | `apps.attendance.api.get_roster` | `selectors.get_attendance_roster` | `attendances`, `enrollments` | `test_attendance.py`, `test_int_m4_attendance.py` |
| **Simpan Presensi Massal**| Guru, Wali Kelas | `/attendance/record` | `RecordAttendancePage` | `POST /api/attendance/bulk` | `apps.attendance.api.save_attendance_bulk` | `services.save_attendance_bulk` | `attendances`, `historical_attendances` | `test_attendance_concurrency.py`, `test_int_m4_attendance.py` |
| **Rekapitulasi Presensi** | Guru, Wali, Kesiswaan, Pimpinan | `/attendance/recap` | `AttendanceRecapPage` | `GET /api/attendance` | `apps.attendance.api.get_recap` | `selectors.get_attendance_recap` | `attendances`, `school_classes` | `test_attendance.py`, `test_int_m4_attendance.py` |
| **Ekspor Excel Presensi** | Guru, Wali, Kesiswaan, Pimpinan | `/attendance/recap`, `/reports` | `ReportsPage` | `GET /api/reports/attendance.xlsx` | `apps.reports.api.export_attendance_excel` | `services.generate_attendance_excel` | `attendances`, `students` | `test_reports.py`, `test_int_m7_reports.py` |
| **Pencatatan Kasus Siswa**| Kesiswaan, Wali Kelas | `/cases` | `CaseListPage` | `GET/POST /api/student-affairs/cases` | `apps.student_affairs.api.student_affairs_router`| `services.create_student_case` | `student_cases`, `case_events` | `test_student_affairs.py`, `test_int_m5_affairs.py` |
| **Proteksi Privasi BK** | Konselor vs Wali Kelas | `/cases/:id` | `CaseDetailPage` | `GET /api/student-affairs/cases/{id}` | `apps.student_affairs.api.get_case_detail` | `selectors.get_student_case_detail` (Masking) | `student_cases`, `case_events` | `test_privacy_dec_tech_18.py` |
| **Permohonan Surat TU** | Tata Usaha | `/requests`, `/requests/new` | `RequestListPage`, `NewRequestPage` | `GET/POST /api/administration/requests` | `apps.administration.api.administration_router` | `services.create_service_request` | `service_requests`, `service_types` | `test_administration.py`, `test_int_m6_administration.py` |
| **Unggah Lampiran Berkas**| Tata Usaha | `/requests/:id` | `RequestDetailPage` | `POST /api/administration/requests/{id}/documents` | `apps.administration.api.upload_document` | `services.upload_request_document` | `documents`, `PRIVATE_MEDIA_ROOT` | `test_private_files.py`, `test_int_m6_administration.py` |
| **Disposisi Surat Pimpinan**| Pimpinan (Kepsek) | `/approvals` | `ApprovalsQueuePage` | `POST /api/administration/requests/{id}/transitions` | `apps.administration.api.transition_request` | `services.transition_service_request` | `service_requests`, `service_events` | `test_administration.py`, `test_int_m6_administration.py` |
| **Unduh Berkas Privat** | Tata Usaha, Pimpinan | `/requests/:id`, `/documents` | `DocumentArchivePage` | `GET /api/administration/documents/{id}/download` | `apps.administration.api.download_document` | `services.get_document_file_path` | `documents`, `PRIVATE_MEDIA_ROOT` | `test_private_files.py`, `test_int_m6_administration.py` |
| **Dasbor Eksekutif** | Semua 6 Peran | `/dashboard` | `DashboardPage` | `GET /api/reports/dashboard` | `apps.reports.api.get_dashboard` | `selectors.get_dashboard_metrics` | Agregasi Lintas Modul & Redis Cache | `test_reports.py`, `test_int_m7_reports.py` |
| **Jejak Audit Aktivitas** | Administrator | `/audit-logs` | `AuditLogsPage` | `GET /api/audit-logs` | `apps.reports.api.list_audit_logs` | `selectors.list_audit_logs` | `activity_logs` | `test_reports.py`, `test_int_m7_reports.py` |
