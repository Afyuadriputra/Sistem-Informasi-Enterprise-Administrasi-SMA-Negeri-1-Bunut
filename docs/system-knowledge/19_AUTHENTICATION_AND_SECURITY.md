# 19. Tata Kelola Keamanan, Otentikasi & Privasi Sistem

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Algoritma Sandi | **Argon2id (RFC 9106)** |
| Protokol Token | **Dual JWT (Access 15m, Refresh 7d) + Blacklist Redis Fail-Closed** |
| Standar Privasi | **DEC-TECH-18 (Counseling Privacy Masking)** |
| Pengelola | Lead Application Security Engineer |

---

## 1. Arsitektur Otentikasi & Penyimpanan Token

Sistem menerapkan prinsip *defense-in-depth* untuk melindungi sesi pengguna dari ancaman pencurian kredensial dan serangan *Man-in-the-Middle*:

```mermaid
flowchart TD
    subgraph CLIENT_SECURITY ["Keamanan Klien Peramban"]
        RAM["RAM Memory JavaScript<br/>(Zustand Auth Store)"]
        NO_STORAGE["Dilarang Menulis ke:<br/>localStorage / sessionStorage<br/>(Anti-XSS Token Harvesting)"]
        AXIOS["Axios Interceptor<br/>Single-Flight Refresh Queue"]
        
        RAM -.-> NO_STORAGE
        RAM --> AXIOS
    end

    subgraph NETWORK_SECURITY ["Keamanan Jaringan & Token"]
        JWT_ACCESS["Access Token (15 Menit)<br/>Bearer Header"]
        JWT_REFRESH["Refresh Token (7 Hari)<br/>Rotasi Otomatis saat Dipakai"]
        AXIOS -->|Kirim Token| JWT_ACCESS
    end

    subgraph BACKEND_SECURITY ["Keamanan Backend & Redis"]
        ARGON2["Argon2id Password Hasher<br/>(Memory-Hard, Anti-GPU/ASIC)"]
        REDIS_BL["Redis Blacklist (jwt_blacklist:jti)<br/>*Kebijakan Fail-Closed*"]
        RATE_LIMIT["Rate Limiter (rl:login:ip)<br/>Maksimal 5x Gagal / 60s"]
        
        JWT_ACCESS --> REDIS_BL
        JWT_REFRESH --> REDIS_BL
    end
```

### 1.1. Pengamanan Kata Sandi dengan Argon2id
Sistem menggunakan `django.contrib.auth.hashers.Argon2PasswordHasher` sebagai hasher utama:
- Pemenang kompetisi *Password Hashing Competition* (PHC).
- Bersifat *memory-hard*, memberikan ketahanan maksimal terhadap upaya *brute-force cracking* menggunakan kartu grafis (GPU) atau chip ASIC khusus.

### 1.2. Kebijakan Token di Memori (*Memory-Only Token Storage*)
Berbeda dengan aplikasi web pada umumnya yang menyimpan token di `localStorage` (yang sangat rentan disedot oleh skrip XSS pihak ketiga), sistem ini:
- Menyimpan `access_token` dan `refresh_token` murni dalam variabel memori JavaScript di [frontend/src/lib/api-client.ts](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/lib/api-client.ts).
- Token tidak pernah dapat diakses oleh ekstensi peramban liar atau skrip injeksi.
- Saat pengguna menutup tab atau browser, sesi otomatis bersih seketika.

### 1.3. Rotasi Token & Kebijakan Fail-Closed Redis Blacklist
- Setiap kali endpoint `POST /api/auth/refresh` dipanggil, refresh token lama **langsung dicabut dan dimasukkan ke daftar hitam (*blacklist*)** di Redis (`jwt_blacklist:<jti>`).
- Jika Redis terputus saat memeriksa token, sistem menjalankan kebijakan **fail-closed** (menolak permintaan) demi menjamin token yang telah dicuri atau dibatalkan saat logout tidak dapat disalahgunakan.

---

## 2. Pencegahan Brute-Force & Rate Limiting

Untuk melindungi akun staf sekolah dari serangan tebak kata sandi otomatis:
1. **Aturan:** Maksimal 5 kali kegagalan login dari alamat IP yang sama dalam jendela waktu 60 detik.
2. **Kunci Penghitung:** `rl:login:<client_ip>` dengan TTL 60 detik di Redis.
3. **Respon Pelanggaran:** Sistem mengembalikan respon **HTTP 429 Too Many Requests** dengan header standar:
   ```http
   HTTP/1.1 429 Too Many Requests
   Retry-After: 60
   Content-Type: application/json

   {
     "code": "RATE_LIMIT_EXCEEDED",
     "message": "Terlalu banyak percobaan masuk yang gagal. Silakan coba lagi dalam 60 detik.",
     "details": null,
     "request_id": "req-7a8b9c0d1e2f3a4b"
   }
   ```
4. **Antarmuka Pengguna:** Halaman login menampilkan indikator waktu mundur visual (*countdown timer*) 60 detik dan menonaktifkan tombol submit hingga batas waktu berakhir.

---

## 3. Penyimpanan Berkas Privat & Proteksi Unduh Dokumen

Sistem melarang keras penyimpanan dokumen dinas atau berkas siswa pada direktori publik web (`STATIC_ROOT` atau media web biasa):

```mermaid
flowchart LR
    UPLOAD["Unggah File (Tata Usaha)"] --> VALIDATE{"Validasi Magic Bytes<br/>(.pdf, .jpg, .png) & <= 5 MB"}
    
    VALIDATE -- Tidak Valid --> REJECT["Tolak: HTTP 415 / 422<br/>(Format Berbahaya Ditolak)"]
    VALIDATE -- Valid --> GEN_UUID["Generate UUID Storage Key<br/>(e.g., 9b1deb4d-...pdf)"]
    
    GEN_UUID --> WRITE_FS["Tulis ke PRIVATE_MEDIA_ROOT<br/>(Di Luar Root Web Publik)"]
    WRITE_FS --> SAVE_DB["Simpan Metadata ke Tabel documents"]
    
    DOWNLOAD["Permintaan Unduh File"] --> AUTH_CHECK{"Otorisasi Bearer Token<br/>Peran: TU / Pimpinan"}
    AUTH_CHECK -- Ditolak --> DENY_403["HTTP 403 Forbidden"]
    AUTH_CHECK -- Disetujui --> STREAM["Streaming File Binary<br/>Content-Disposition: attachment"]
```

### 3.1. Validasi Magic Bytes (Deteksi Ekstensi Palsu)
Sistem tidak mempercayai ekstensi nama file yang dikirimkan klien. Backend memeriksa byte pembuka berkas (*magic bytes*):
- File PDF wajib diawali byte `%PDF-`.
- File JPEG wajib diawali byte `FF D8 FF`.
- File PNG wajib diawali byte `89 50 4E 47`.
- Berkas executable (`.exe`, `.sh`, `.bat`, `.php`) ditolak seketika dengan respon HTTP 415 Unsupported Media Type.

### 3.2. Penamaan Berkas Acak Berbasis UUID
Nama asli file (misal: `Surat_Pindah_Budi_001.pdf`) disimpan terpisah di basis data. Berkas fisik di server dinamai menggunakan UUID v4 (`9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d.pdf`), mengeliminasi risiko serangan *directory traversal* (`../`) atau pencarian acak file oleh pihak luar.

---

## 4. Perlindungan Privasi Konseling Kesiswaan (DEC-TECH-18)

Kebijakan **DEC-TECH-18** dirancang khusus untuk mematuhi etika kerahasiaan bimbingan konseling di sekolah:

| Pihak Pengakses | Status Akses | Perilaku Data yang Diterima |
|---|:---:|---|
| **Konselor / Guru BK Ditugaskan** | **FULL ACCESS** | Menerima seluruh kronologi, catatan psikologis siswa, dan tindakan bimbingan secara lengkap. |
| **Wali Kelas Siswa Bersangkutan** | **MASKED ACCESS** | Catatan pribadi konseling otomatis disamarkan di tingkat selector dengan teks: `[CATATAN_TERLINDUNGI_PRIVASI_BK]`. Wali kelas hanya dapat membaca ringkasan pembinaan umum. |
| **Guru Mata Pelajaran Lain** | **DENIED (403)** | Ditolak langsung di tingkat API controller. |
| **Administrator Sistem** | **DENIED (403)** | Dilarang memintas akses ke catatan konseling pribadi tanpa penugasan konselor resmi (*Separation of Duties*). |
| **Pimpinan (Kepala Sekolah)** | **AGREGAT ONLY** | Hanya menerima total angka agregat kasus aktif pada dasbor eksekutif tanpa membaca berkas konseling mentah. |

---

## 5. Header Keamanan & Kontrol Akses Lintas Asal (CORS)

- `X-Frame-Options: DENY`: Mencegah halaman disematkan dalam iframe domain asing (proteksi terhadap serangan *Clickjacking*).
- `X-Content-Type-Options: nosniff`: Mencegah peramban menebak tipe MIME berkas selain yang dideklarasikan server.
- `CORS_ALLOWED_ORIGINS`: Dibatasi secara ketat pada domain klien terpercaya (`http://localhost:3000`, `http://localhost:5173`, `http://127.0.0.1:5173`). Akses wildcard `*` dilarang keras.
- Header `X-Request-ID` diekspos melalui `CORS_EXPOSE_HEADERS` untuk keperluan audit dan penelusuran kesalahan di sisi klien peramban.
