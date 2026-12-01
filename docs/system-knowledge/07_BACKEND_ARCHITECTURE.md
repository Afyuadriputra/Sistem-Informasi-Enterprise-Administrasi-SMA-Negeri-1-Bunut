# 07. Arsitektur Backend & Lapisan Modular Monolith

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Komponen Inti | Django 5.x, Django Ninja 1.3, Pydantic v2, Django Simple History |
| Pengelola | Lead Backend Architect |

---

## 1. Prinsip Desain Modular Monolith Backend

Backend dirancang sebagai **Modular Monolith** yang memadukan kecepatan eksekusi tinggi, batasan modul yang jelas (*high cohesion, loose coupling*), serta kemudahan operasional sekolah:

```mermaid
graph TD
    CONFIG["backend/config/<br/>(Settings, Env, API, URLs, ASGI)"]
    
    subgraph KERNEL ["Fondasi & Kernel Bersama"]
        CORE["apps.core<br/>- Exceptions (AppException)<br/>- Middlewares (ReqID, Log)<br/>- Security & Base Utils"]
    end

    subgraph DOMAINS ["Modul Bisnis Terisolasi (Django Apps)"]
        ACC["apps.accounts<br/>Autentikasi, JWT & Akun"]
        MST["apps.master_data<br/>Data Induk Sekolah & Siswa"]
        ATT["apps.attendance<br/>Presensi & Audit History"]
        SA["apps.student_affairs<br/>Kasus Siswa & BK Privacy"]
        ADM["apps.administration<br/>Persuratan & Dokumen Privat"]
        REP["apps.reports<br/>Dasbor, Audit & Ekspor"]
    end

    CONFIG --> KERNEL
    CONFIG --> DOMAINS
    DOMAINS -.->|Gunakan Helper & Exception| CORE
    ATT -.->|Relasi Foreign Key Siswa/Kelas| MST
    SA -.->|Relasi Foreign Key Siswa/Pegawai| MST
    ADM -.->|Relasi Siswa & Aktor| MST
    ADM -.->|Relasi User ID| ACC
    REP -.->|Kueri Agregasi Lintas Modul| MST
    REP -.->|Kueri Agregasi Lintas Modul| ATT
    REP -.->|Kueri Agregasi Lintas Modul| ADM
    REP -.->|Kueri Agregasi Lintas Modul| SA
```

### Karakteristik Desain:
1. **Tidak Ada Dependensi Siklik:** Keterkaitan antar-modul bersifat satu arah (*directed acyclic graph*). Modul domain bisnis bergantung pada kernel `apps.core`, bukan sebaliknya.
2. **Kemandirian Database Models:** Setiap modul mengelola model tabelnya sendiri tanpa memecah skema ke basis data terpisah, memungkinkan relasi *foreign key* yang sah di tingkat RDBMS.
3. **Pemisahan Kueri dan Mutasi (Selector-Service Pattern):**
   - File `selectors.py` hanya melakukan operasi pembacaan basis data (`filter`, `get`, `aggregate`).
   - File `services.py` melakukan seluruh mutasi, validasi aturan bisnis, dan transaksi atomik.

---

## 2. Rincian Tanggung Jawab Modul Backend

### 2.1. `apps.core` (Kernel & Infrastruktur Dasar)
- **Lokasi:** [backend/apps/core/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/core/)
- **Tanggung Jawab:**
  - `exceptions.py`: Hierarki pengecualian terpusat aplikasi yang diturunkan dari `AppException`. Menyediakan kode kesalahan unik (contoh: `VALIDATION_ERROR`, `NOT_FOUND`, `PERMISSION_DENIED`, `CONCURRENCY_CONFLICT`, `RATE_LIMIT_EXCEEDED`).
  - `middleware.py`: Menginjeksi Request ID (`req-<uuid>`), mencatat durasi respon, IP klien, serta mengekspos header `X-Request-ID`.
  - `security.py`: Dekorator dan fungsi pembantu otorisasi peran (`require_roles`).
  - `management/commands/seed_school_data.py`: Perintah seeder realistis yang menginisialisasi 533 siswa, 50 pegawai, 45 akun, dan 11.376 data presensi historis.

### 2.2. `apps.accounts` (Manajemen Akun & Otentikasi)
- **Lokasi:** [backend/apps/accounts/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/accounts/)
- **Model:** `User` (Custom AbstractBaseUser dengan NIP/Username unik), `Role`, `UserRole`, `ActivityLog`.
- **Fitur Kunci:**
  - Verifikasi sandi menggunakan algoritma **Argon2id** (`django.contrib.auth.hashers.Argon2PasswordHasher`).
  - Penerbitan sepasang token JWT (Access Token 15 menit, Refresh Token 7 hari) melalui pustaka `ninja_jwt`.
  - Mekanisme *blacklist* token refresh di Redis saat logout atau pembaruan sesi.
  - Pencatatan seluruh jejak aksi ke tabel `activity_logs`.

### 2.3. `apps.master_data` (Data Induk Akademik)
- **Lokasi:** [backend/apps/master_data/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/master_data/)
- **Model:** `AcademicYear`, `SchoolClass`, `Student`, `Employee`, `Enrollment`, `ClassAssignment`.
- **Fitur Kunci:**
  - Penegakan integritas data: Hanya ada satu tahun akademik aktif secara bersamaan (`is_active = True`).
  - Pencegahan duplikasi NIS siswa dan NIP pegawai di tingkat constraint basis data.
  - Penempatan siswa ke kelas rombel (`enrollments`) dengan pencatatan periode aktif (`start_date` dan `end_date`).
  - Penugasan guru mata pelajaran dan wali kelas ke rombel aktif (`class_assignments`).

### 2.4. `apps.attendance` (Presensi Siswa & Audit Jejak)
- **Lokasi:** [backend/apps/attendance/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/attendance/)
- **Model:** `Attendance`, `HistoricalAttendance` (`simple_history`).
- **Fitur Kunci:**
  - Endpoint `POST /api/attendance/bulk` untuk penyimpanan absensi seluruh siswa kelas dalam satu transaksi atomik.
  - Deteksi benturan data secara optimistik menggunakan perbandingan `expected_roster_version` dan `roster_version`.
  - Audit trail snapshot otomatis menggunakan `django-simple-history`, mencatat setiap perubahan status kehadiran siswa beserta identitas pengubah.
  - Validasi batas waktu koreksi maksimal 24 jam dengan kewajiban mencantumkan alasan tertulis.

### 2.5. `apps.student_affairs` (Kesiswaan & Kerahasiaan BK)
- **Lokasi:** [backend/apps/student_affairs/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/student_affairs/)
- **Model:** `StudentCase`, `CaseEvent`.
- **Fitur Kunci:**
  - Mesin status kasus kesiswaan: `BARU` -> `DIPROSES` -> `SELESAI` / `DIBATALKAN`.
  - Penegakan kebijakan **DEC-TECH-18**: Penyamaran otomatis (*privacy masking*) pada catatan konseling pribadi siswa untuk pihak di luar konselor BK penanggung jawab.
  - Pencatatan linimasa tindakan pembinaan pada tabel `case_events`.

### 2.6. `apps.administration` (Persuratan & Dokumen Privat)
- **Lokasi:** [backend/apps/administration/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/administration/)
- **Model:** `ServiceType`, `ServiceRequest`, `ServiceEvent`, `Document`.
- **Fitur Kunci:**
  - Mesin status alur persetujuan: `DIAJUKAN` -> `DIPROSES` -> `MENUNGGU_PERSETUJUAN` -> `DISETUJUI` / `DITOLAK` -> `SELESAI`.
  - Penyimpanan berkas lampiran di direktori privat sistem (`PRIVATE_MEDIA_ROOT`) dengan penamaan berbasis UUID acak (`storage_key`).
  - Validasi byte pembuka berkas (*magic bytes*) untuk mencegah unggahan berkas berbahaya bertopeng ekstensi palsu.
  - Otorisasi pengunduhan berkas privat terproteksi token JWT.

### 2.7. `apps.reports` (Dasbor Metrik & Ekspor Resmi)
- **Lokasi:** [backend/apps/reports/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/reports/)
- **Fitur Kunci:**
  - Agregasi metrik dasbor dinamis per peran pengguna (`get_dashboard_metrics`), dilengkapi caching Redis selama 5 menit.
  - Ekspor laporan presensi berkecepatan tinggi ke berkas Excel (`.xlsx`) via pustaka `openpyxl` (waktu ekspor < 1,5 detik untuk 11.000+ data).
  - Ekspor laporan administrasi persuratan resmi ke berkas PDF via pustaka `reportlab`.
  - Endpoint pembacaan log audit jejak sistem (`/api/audit-logs`) dengan filter tanggal dan aksi bagi Administrator.

---

## 3. Penanganan Kesalahan Terpusat (Exception Handling Pipeline)

Seluruh pengecualian yang muncul saat eksekusi backend ditangkap dan distandarisasi oleh *exception handlers* pada [backend/config/api.py](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/config/api.py) ke dalam format **ApiErrorEnvelope**:

```json
{
  "code": "VALIDATION_ERROR | NOT_FOUND | PERMISSION_DENIED | CONCURRENCY_CONFLICT | INTERNAL_SERVER_ERROR",
  "message": "Pesan kesalahan dalam Bahasa Indonesia yang informatif bagi pengguna",
  "details": [
    {
      "field": "nama_kolom",
      "message": "Uraian spesifik kegagalan validasi"
    }
  ],
  "request_id": "req-9b8a7c6d5e4f3a21"
}
```

### Tabel Pemetaan Kode Status HTTP Backend:
| Tipe Pengecualian | Kode HTTP | Kode Status Bisnis | Tindakan Penanganan |
|---|:---:|---|---|
| `AppException` (Kustom) | Sesuai `exc.status_code` | Sesuai `exc.code` | Menghasilkan JSON amplop error standar dan menambahkan header `X-Request-ID`. |
| `NinjaValidationError` | **422** | `VALIDATION_ERROR` | Mengekstrak lokasi atribut yang salah dari payload Pydantic. |
| `PydanticValidationError`| **422** | `VALIDATION_ERROR` | Memetakan kegagalan validasi schema internal ke format konsisten. |
| `HttpError` | **4xx** | Sesuai kode status | Normalisasi error HTTP umum ke amplop seragam. |
| `OperationalError` ("locked") | **409** | `CONCURRENCY_CONFLICT` | Deteksi penguncian basis data konkurensi (SQLite/PostgreSQL lock). |
| `Exception` (Unhandled) | **500** | `INTERNAL_SERVER_ERROR` | Menyembunyikan *stack trace* mentah dari pengguna, mencatat rincian ke logger error internal bersama Request ID. |
