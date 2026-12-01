# 03. Arsitektur Sistem & Infrastruktur

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Pola Arsitektur | **Modular Monolith Django Ninja + React TypeScript SPA (Contract-First)** |
| Pengelola | Principal System Architect |

---

## 1. Filosofi & Pola Arsitektur Utama

Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut mengadopsi pola arsitektur **Modular Monolith** di sisi backend dan **Single Page Application (SPA) berbasis Atomic Design** di sisi frontend, yang disatukan melalui pendekatan **Contract-First Parallel Development**.

```mermaid
flowchart TB
    subgraph CLIENT_LAYER ["Klien Peramban Web (Frontend SPA)"]
        BROWSER["Pengguna Peramban Web<br/>(Desktop / Tablet)"]
        REACT_SPA["React 18 SPA + Vite<br/>Atomic Design & Tailwind CSS"]
        AUTH_STORE["Zustand Auth Store<br/>(Memory-Only Tokens)"]
        QUERY_CACHE["TanStack Query Cache<br/>(SWR Data Fetching)"]
        AXIOS_CLIENT["Axios API Client<br/>Single-Flight Refresh & Retry"]
        
        BROWSER --> REACT_SPA
        REACT_SPA --> AUTH_STORE
        REACT_SPA --> QUERY_CACHE
        QUERY_CACHE --> AXIOS_CLIENT
    end

    subgraph NETWORK_BOUNDARY ["Batas Jaringan & Kontrak"]
        OPENAPI["Kontrak REST OpenAPI v1.1.0<br/>(49 Operasi Terstandarisasi)"]
        AXIOS_CLIENT -.->|HTTP JSON / Bearer JWT| OPENAPI
    end

    subgraph BACKEND_MONOLITH ["Backend Modular Monolith (Django Ninja)"]
        ASGI_RUNNER["Granian 2.8.8 ASGI Runner<br/>(Rust-powered, High Concurrency)"]
        
        subgraph MIDDLEWARE_CHAIN ["Rantai Middleware Terpadu"]
            MW_CORS["CorsMiddleware"]
            MW_REQID["RequestIDMiddleware (UUID Tracing)"]
            MW_AUTH["AuthenticationMiddleware"]
            MW_HIST["HistoryRequestMiddleware"]
            MW_LOG["RequestLoggingMiddleware"]
            
            MW_CORS --> MW_REQID --> MW_AUTH --> MW_HIST --> MW_LOG
        end

        subgraph NINJA_ROUTING ["Django Ninja API Gateway"]
            NINJA_CORE["NinjaAPI v1.1.0 Router"]
            EXC_HANDLER["Exception Handlers<br/>(AppException, 422, 409, 500)"]
            SEC_GUARD["Security Guards<br/>(require_roles, Rate Limit)"]
        end

        subgraph DOMAIN_MODULES ["Modul Domain Independen"]
            MOD_ACC["apps.accounts"]
            MOD_MST["apps.master_data"]
            MOD_ATT["apps.attendance"]
            MOD_SA["apps.student_affairs"]
            MOD_ADM["apps.administration"]
            MOD_REP["apps.reports"]
        end

        subgraph LAYERED_PATTERN ["Pola Pemisahan Tanggung Jawab"]
            SCHEMAS["Schemas (Pydantic v2)"]
            SELECTORS["Selectors (Kueri Baca Murni)"]
            SERVICES["Services (Logika Bisnis & Transaksi Atomik)"]
        end

        ASGI_RUNNER --> MIDDLEWARE_CHAIN
        MIDDLEWARE_CHAIN --> NINJA_CORE
        NINJA_CORE --> EXC_HANDLER
        NINJA_CORE --> SEC_GUARD
        SEC_GUARD --> DOMAIN_MODULES
        DOMAIN_MODULES --> SCHEMAS
        DOMAIN_MODULES --> SELECTORS
        DOMAIN_MODULES --> SERVICES
    end

    subgraph INFRASTRUCTURE_STORAGE ["Lapisan Penyimpanan & Infrastruktur"]
        DB_SQLITE["SQLite 3 (WAL Mode)<br/>PRAGMA foreign_keys = ON<br/>(Dev / Test Engine)"]
        DB_PG["PostgreSQL 17<br/>Dual Engine Production Ready"]
        REDIS["Redis 7 (WSL2 Ubuntu)<br/>- Token Blacklist (Fail-Closed)<br/>- Rate Limiting (Fail-Closed)<br/>- Dashboard Cache (Fail-Open)"]
        PRIVATE_STORAGE["Direktori Berkas Privat<br/>(PRIVATE_MEDIA_ROOT)<br/>Di luar web root publik"]
        
        SERVICES --> DB_SQLITE
        SERVICES --> DB_PG
        SERVICES --> REDIS
        SERVICES --> PRIVATE_STORAGE
        SELECTORS --> DB_SQLITE
        SELECTORS --> DB_PG
        SELECTORS --> REDIS
    end
```

### Mengapa Modular Monolith?
1. **Integritas Transaksional Tinggi:** Seluruh transaksi lintas domain (misal pencatatan presensi yang memicu pembaruan audit history, atau penerbitan surat yang memicu pencatatan dokumen fisik) dapat dieksekusi secara atomik dalam satu transaksi basis data lokal (`@transaction.atomic`), mengeliminasi kompleksitas *two-phase commit* atau inkonsistensi data pada arsitektur *microservices*.
2. **Operasional Sederhana untuk Lingkungan Sekolah:** Sekolah tidak memerlukan cluster Kubernetes yang rumit. Sistem dapat dijalankan secara efisien pada server on-premise atau VPS tunggal menggunakan satu runner ASGI Granian berkecepatan tinggi.
3. **Pemisahan Modul Bersih:** Kode dipecah menjadi 7 modul domain terisolasi (`core`, `accounts`, `master_data`, `attendance`, `student_affairs`, `administration`, `reports`). Setiap modul memiliki skema, service, selector, dan router masing-masing tanpa import silang yang melanggar hierarki.

---

## 2. Lapisan Presentasi Klien (Frontend SPA)

Frontend dibangun dengan kerangka kerja modern yang mengutamakan keamanan dan kecepatan interaksi:
- **React 18 & TypeScript:** Memberikan jaminan keamanan tipe (*type safety*) dari ujung ke ujung. Tipe antarmuka API digenerasikan langsung dari spesifikasi OpenAPI via `openapi-typescript` pada [frontend/src/types/api.generated.ts](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/types/api.generated.ts).
- **Zustand Auth Store Berbasis Memori:** Token otentikasi (`access_token` dan `refresh_token`) disimpan murni di memori RAM JavaScript dan **tidak pernah ditulis** ke `localStorage` atau `sessionStorage`. Hal ini memitigasi serangan pencurian sesi melalui *Cross-Site Scripting* (XSS).
- **Axios Interceptor dengan Single-Flight Token Refresh:** Saat permintaan API menerima respon HTTP 401 Unauthorized, client secara otomatis menahan (*queue*) permintaan yang gagal, memanggil endpoint `/api/auth/refresh` sekali secara atomik (*single-flight*), memperbarui token, dan memutar ulang (*replay*) seluruh permintaan tertunda yang bersifat idempoten.
- **Desain Sistem Bertema Institusional:** Antarmuka menerapkan tema resmi *Institutional Navy & Teal* sesuai spesifikasi UID.md, menggunakan kelas utilitas Tailwind CSS yang bersih, responsif dari layar tablet hingga desktop, serta memenuhi standar aksesibilitas WCAG 2.1 Level AA.

---

## 3. Lapisan API & Rantai Middleware Backend

Setiap permintaan HTTP yang masuk melalui Granian ASGI runner diproses melalui urutan middleware berikut sebelum mencapai controller:

| Urutan | Middleware | File Sumber | Tanggung Jawab & Perilaku |
|:---:|---|---|---|
| **1** | `CorsMiddleware` | `corsheaders.middleware` | Memvalidasi origin peramban klien berdasarkan `CORS_ALLOWED_ORIGINS` dan mengekspos header `X-Request-ID`. |
| **2** | `SecurityMiddleware` | `django.middleware.security` | Menegakkan proteksi XSS browser, proteksi MIME-sniffing, dan konfigurasi SSL. |
| **3** | `RequestIDMiddleware` | `apps.core.middleware` | Menetapkan identifier unik `req-<uuid16>` pada setiap permintaan untuk pelacakan jejak (*distributed tracing*) pada log dan respon header. |
| **4** | `SessionMiddleware` | `django.contrib.sessions` | Mendukung penanganan sesi internal Django Admin. |
| **5** | `CommonMiddleware` | `django.middleware.common` | Normalisasi URL (penanganan trailing slash) dan pemfilteran header user agent. |
| **6** | `CsrfViewMiddleware` | `django.middleware.csrf` | Proteksi CSRF untuk endpoint form standar (dilewati untuk API stateless bertoken Bearer JWT). |
| **7** | `AuthenticationMiddleware`| `django.contrib.auth` | Mengaitkan objek `request.user` Django standar jika ada sesi aktif. |
| **8** | `XFrameOptionsMiddleware` | `django.middleware.clickjacking`| Mencegah antarmuka disematkan dalam `<frame>` atau `<iframe>` dari domain luar (anti-clickjacking). |
| **9** | `HistoryRequestMiddleware` | `simple_history.middleware` | Merekam aktor pengguna aktif ke thread-local agar model histori `simple_history` otomatis mencatat siapa pelaku mutasi data. |
| **10** | `RequestLoggingMiddleware` | `apps.core.middleware` | Mencatat durasi pemrosesan permintaan, kode status HTTP, IP klien, dan Request ID ke berkas log terstruktur. |

---

## 4. Lapisan Otorisasi & Logika Bisnis (Service-Selector Pattern)

Backend secara ketat memisahkan operasi baca (*read queries*) dan operasi tulis/mutasi (*write mutations*):

### 4.1. Lapisan Selector (`selectors.py`)
- Bertanggung jawab atas seluruh operasi kueri baca ke basis data.
- Menegakkan filter cakupan data (*object-level scoping*) berdasarkan peran aktor yang memanggil.
- Mengoptimalkan eksekusi kueri ORM menggunakan `select_related` pada relasi *one-to-one* / *foreign key* dan `prefetch_related` pada relasi *many-to-many* untuk mencegah masalah $N+1$ query.
- Menyediakan hasil yang siap diserialisasi ke skema Pydantic tanpa memicu kueri tambahan di luar lapisan selector.

### 4.2. Lapisan Service (`services.py`)
- Bertanggung jawab atas logika bisnis, validasi aturan sekolah, dan mutasi data.
- Membungkus seluruh mutasi yang melibatkan lebih dari satu tabel dalam blok transaksi atomik:
  ```python
  with transaction.atomic():
      # Validasi pra-kondisi
      # Mutasi basis data
      # Pencatatan event riwayat audit
  ```
- Menegakkan kontrol konkurensi optimistik (*optimistic locking*) dengan memeriksa kolom `version` atau `roster_version`. Jika terjadi perbedaan versi saat commit, sistem membatalkan transaksi dan melempar pengecualian `ConcurrencyConflictException` (HTTP 409 Conflict).

---

## 5. Infrastruktur Pendukung & Kebijakan Kegagalan (Failure Policies)

### 5.1. Runner Granian ASGI (Rust-Based)
Backend dieksekusi menggunakan Granian 2.8.8 dengan perintah:
```powershell
backend\.venv\Scripts\granian.exe --interface asginl config.asgi:application --working-dir backend --host 127.0.0.1 --port 8000
```
Granian memberikan konkurensi non-blocking tinggi, latensi sub-milidetik, serta stabilitas memori yang jauh lebih superior dibandingkan server pengembang bawaan Django (`runserver`).

### 5.2. Kebijakan Kegagalan Redis (Redis Failure Policies)
Sistem menggunakan Redis 7 dengan dua kebijakan penanganan kegagalan yang berbeda sesuai tingkat kekritisan:
1. **Fail-Closed (Keamanan Kritis):**
   - *Pencabutan Token (JWT Blacklist):* Jika koneksi ke Redis terputus saat memeriksa status blacklist token pada saat logout atau pembaruan sesi, sistem **wajib menolak akses** atau melakukan verifikasi fallback ke basis data utama guna mencegah pemakaian token yang telah dibatalkan.
   - *Pencegahan Brute-Force (Rate Limiting):* Penghitung batas percobaan login (maksimal 5 kali kegagalan per 60 detik) wajib menolak permintaan jika state pencatatan tidak dapat diakses.
2. **Fail-Open (Performa Non-Kritis):**
   - *Cache Dasbor & Agregasi:* Kueri ringkasan dasbor yang di-cache di Redis (`dashboard:metrics:*`) diatur dengan kebijakan *fail-open*. Jika Redis tidak merespon, selector secara transparan melewati cache (*bypass*) dan mengeksekusi kueri langsung ke basis data tanpa membuat sistem crash.

### 5.3. Penyimpanan Berkas Privat (`PRIVATE_MEDIA_ROOT`)
Berkas lampiran permohonan surat dan dokumen arsip sekolah tidak pernah disimpan pada direktori web statis publik (`STATIC_ROOT` atau media publik). Berkas disimpan pada folder privat yang terisolasi di tingkat sistem berkas:
- **Penamaan Acak:** Berkas fisik dinamai menggunakan UUID v4 (`storage_key.pdf`) tanpa menyertakan nama asli siswa atau identitas sekolah pada nama file fisik.
- **Validasi Magic Bytes:** Saat diunggah, berkas diperiksa integritas tipe MIME-nya berdasarkan byte pembuka berkas (*magic bytes*), bukan sekadar ekstensi nama file.
- **Unduh Terproteksi Otorisasi:** Pengunduhan hanya dapat dilakukan melalui endpoint API `/api/administration/documents/{id}/download` yang memverifikasi token Bearer JWT dan hak akses aktor terhadap permohonan surat terkait.
