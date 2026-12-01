# 09. Arsitektur Basis Data, Skema Relasional & ERD

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Acuan Skema | `contracts/database.dbml` (v1.0.0), `DBD.md` |
| Total Tabel | **18 Tabel Basis Data** |
| Mesin Basis Data | **SQLite 3 WAL (Pengembangan/Uji) & PostgreSQL 17 (Produksi)** |

---

## 1. Strategi Mesin Basis Data Ganda (Dual-Engine Strategy)

Sistem dirancang dengan fleksibilitas mesin basis data ganda yang sepenuhnya kompatibel di tingkat Django ORM:

1. **SQLite 3 dengan Mode Write-Ahead Logging (WAL):**
   - Digunakan sebagai mesin utama lingkungan pengembangan lokal dan eksekusi pengujian otomatis berkecepatan tinggi.
   - Konfigurasi parameter pada [backend/config/settings.py](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/config/settings.py):
     ```python
     "OPTIONS": {
         "timeout": 20,
         "init_command": "PRAGMA foreign_keys = ON; PRAGMA journal_mode = WAL;",
     }
     ```
   - Memberikan latensi I/O disk sangat rendah, pembacaan non-blocking bersamaan saat ada penulisan data, dan penegakan integritas relasional relasi foreign key secara ketat.
2. **PostgreSQL 17 (Enterprise Production Ready):**
   - Digunakan pada lingkungan deployment produksi server sekolah.
   - Menggunakan tipe native PostgreSQL seperti UUID, enumerasi strongly typed, dan connection pooling terkelola.

---

## 2. Diagram Relasi Entitas Lengkap (Entity-Relationship Diagram)

Diagram Mermaid berikut memetakan seluruh 18 tabel basis data beserta kardinalitas dan relasi foreign key-nya:

```mermaid
erDiagram
    users ||--o{ user_roles : "memiliki"
    roles ||--o{ user_roles : "dimiliki"
    users ||--o{ activity_logs : "melakukan"
    users ||--o| employees : "terhubung_akun"
    
    academic_years ||--o{ school_classes : "memuat"
    school_classes ||--o{ enrollments : "memiliki_anggota"
    students ||--o{ enrollments : "terdaftar_di"
    
    employees ||--o{ class_assignments : "ditugaskan_di"
    school_classes ||--o{ class_assignments : "menerima_penugasan"
    
    students ||--o{ attendances : "memiliki_catatan"
    school_classes ||--o{ attendances : "tempat_presensi"
    users ||--o{ attendances : "dicatat_oleh"
    attendances ||--o{ historical_attendances : "riwayat_audit"
    
    students ||--o{ student_cases : "terlibat_kasus"
    employees ||--o{ student_cases : "ditangani_oleh"
    student_cases ||--o{ case_events : "memiliki_tindakan"
    users ||--o{ case_events : "dieksekusi_oleh"
    
    service_types ||--o{ service_requests : "kategori_layanan"
    students ||--o{ service_requests : "atas_nama_siswa"
    users ||--o{ service_requests : "dibuat_oleh"
    service_requests ||--o{ service_events : "memiliki_tahapan"
    users ||--o{ service_events : "diproses_oleh"
    service_requests ||--o{ documents : "melampirkan"
    users ||--o{ documents : "diunggah_oleh"

    users {
        int id PK
        varchar username UK
        varchar password_hash
        boolean is_active
        boolean is_staff
        timestamp created_at
        timestamp updated_at
    }

    roles {
        int id PK
        varchar name UK
        varchar description
    }

    user_roles {
        int user_id PK,FK
        int role_id PK,FK
    }

    activity_logs {
        int id PK
        int actor_id FK
        varchar action
        varchar resource_type
        varchar resource_id
        varchar request_id
        varchar ip_address
        text metadata
        timestamp created_at
    }

    employees {
        int id PK
        int user_id FK,UK
        varchar nip UK
        varchar name
        varchar phone
        varchar status
        timestamp created_at
        timestamp updated_at
    }

    academic_years {
        int id PK
        varchar name UK
        date start_date
        date end_date
        boolean is_active
        timestamp created_at
        timestamp updated_at
    }

    school_classes {
        int id PK
        int academic_year_id FK
        varchar name
        int level
        timestamp created_at
        timestamp updated_at
    }

    students {
        int id PK
        varchar student_number UK
        varchar name
        varchar gender
        varchar status
        timestamp created_at
        timestamp updated_at
    }

    enrollments {
        int id PK
        int student_id FK
        int school_class_id FK
        date start_date
        date end_date
        timestamp created_at
    }

    class_assignments {
        int id PK
        int employee_id FK
        int school_class_id FK
        varchar role
        date start_date
        date end_date
        timestamp created_at
    }

    attendances {
        int id PK
        int student_id FK
        int school_class_id FK
        date date
        varchar status
        varchar note
        int recorded_by_id FK
        timestamp created_at
        timestamp updated_at
    }

    historical_attendances {
        int history_id PK
        int id
        int student_id
        int school_class_id
        date date
        varchar status
        varchar note
        int recorded_by_id
        int history_user_id FK
        timestamp history_date
        varchar history_type
    }

    student_cases {
        int id PK
        int student_id FK
        varchar title
        text summary
        varchar status
        int assigned_to_id FK
        int version
        timestamp created_at
        timestamp updated_at
    }

    case_events {
        int id PK
        int case_id FK
        varchar action
        varchar initial_status
        varchar final_status
        text note
        int actor_id FK
        timestamp created_at
    }

    service_types {
        int id PK
        varchar code UK
        varchar name
        text description
        boolean requires_approval
        boolean is_active
        timestamp created_at
        timestamp updated_at
    }

    service_requests {
        int id PK
        varchar request_number UK
        int service_type_id FK
        varchar applicant_name
        varchar applicant_phone
        int student_id FK
        text purpose
        varchar status
        int created_by_id FK
        int version
        timestamp created_at
        timestamp updated_at
    }

    service_events {
        int id PK
        int request_id FK
        varchar action
        varchar initial_status
        varchar final_status
        text note
        int actor_id FK
        timestamp created_at
    }

    documents {
        int id PK
        int request_id FK
        varchar storage_key UK
        varchar original_filename
        varchar mime_type
        int file_size
        int uploaded_by_id FK
        timestamp created_at
    }
```

---

## 3. Strategi Pengindeksan & Batasan Integritas (Indexes & Constraints)

Untuk menjamin kueri pencarian berkecepatan tinggi pada volume data puluhan ribu baris, sistem menerapkan indeks komposit dan batasan unik sebagai berikut:

### 3.1. Batasan Unik Kritis (Critical Unique Constraints)
1. `users.username`: Mencegah duplikasi nama pengguna/NIP staf (`unique=True`).
2. `students.student_number`: Mencegah duplikasi Nomor Induk Siswa (`unique=True`).
3. `service_requests.request_number`: Format nomor surat resmi unik per permohonan (`unique=True`).
4. `documents.storage_key`: Kunci berkas UUID acak unik di direktori privat (`unique=True`).
5. `school_classes`: Komposit unik `(academic_year_id, name)` untuk memastikan nama rombel tidak berulang dalam tahun ajaran yang sama.
6. `attendances`: Komposit unik `(student_id, school_class_id, date)` untuk memastikan satu siswa hanya memiliki tepat satu catatan absensi per kelas pada satu tanggal kalender.

### 3.2. Indeks Kinerja Kueri (Performance Query Indexes)
| Tabel | Kolom Terindeks | Nama Indeks | Tujuan Optimasi Kueri |
|---|---|---|---|
| `attendances` | `(school_class_id, date)` | `idx_attendance_class_date` | Pemuatan roster presensi dan rekapitulasi kelas harian. |
| `attendances` | `date` | `idx_attendance_date` | Agregasi tingkat kehadiran harian sekolah pada dasbor. |
| `activity_logs` | `(actor_id, created_at)` | `idx_activity_logs_actor` | Pencarian jejak aktivitas per pengguna terurut waktu. |
| `activity_logs` | `request_id` | `idx_activity_logs_req_id` | Pelacakan jejak permintaan tunggal lintas log. |
| `student_cases` | `(status, created_at)` | `idx_cases_status_created` | Filter antrean kasus aktif pada modul kesiswaan. |
| `service_requests` | `(status, created_at)` | `idx_requests_status_created`| Filter antrean disposisi persetujuan Kepala Sekolah. |
| `enrollments` | `(student_id, school_class_id, start_date)` | `idx_enrollments_student_class` | Kueri keanggotaan aktif siswa di rombongan belajar. |

---

## 4. Perilaku Kaskade Relasi (Cascade Behavior)

Untuk mencegah kehilangan data penting akibat ketidaksengajaan:
- **PROTECT (Ketat):** Penghapusan entitas induk `Student`, `Employee`, `SchoolClass`, atau `AcademicYear` akan ditolak oleh basis data (`models.PROTECT`) jika entitas tersebut masih memiliki referensi pada data riwayat presensi, permohonan surat, atau kasus kesiswaan.
- **CASCADE Terkendali:** Tabel riwayat transaksi audit seperti `case_events`, `service_events`, dan `documents` terhubung secara kaskade terhadap entitas transaksinya masing-masing (`StudentCase` dan `ServiceRequest`).
- **SET_NULL Terproteksi:** Kolom `actor_id` pada log aktivitas disetel ke `models.SET_NULL` jika akun pengguna dinonaktifkan/dihapus, memastikan catatan audit masa lalu tetap utuh bagi keperluan investigasi.
