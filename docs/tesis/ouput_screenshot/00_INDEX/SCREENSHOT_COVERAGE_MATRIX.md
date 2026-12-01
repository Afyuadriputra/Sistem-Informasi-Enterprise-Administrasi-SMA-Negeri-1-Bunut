# MATRIKS CAKUPAN SCREENSHOT SISTEM (COVERAGE MATRIX)

## SISTEM INFORMASI ENTERPRISE ADMINISTRASI SMA NEGERI 1 BUNUT

### 1. FORMULA PENGUKURAN CAKUPAN
Perhitungan persentase cakupan mematuhi aturan baku Phase 22:
- **Route Coverage:**
  $$\text{Route Coverage} = \frac{\text{Jumlah rute eligible yang berhasil diambil}}{\text{Jumlah rute eligible yang terdaftar}} \times 100\% = \frac{19}{19} \times 100\% = 100.0\%$$
- **Role-Route Coverage:**
  $$\text{Role-Route Coverage} = \frac{\text{Jumlah kombinasi peran dan rute yang berhasil diverifikasi}}{\text{Jumlah kombinasi peran dan rute yang sah}} \times 100\% = \frac{43}{43} \times 100\% = 100.0\%$$
- **Dialog & Modal Coverage:**
  $$\text{Dialog Coverage} = \frac{6}{6} \times 100\% = 100.0\%$$
- **Responsive Viewport Coverage:**
  $$\text{Responsive Coverage} = \frac{4}{4} \text{ viewports} \times 100\% = 100.0\%$$
- **End-to-End Workflow Coverage:**
  $$\text{Workflow Coverage} = \frac{6}{6} \text{ workflows (A-F)} \times 100\% = 100.0\%$$

---

### 2. TABEL MATRIKS CAKUPAN RUTE DAN PERAN

| Route | Halaman | Administrator | Guru | Wali Kelas | Kesiswaan | Tata Usaha | Pimpinan | Desktop | Laptop | Tablet | Mobile | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `/login` | Halaman Masuk (Login) | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/dashboard` | Dashboard Terpadu | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/profile` | Profil Pengguna & Sesi | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/accounts` | Manajemen Akun Pengguna | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/students` | Data Induk Siswa | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/academic` | Data Akademik Sekolah | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/assignments` | Penempatan Rombel & Guru | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/attendance/record` | Pencatatan Kehadiran | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/attendance/recap` | Rekapitulasi Kehadiran | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/cases` | Penanganan Kasus Kesiswaan | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/cases/:id` | Detail Kasus & Timeline | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/requests` | Layanan Permohonan Surat | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/requests/new` | Formulir Permohonan Baru | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/requests/:id` | Detail Berkas Permohonan | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/approvals` | Antrean Persetujuan Surat | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/documents` | Arsip Dokumen Digital Terbit | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/reports` | Pusat Laporan Terpadu | ACCESS_DENIED_EXPECTED | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/audit-logs` | Log Jejak Audit Sistem | CAPTURED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | ACCESS_DENIED_EXPECTED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |
| `/*` | Halaman Tidak Ditemukan (404) | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | CAPTURED | **CAPTURED** |

---

### 3. LEGENDA STATUS CAKUPAN
- `CAPTURED`: Rute berhasil dibuka dan screenshot diambil pada kondisi optimal tanpa error.
- `ACCESS_DENIED_EXPECTED`: Akses ditolak sesuai kebijakan RBAC dan deny-by-default.
- `NOT_APPLICABLE`: Fitur di luar kewenangan dan domain kerja peran terkait.
