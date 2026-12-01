# 15. Penelusuran Alur Kerja Sistem End-to-End (E2E Tracing)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Lingkup Pelacakan | **UI Component -> Event -> API Client -> HTTP Endpoint -> Service -> ORM -> Database** |
| Pengelola | Principal System Architect / Integration Lead |

---

## 1. Pola Standar Penelusuran End-to-End

Setiap transaksi pada sistem informasi ini dieksekusi melalui rantai keterlacakan (*traceability chain*) yang terhubung kuat antar-lapisan:

```text
Pengguna (Aktor / Peran)
    ↓
Rute Frontend (react-router-dom)
    ↓
Komponen Halaman (Page / Organism)
    ↓
Aksi Pengguna (Klik Tombol / Submit Form)
    ↓
Event Handler (React useCallback / onSubmit)
    ↓
Klien Jaringan (Axios apiClient di src/lib/api-client.ts)
    ↓
Endpoint HTTP REST (Django Ninja Router di backend/apps/<module>/api.py)
    ↓
Otentikasi & Otorisasi (JWTAuth & require_roles)
    ↓
Validasi Masukan (Pydantic v2 Schemas di schemas.py)
    ↓
Lapisan Logika Bisnis (Services di services.py / Selectors di selectors.py)
    ↓
Lapisan Persistensi (Django ORM & Transaksi Atomik)
    ↓
Mutasi Basis Data (Tabel RDBMS + Tabel Audit History)
    ↓
Serialisasi Respon (Pydantic Response Schema)
    ↓
Pembaruan State Klien (TanStack Query Cache / Zustand Store)
    ↓
Tampilan Visual Akhir (Toast Notification / Pembaruan Tabel UI)
```

---

## 2. Penelusuran Skenario 1: Pencatatan Presensi Massal Siswa

Kasus penggunaan dengan volume transaksi tertinggi dan kontrol integritas data paling ketat.

| Tahapan Pelacakan | Entitas & Berkas Pelaksana | Simbol / Fungsi / Kode | Rincian Masukan, Keluaran & Aturan Bisnis |
|---|---|---|---|
| **1. Aktor** | Guru Mata Pelajaran / Wali Kelas | `user.roles: ["Guru"]` | Mengakses antarmuka pada jam pelajaran berlangsung. |
| **2. Rute UI** | [frontend/src/App.tsx](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/App.tsx#L105) | `/attendance/record` | Rute dilindungi: `allowedRoles={["Guru", "Wali Kelas"]}`. |
| **3. Komponen**| [RecordAttendancePage.tsx](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/pages/attendance/RecordAttendancePage.tsx) | `RecordAttendancePage` | Menampilkan tabel nama siswa, radio button status, dan versi roster. |
| **4. Aksi** | Aksi Pengguna | Klik tombol "Simpan Presensi" | Mengirimkan status kehadiran seluruh siswa dalam rombel. |
| **5. Handler** | Event Handler React | `handleSubmitAttendance()` | Mengompilasi payload array item dan menyertakan `expected_roster_version`. |
| **6. API Client**| [src/lib/api-client.ts](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/lib/api-client.ts) | `apiClient.post("/attendance/bulk")` | Menyuntikkan token Bearer JWT dan header `X-Request-ID`. |
| **7. Endpoint**| [backend/apps/attendance/api.py](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/attendance/api.py) | `save_attendance_bulk` | Metode `POST /api/attendance/bulk`, tag `Attendance`. |
| **8. Otorisasi**| Otorisasi Backend | `require_roles(actor, ['Guru', 'Wali Kelas'])` | Memeriksa penugasan guru riil di `class_assignments`. |
| **9. Validasi** | Skema Pydantic | `SaveAttendanceBulkRequest` | Memastikan `date <= today`, `items` tidak kosong, status valid. |
| **10. Service** | [apps/attendance/services.py](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/attendance/services.py) | `save_attendance_bulk()` | Memeriksa `expected_roster_version`. Jika bentrok, lempar HTTP 409. |
| **11. Transaksi**| Django Transaction | `@transaction.atomic` | Membuka blok transaksi atomik; *all-or-nothing*. |
| **12. Basis Data**| Tabel ORM | `attendances` & `historical_attendances` | `bulk_create` / `bulk_update` baris presensi & snapshot audit history. |
| **13. Respon** | Skema Respon JSON | `AttendanceBulkResponse` | HTTP 200 OK: `{ saved_count: 36, new_roster_version: 2 }`. |
| **14. State UI** | TanStack Query | `queryClient.invalidateQueries(["attendance-roster"])` | Memperbarui cache lokal peramban. |
| **15. Tampilan**| Komponen Toast UI | Toast Success | Notifikasi hijau: "Presensi 36 siswa berhasil disimpan." |
| **Bukti Uji** | Pytest & Vitest | `backend/tests/test_attendance.py`, `frontend/tests/features/attendance.test.tsx` | Status: **PASSED (100%)**. |

---

## 3. Penelusuran Skenario 2: Permohonan Surat, Unggah Berkas & Disposisi Pimpinan

Alur kerja persuratan dinas berjenjang yang melibatkan Tata Usaha dan Kepala Sekolah.

```mermaid
sequenceDiagram
    autonumber
    actor TU as Staf Tata Usaha
    actor Kepsek as Pimpinan (Kepala Sekolah)
    participant UI as Frontend Web SPA
    participant API as Django Ninja Backend
    participant Storage as Private Media Storage
    participant DB as Basis Data (18 Tabel)

    Note over TU,UI: 1. Perekaman Permohonan Surat
    TU->>UI: Buka /requests/new & Input Data Pemohon
    UI->>API: POST /api/administration/requests
    API->>DB: INSERT INTO service_requests (status: DIAJUKAN, request_number otomatis)
    DB-->>API: Request ID = 42
    API-->>UI: 201 Created (Data Permohonan)

    Note over TU,Storage: 2. Unggah Dokumen Persyaratan
    TU->>UI: Pilih File PDF & Klik Unggah
    UI->>API: POST /api/administration/requests/42/documents (Multipart Form)
    API->>API: Validasi Magic Bytes (.pdf) & Ukuran (<= 5 MB)
    API->>Storage: Tulis berkas fisik ke PRIVATE_MEDIA_ROOT/UUID.pdf
    API->>DB: INSERT INTO documents (storage_key: UUID, mime_type, file_size)
    DB-->>API: Dokumen Tersimpan
    API-->>UI: 201 Created

    Note over TU,Kepsek: 3. Pengajuan ke Kepala Sekolah
    TU->>UI: Klik "Proses Permohonan" lalu "Ajukan Persetujuan"
    UI->>API: POST /api/administration/requests/42/transitions (Aksi: AJUKAN_PERSETUJUAN)
    API->>DB: UPDATE status -> MENUNGGU_PERSETUJUAN, INSERT INTO service_events
    API-->>UI: 200 OK

    Note over Kepsek,UI: 4. Disposisi Persetujuan oleh Pimpinan
    Kepsek->>UI: Buka /approvals & Telaah Berkas Lampiran
    Kepsek->>UI: Klik "Setujui Permohonan"
    UI->>API: POST /api/administration/requests/42/transitions (Aksi: SETUJUI)
    API->>DB: UPDATE status -> DISETUJUI, INSERT INTO service_events
    API-->>UI: 200 OK (Notifikasi Berhasil)

    Note over TU,UI: 5. Penyerahan Surat Fisik & Penutupan
    TU->>UI: Cetak Surat Resmi & Klik "Selesaikan Permohonan"
    UI->>API: POST /api/administration/requests/42/transitions (Aksi: SELESAIKAN)
    API->>DB: UPDATE status -> SELESAI, INSERT INTO service_events
    API-->>UI: 200 OK (Permohonan Ditutup)
```

---

## 4. Penelusuran Skenario 3: Penanganan Kasus Kesiswaan & Proteksi Privasi BK (DEC-TECH-18)

Membuktikan bagaimana isolasi catatan konseling ditegakkan dari tingkat kueri hingga antarmuka pengguna:

1. **Aktor Guru BK Menangani Kasus:**
   - Membuka halaman `/cases/15`.
   - Frontend memanggil `GET /api/student-affairs/cases/15`.
   - Backend memeriksa `actor.employee_id == case.assigned_to_id`.
   - Selector mengembalikan seluruh rincian catatan konseling sensitif (`summary` dan `events.note`).
   - Antarmuka menampilkan kronologi konseling secara lengkap.
2. **Aktor Wali Kelas Membuka Kasus yang Sama:**
   - Wali kelas dari siswa bersangkutan membuka `/cases/15`.
   - Backend memvalidasi bahwa siswa terdaftar di rombel binaan wali kelas tersebut.
   - Karena wali kelas **bukan** konselor penanggung jawab kasus, fungsi `mask_counseling_notes()` pada lapisan selector secara otomatis mengganti isi catatan konseling dengan string terproteksi: `[CATATAN_TERLINDUNGI_PRIVASI_BK]`.
   - Antarmuka menampilkan badge kuning *Terlindungi Privasi BK* tanpa membocorkan rincian psikologis siswa.
3. **Aktor Guru Mapel Lain / Administrator:**
   - Mencoba membuka `/cases/15`.
   - Backend mendeteksi aktor tidak memiliki relasi penugasan dengan kasus tersebut.
   - Backend melempar `PermissionDeniedException` (HTTP 403 Forbidden).
   - Antarmuka menampilkan layar *Akses Ditolak*.
