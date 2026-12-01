# 24. Panduan Memulai Pengembang Baru (Developer Onboarding)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Target Pembaca | Pengembang Perangkat Lunak Baru (Human Developer) |
| Waktu Penyiapan | **Kurang dari 10 Menit dari Kloning Awal** |
| Pengelola | Lead Developer / DevOps Engineer |

---

## 1. Prasyarat Sistem & Perangkat Lunak

Sebelum memulai, pastikan komputer kerja Anda telah terpasang perangkat lunak berikut:

1. **Sistem Operasi:** Windows 10/11 (disarankan) atau Linux/macOS.
2. **Python:** Versi **3.12.x** (pastikan opsi *Add python.exe to PATH* dicentang saat instalasi).
3. **Node.js & npm:** Node.js **v20.x** atau **v24.x** (LTS) dan npm **v10.x** / **v11.x**.
4. **Redis 7:** Dijalankan melalui subsistem **WSL2 Ubuntu** (`sudo service redis-server start`) atau kontainer Docker.
5. **Git:** Versi 2.40+.

---

## 2. Panduan Cepat 5 Langkah Menjalankan Aplikasi (Quickstart)

```mermaid
flowchart LR
    S1["1. Kloning Repositori"] --> S2["2. Pasang Dependensi<br/>Python & Node"]
    S2 --> S3["3. Pastikan Redis Aktif<br/>(WSL2 Ubuntu)"]
    S3 --> S4["4. Jalankan Skrip<br/>start-local.ps1"]
    S4 --> S5["5. Buka Web UI<br/>http://localhost:3000"]
```

### Langkah 1: Kloning Repositori
Buka terminal PowerShell pada direktori kerja Anda:
```powershell
git clone <url-repository>
cd "PROJEK istri bg givo"
```

### Langkah 2: Siapkan Virtual Environment Backend
```powershell
python -m venv backend\.venv
backend\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

### Langkah 3: Siapkan Dependensi Frontend
```powershell
npm --prefix frontend install
```

### Langkah 4: Nyalakan Service Redis di WSL2
Pastikan daemon Redis berjalan pada port standar `6379`:
```powershell
wsl -d Ubuntu -- sudo service redis-server start
wsl -d Ubuntu -- redis-cli ping
# Respon yang benar: PONG
```

### Langkah 5: Jalankan Seluruh Sistem dalam Satu Perintah
Eksekusi skrip orkestrasi lokal terpadu yang telah diperkuat:
```powershell
.\scripts\start-local.ps1 -OpenBrowser
```
Skrip ini secara otomatis:
- Memeriksa koneksi soket TCP Redis.
- Menjalankan backend Granian ASGI pada `http://127.0.0.1:8000`.
- Menjalankan frontend Vite dev server pada `http://localhost:3000`.
- Menunggu hingga endpoint `/api/health` merespon HTTP 200 OK.
- Membuka peramban default Anda langsung ke halaman login.

---

## 3. Akun Pengujian & Kredensial Masuk Sistem

Untuk mematuhi standar keamanan, kata sandi akun pengujian lokal disimpan secara terisolasi pada berkas yang diabaikan git:
[docs/guide/ACCOUNTS.local.md](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/docs/guide/ACCOUNTS.local.md)

| Nama Peran | Username Pengujian | Peruntukan Uji Coba |
|---|---|---|
| **Administrator** | `admin` | Konfigurasi akun, master data, tahun akademik, audit log. |
| **Guru Mata Pelajaran** | `guru_matematika` | Pencatatan presensi harian rombel, ekspor absensi Excel. |
| **Wali Kelas** | `walikelas_x1` | Pengawasan rombel binaan, koreksi absensi, pemantauan kasus. |
| **Kesiswaan / BK** | `kesiswaan` | Pencatatan kasus disiplin, konseling BK privat. |
| **Tata Usaha** | `tu_persuratan` | Perekaman permohonan surat dinas, unggah lampiran privat. |
| **Pimpinan (Kepsek)** | `kepala_sekolah` | Dasbor eksekutif sekolah, disposisi persetujuan/penolakan surat. |

---

## 4. Perintah Eksekusi Pengujian Otomatis

Sebelum melakukan push kode atau mengajukan peninjauan, jalankan pengujian berikut:

### 4.1. Menjalankan Pengujian Backend (Pytest)
```powershell
backend\.venv\Scripts\pytest backend\tests -v
```

### 4.2. Menjalankan Pengujian Frontend (Vitest)
```powershell
npm --prefix frontend run test
```

### 4.3. Menjalankan Pemeriksaan Tipe TypeScript
```powershell
npm --prefix frontend run typecheck
```

### 4.4. Menjalankan Pengujian Browser End-to-End (Playwright)
Pastikan backend dan frontend sedang berjalan pada port 8000 dan 3000, lalu jalankan:
```powershell
npm --prefix frontend run test:e2e
```

### 4.5. Menjalankan Seluruh Gerbang Integrasi (Master Integration Suite)
```powershell
backend\.venv\Scripts\python integration\run_all_integration_tests.py
```

---

## 5. Konvensi Pengembangan & Aturan Mutlak Tim

1. **Prinsip Contract-First:** Jangan pernah menambah atau mengubah endpoint API tanpa memperbarui `contracts/openapi.v1.yaml` melalui mekanisme *Contract Change Request* (CCR).
2. **Preservasi Data Seeder:** Dilarang keras mengeksekusi `python manage.py flush` atau menghapus data presensi secara sembarangan. Basis data lokal memuat 11.376 data presensi historis yang esensial bagi pengujian laporan dan tolok ukur performa.
3. **Pencadangan Basis Data Aman:** Jika ingin membuat cadangan data lokal SQLite, gunakan metode aman SQLite WAL Online Backup API:
   ```powershell
   backend\.venv\Scripts\python -c "import sqlite3; s=sqlite3.connect('backend/db.sqlite3'); b=sqlite3.connect('backend/backup.sqlite3'); s.backup(b); b.close(); s.close(); print('Backup selesai aman.')"
   ```
