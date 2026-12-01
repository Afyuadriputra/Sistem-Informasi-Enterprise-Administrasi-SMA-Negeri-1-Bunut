# M2 — DATA ARCHITECTURE MAP

Sumber kebenaran skema: `contracts/database.dbml` (18 tabel, 3NF).

| Domain | Tabel (`database.dbml`) | Kunci Utama & Unik | Relasi Utama (FK) | Mekanisme Integritas |
|---|---|---|---|---|
| **Accounts & Audit** | `users`, `roles`, `user_roles`, `activity_logs` | `username` (UK), `(user_id, role_id)` (PK) | `activity_logs.actor_id -> users.id` | Argon2 hash, immutable audit logs, Redis JWT blacklist |
| **Master Data** | `employees`, `academic_years`, `school_classes`, `students`, `enrollments`, `class_assignments` | `nip` (UK), `nis`/`nisn` (UK), `(student_id, academic_year_id)` | `employees.user_id -> users.id`, `school_classes.academic_year_id -> academic_years.id` | Validasi keunikan tahun ajaran aktif & penempatan kelas |
| **Attendance** | `attendances`, `historical_attendances` | `(student_id, school_class_id, date)` (UK) | `attendances.student_id -> students.id`, `recorded_by_id -> users.id` | Simpan massal atomik (`@transaction.atomic`), batas koreksi 24 jam, audit history |
| **Student Affairs** | `student_cases`, `case_events` | `id` (PK), `version` (OCC) | `student_cases.student_id -> students.id`, `assigned_to_id -> employees.id` | Optimistic Locking (`version`), DEC-TECH-18 privacy masking |
| **Administration** | `service_types`, `service_requests`, `service_events`, `documents` | `code` (UK), `storage_key` (UUID), `version` (OCC) | `service_requests.service_type_id -> service_types.id`, `documents.service_request_id -> service_requests.id` | State machine tervalidasi, Optimistic Locking, private storage + magic bytes |
