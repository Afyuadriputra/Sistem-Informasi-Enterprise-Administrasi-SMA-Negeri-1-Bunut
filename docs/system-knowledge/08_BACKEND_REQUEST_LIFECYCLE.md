# 08. Siklus Hidup Permintaan HTTP Backend (Request Lifecycle)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Lingkup Teknis | Granian ASGI -> Django Middleware -> Ninja Routing -> Service -> Database -> Response |
| Pengelola | Lead Backend Engineer / System Architect |

---

## 1. Diagram Alir Siklus Hidup Permintaan Menyeluruh

Diagram berikut menggambarkan secara lengkap 10 tahapan pemrosesan permintaan HTTP dari saat klien mengirimkan paket jaringan hingga respon JSON diterima kembali:

```mermaid
sequenceDiagram
    autonumber
    actor Client as Peramban Web (Axios Client)
    participant Granian as Granian 2.8.8 ASGI Runner
    participant MW as Rantai Middleware Django
    participant Router as Django Ninja API Router
    participant Auth as JWT Auth & Redis Blacklist
    participant Guard as RBAC & Object-Level Guard
    participant Schema as Pydantic v2 Validator
    participant Service as Business Service / Selector
    participant ORM as Django ORM & Transaction
    participant DB as Basis Data (SQLite WAL / Postgres)

    Client->>Granian: HTTP Request (Method, Path, Headers, Body JSON)
    Granian->>MW: Mengonversi ke ASGI Scope & Eksekusi Middleware
    
    rect rgb(245, 245, 245)
        Note over MW: 1. CorsMiddleware (Periksa Origin)<br/>2. RequestIDMiddleware (Set req-uuid)<br/>3. SecurityMiddleware (Header XSS & MIME)<br/>4. HistoryRequestMiddleware (Set thread-local actor)
    end
    
    MW->>Router: Teruskan HttpRequest dengan request.request_id
    Router->>Auth: Validasi Header "Authorization: Bearer <token>"
    
    alt Token Tidak Valid / Kadaluarsa / Masuk Blacklist Redis
        Auth-->>Client: Respon HTTP 401 Unauthorized (ApiErrorEnvelope)
    else Token Sah
        Auth->>Router: request.auth = User instance terverifikasi
        Router->>Guard: Evaluasi Hak Akses (require_roles & Object Scoping)
        
        alt Peran Tidak Memenuhi Hak Akses
            Guard-->>Client: Respon HTTP 403 Forbidden (ApiErrorEnvelope)
        else Otorisasi Berhasil
            Router->>Schema: Parsing & Validasi Payload ke Skema Pydantic
            
            alt Payload Tidak Sesuai Skema
                Schema-->>Client: Respon HTTP 422 Unprocessable Entity (Field Details)
            else Data Valid
                Schema->>Service: Panggil fungsi Service(actor, validated_data)
                
                rect rgb(240, 248, 255)
                    Note over Service,DB: Blok Transaksi Atomik (@transaction.atomic)
                    Service->>ORM: Kueri Data & Periksa Versi Konkurensi
                    alt Versi Tidak Cocok (Benturan Konkurensi)
                        ORM-->>Service: Lempar ConcurrencyConflictException
                        Service-->>Client: Respon HTTP 409 Conflict
                    else Versi Cocok
                        Service->>DB: Eksekusi INSERT / UPDATE / DELETE
                        Service->>DB: Catat Snapshot Historical Model
                        DB-->>Service: Commit Transaksi Berhasil
                    end
                end
                
                Service-->>Router: Kembalikan Objek Domain / Dictionary
                Router->>Schema: Serialisasi Output ke Skema Respon JSON
                Router->>MW: Kembalikan JsonResponse (Kode Status 200/201)
                MW->>MW: RequestLoggingMiddleware (Catat Durasi & Kode Status)
                MW->>Granian: Set Header X-Request-ID & Content-Type
                Granian-->>Client: HTTP Response (JSON Payload + X-Request-ID)
            end
        end
    end
```

---

## 2. Sepuluh Tahapan Pemrosesan Permintaan Terperinci

### Tahap 1: Penerimaan Jaringan & Protokol ASGI (Granian Runner)
- Klien mengirimkan paket TCP HTTP ke `http://127.0.0.1:8000`.
- Runner Granian 2.8.8 yang ditulis dalam bahasa Rust menerima koneksi secara non-blocking (*asynchronous socket poll*), mengurai header HTTP mentah, dan membungkus permintaan ke dalam format dictionary standar `ASGI scope`.

### Tahap 2: Rantai Middleware Django (Middleware Pipeline)
Permintaan melewati 11 lapisan middleware secara berurutan:
1. `corsheaders.middleware.CorsMiddleware`: Memvalidasi header `Origin`. Jika merupakan permintaan CORS preflight (`OPTIONS`), middleware langsung mengembalikan header yang diizinkan dan kode status 200.
2. `django.middleware.security.SecurityMiddleware`: Menambahkan header proteksi `X-Content-Type-Options: nosniff`.
3. `apps.core.middleware.RequestIDMiddleware`: Memeriksa apakah klien mengirimkan header `X-Request-ID`. Jika tidak ada, middleware membuat ID pelacakan baru dengan format `req-<uuid.hex[:16]>` dan menetapkannya ke properti `request.request_id`.
4. `django.contrib.sessions.middleware.SessionMiddleware`: Menyiapkan sesi jika mengakses rute Django Admin.
5. `django.middleware.common.CommonMiddleware`: Normalisasi URL dan pencegahan akses user-agent berbahaya.
6. `django.middleware.csrf.CsrfViewMiddleware`: Menangani token CSRF untuk permintaan form HTML (dilewati untuk permintaan API bertoken Bearer JWT).
7. `django.contrib.auth.middleware.AuthenticationMiddleware`: Mengaitkan objek user standar jika ada sesi cookie.
8. `django.middleware.clickjacking.XFrameOptionsMiddleware`: Menambahkan header `X-Frame-Options: DENY`.
9. `simple_history.middleware.HistoryRequestMiddleware`: Mengambil user dari sesi/permintaan dan menyimpannya ke memori *thread-local*, sehingga setiap perubahan model ORM otomatis mengetahui siapa pelakunya.
10. `apps.core.middleware.RequestLoggingMiddleware`: Menandai waktu mulai pemrosesan (`time.perf_counter()`).

### Tahap 3: Pemetaan Rute URL (URL Routing & Sub-Routers)
- Berkas [backend/config/urls.py](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/config/urls.py) memetakan rute `/api/` ke objek `config.api.api` (instansi kelas `NinjaAPI`).
- Django Ninja mencocokkan path dan metode HTTP terhadap sub-router terdaftar (`/auth`, `/accounts`, `/master`, `/attendance`, `/student-affairs`, `/administration`, `/reports`, `/audit-logs`).

### Tahap 4: Otentikasi Token JWT & Pemeriksaan Blacklist Redis
- Endpoint terproteksi menggunakan skema otentikasi `auth = JWTAuth()`.
- Token Bearer diekstrak dari header `Authorization: Bearer <token>`.
- Token didekode dan diverifikasi tanda tangan kriptografisnya menggunakan `SECRET_KEY` dan algoritma `HS256`.
- Sistem memeriksa ke Redis apakah token telah masuk daftar pencabutan (*blacklist*) via kunci `jwt_blacklist:<jti>`. Jika koneksi Redis bermasalah, kebijakan *fail-closed* menolak akses guna mencegah ancaman pemakaian token curian.
- Pengguna yang berhasil diverifikasi disematkan ke objek `request.auth`.

### Tahap 5: Otorisasi Peran & Cakupan Objek (RBAC & Scoping Guard)
- Fungsi controller memeriksa peran pengguna menggunakan utilitas `require_roles(actor, ['RoleA', 'RoleB'])`.
- Jika peran tidak terdaftar pada daftar izin, sistem melempar `PermissionDeniedException` (HTTP 403 Forbidden).
- Lapisan logika melakukan validasi objek riil: Guru dipastikan terdaftar mengajar kelas terkait, atau berkas surat dipastikan bukan milik orang lain tanpa wewenang administrasi.

### Tahap 6: Deserialisasi Input & Validasi Skema Pydantic v2
- Django Ninja mengurai request body JSON ke dalam kelas skema Pydantic (contoh: `SaveAttendanceBulkRequest`).
- Pydantic memvalidasi tipe data, panjang string, format tanggal ISO, serta constraint kustom (seperti `date <= today`).
- Jika terdapat kegagalan validasi, `ninja_validation_error_handler` menangkapnya dan menghasilkan respon terstruktur HTTP 422 dengan rincian kolom yang salah.

### Tahap 7: Eksekusi Logika Bisnis (Service / Selector)
- Controller memanggil fungsi spesifik pada `services.py` (untuk operasi mutasi) atau `selectors.py` (untuk operasi pembacaan data).
- Logika bisnis menerapkan aturan sekolah yang ketat: verifikasi tahun akademik aktif, batas waktu koreksi 24 jam, atau penyamaran catatan privasi BK (DEC-TECH-18).

### Tahap 8: Transaksi Basis Data & Kontrol Konkurensi Optimistik
- Mutasi dibungkus dalam blok `@transaction.atomic`.
- Pada mutasi konkurensi (seperti presensi massal atau perubahan status surat), nomor versi diperiksa:
  - Jika `roster_version` saat ini berbeda dari `expected_roster_version` yang dikirim klien, sistem membatalkan transaksi dan melempar HTTP 409 Conflict.
- Jika valid, Django ORM mengeksekusi perintah SQL (`INSERT`, `UPDATE`).
- `django-simple-history` secara otomatis menyisipkan satu baris snapshot ke tabel histori (contoh: `historical_attendances`) lengkap dengan tipe aksi (`+`, `~`, `-`), stempel waktu, dan user ID pelaku.

### Tahap 9: Serialisasi Respon Keluar (Response Serialization)
- Hasil dari lapisan service atau selector dikembalikan ke Django Ninja.
- Ninja menggunakan skema respon Pydantic (contoh: `response={200: AttendanceBulkResponse}`) untuk menyaring field privat, memastikan konsistensi tipe, dan mengonversinya menjadi dictionary Python bersih.
- Dictionary dibungkus dalam `JsonResponse` dengan kode status HTTP yang sesuai (200 OK, 201 Created, dll.).

### Tahap 10: Pemrosesan Egress & Header Respon
- Respon mengalir kembali melalui rantai middleware:
  - `RequestIDMiddleware` menyematkan header `X-Request-ID: req-<uuid>`.
  - `RequestLoggingMiddleware` menghitung selisih waktu (`duration_ms`), mencatat satu baris log terstruktur ke console (`INFO api.request [200] POST /api/attendance/bulk in 42.1ms`), dan mengirimkan respon ke klien.
- Runner Granian menyalurkan paket TCP respon ke peramban peramban klien.
