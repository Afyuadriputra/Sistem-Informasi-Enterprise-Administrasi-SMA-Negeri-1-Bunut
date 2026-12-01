# 13. Inventori Halaman Web Frontend (Page Inventory)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Total Halaman | **18 Kelompok Layar Aplikasi + 1 Layar Masuk + 1 Layar 404** |
| Acuan Kode Sumber | [frontend/src/pages/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/pages/), [frontend/src/App.tsx](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/App.tsx) |
| Pengelola | Lead Frontend Engineer / QA Lead |

---

## 1. Matriks Ringkasan Seluruh Rute Aplikasi Web

| No | Nama Halaman | Path Rute URL | Berkas Sumber | Peran yang Diizinkan (*Allowed Roles*) | API Utama yang Dipanggil |
|---|---|---|---|---|---|
| **01** | `LoginPage` | `/login` | `src/pages/auth/LoginPage.tsx` | Publik (Belum Login) | `POST /api/auth/login`, `GET /api/auth/me` |
| **02** | `DashboardPage` | `/dashboard` | `src/pages/dashboard/DashboardPage.tsx` | Semua 6 Peran Terautentikasi | `GET /api/reports/dashboard` |
| **03** | `ProfilePage` | `/profile` | `src/pages/profile/ProfilePage.tsx` | Semua 6 Peran Terautentikasi | `GET /api/auth/me` |
| **04** | `AccountManagementPage` | `/accounts` | `src/pages/accounts/AccountManagementPage.tsx` | `Administrator` | `GET/POST/PATCH /api/accounts/users`, `GET /api/accounts/roles` |
| **05** | `StudentListPage` | `/students` | `src/pages/students/StudentListPage.tsx` | Seluruh 6 Peran | `GET /api/master/students`, `POST /api/master/students` |
| **06** | `AcademicMasterPage` | `/academic` | `src/pages/academic/AcademicMasterPage.tsx` | `Administrator` | `GET/POST/PATCH /api/master/academic-years`, `GET/POST /api/master/classes` |
| **07** | `AssignmentsPage` | `/assignments` | `src/pages/assignments/AssignmentsPage.tsx` | `Administrator` | `GET/POST /api/master/assignments`, `GET/POST /api/master/enrollments` |
| **08** | `RecordAttendancePage` | `/attendance/record` | `src/pages/attendance/RecordAttendancePage.tsx`| `Guru`, `Wali Kelas` | `GET /api/attendance/roster`, `POST /api/attendance/bulk` |
| **09** | `AttendanceRecapPage` | `/attendance/recap` | `src/pages/attendance/AttendanceRecapPage.tsx` | `Guru`, `Wali Kelas` | `GET /api/attendance`, `GET /api/reports/attendance.xlsx` |
| **10** | `CaseListPage` | `/cases` | `src/pages/cases/CaseListPage.tsx` | `Kesiswaan`, `Wali Kelas`, `Guru` | `GET /api/student-affairs/cases`, `POST /api/student-affairs/cases` |
| **11** | `CaseDetailPage` | `/cases/:id` | `src/pages/cases/CaseDetailPage.tsx` | `Kesiswaan`, `Wali Kelas`, `Guru` | `GET /api/student-affairs/cases/{id}`, `POST .../transitions` |
| **12** | `RequestListPage` | `/requests` | `src/pages/administration/RequestListPage.tsx` | `Tata Usaha` | `GET /api/administration/requests` |
| **13** | `NewRequestPage` | `/requests/new` | `src/pages/administration/NewRequestPage.tsx` | `Tata Usaha` | `POST /api/administration/requests`, `GET /api/administration/service-types` |
| **14** | `RequestDetailPage` | `/requests/:id` | `src/pages/administration/RequestDetailPage.tsx`| `Tata Usaha`, `Pimpinan` | `GET /api/administration/requests/{id}`, `POST .../documents`, `POST .../transitions` |
| **15** | `ApprovalsQueuePage` | `/approvals` | `src/pages/administration/ApprovalsQueuePage.tsx`| `Pimpinan` | `GET /api/administration/requests?status=MENUNGGU_PERSETUJUAN` |
| **16** | `DocumentArchivePage` | `/documents` | `src/pages/administration/DocumentArchivePage.tsx`| `Tata Usaha`, `Pimpinan` | `GET /api/administration/documents`, `GET .../download` |
| **17** | `ReportsPage` | `/reports` | `src/pages/reports/ReportsPage.tsx` | `Pimpinan`, `Tata Usaha`, `Guru` | `GET /api/reports/attendance.xlsx`, `GET /api/reports/administration.pdf` |
| **18** | `AuditLogsPage` | `/audit-logs` | `src/pages/audit/AuditLogsPage.tsx` | `Administrator` | `GET /api/audit-logs` |
| **19** | `NotFoundPage` | `*` | `src/pages/error/ErrorPages.tsx` | Semua Pengunjung | Tidak ada |

---

## 2. Rincian Dokumentasi Per Halaman

### 2.1. Halaman Masuk (`LoginPage`)
- **Path:** `/login` | **File:** `src/pages/auth/LoginPage.tsx`
- **Tujuan Bisnis:** Verifikasi kredensial pengguna dan inisialisasi sesi token JWT di memori.
- **Komponen Utama:** `AuthLayout`, `Input`, `Button`, `Spinner`.
- **Formulir & Validasi:**
  - `username`: Wajib diisi, minimal 3 karakter.
  - `password`: Wajib diisi, minimal 6 karakter.
- **State Handling:**
  - *Loading:* Tombol masuk menampilkan `Spinner` dan status `disabled`.
  - *Error:* Pesan peringatan merah "Nama pengguna atau kata sandi tidak sesuai" atau "Terlalu banyak percobaan gagal, silakan tunggu 60 detik".

---

### 2.2. Halaman Dasbor Adaptif (`DashboardPage`)
- **Path:** `/dashboard` | **File:** `src/pages/dashboard/DashboardPage.tsx`
- **Tujuan Bisnis:** Menyajikan metrik ringkasan kinerja harian yang terfilter secara otomatis sesuai peran yang sedang aktif.
- **Komponen Utama:** `MetricCard`, `Button`, `StatusBadge`, ikon Lucide (`Users`, `ClipboardCheck`, `AlertCircle`, `FileText`, `CheckCircle2`).
- **Widget Adaptif per Peran:**
  - *Administrator:* Total siswa aktif, total rombel, antrean permohonan surat, tingkat kehadiran sekolah.
  - *Guru / Wali Kelas:* Jumlah rombel penugasan, total siswa diajar, ringkasan kehadiran hari ini, tombol cepat "Catat Kehadiran Hari Ini".
  - *Kesiswaan:* Jumlah siswa aktif, kasus kedisiplinan yang sedang diproses, tingkat kehadiran siswa sekolah.
  - *Tata Usaha:* Total siswa terdaftar, permohonan surat yang membutuhkan pemrosesan, tombol cepat "Buat Permohonan Baru".
  - *Pimpinan:* Indikator merah surat yang menunggu persetujuan (antrean disposisi), total kasus kesiswaan aktif, tingkat kehadiran siswa sekolah hari ini.

---

### 2.3. Halaman Pencatatan Presensi Massal (`RecordAttendancePage`)
- **Path:** `/attendance/record` | **File:** `src/pages/attendance/RecordAttendancePage.tsx`
- **Tujuan Bisnis:** Memungkinkan guru mencatat status kehadiran seluruh siswa dalam satu rombongan belajar secara cepat dan atomik.
- **Komponen Utama:** `DataTable`, `Button`, `StatusBadge`, `ConfirmDialog`.
- **Fitur Interaktif:**
  - Filter tarik-turun rombel (hanya menampilkan rombel yang ditugaskan kepada guru).
  - Pemilih tanggal kalender (dibatasi `date <= hari_ini`).
  - Tombol aksi cepat: *Tandai Semua Hadir* dalam satu klik.
  - Tombol opsi status individual: **Hadir**, **Sakit**, **Izin**, **Alpa**.
  - Deteksi benturan konkurensi (HTTP 409): Jika versi roster berubah, antarmuka memunculkan dialog konfirmasi untuk memuat ulang data terbaru tanpa menimpa data orang lain.

---

### 2.4. Halaman Rekapitulasi Presensi (`AttendanceRecapPage`)
- **Path:** `/attendance/recap` | **File:** `src/pages/attendance/AttendanceRecapPage.tsx`
- **Tujuan Bisnis:** Menampilkan statistik agregat kehadiran siswa per kelas dan per bulan.
- **Fitur:** Filter rentang tanggal, filter rombel, persentase kehadiran per siswa, tombol ekspor langsung ke file Excel (`.xlsx`).

---

### 2.5. Halaman Kasus Kesiswaan & Detail Penanganan (`CaseListPage` & `CaseDetailPage`)
- **Path:** `/cases` dan `/cases/:id` | **File:** `src/pages/cases/*.tsx`
- **Tujuan Bisnis:** Pelaporan kasus kedisiplinan, pencatatan tindakan bimbingan konseling, serta pemantauan linimasa status kasus.
- **Penegakan Privasi (DEC-TECH-18):**
  - Guru BK melihat seluruh catatan tindakan konseling privat.
  - Wali Kelas melihat ringkasan status dan rekomendasi umum pembinaan; rincian privat BK disamarkan secara visual dengan badge proteksi privasi.
- **Aksi Transisi Status:** Tombol *Mulai Penanganan*, tombol *Catat Tindakan*, tombol *Selesaikan Kasus*, dan tombol *Batalkan Kasus*.

---

### 2.6. Halaman Permohonan Surat Tata Usaha (`RequestListPage`, `NewRequestPage`, `RequestDetailPage`)
- **Path:** `/requests`, `/requests/new`, `/requests/:id` | **File:** `src/pages/administration/*.tsx`
- **Tujuan Bisnis:** Perekaman permohonan surat dinas dari siswa/wali, unggah dokumen persyaratan, serta pelacakan alur persetujuan.
- **Fitur Khusus:**
  - Unggah berkas lampiran dengan validasi ekstensi (`.pdf`, `.jpg`, `.png`) dan ukuran maksimal 5 MB.
  - Tautan unduh dokumen privat yang memanggil endpoint terproteksi token.
  - Transisi tahapan permohonan: *Proses Permohonan* -> *Ajukan Persetujuan* -> *Selesaikan Permohonan*.

---

### 2.7. Halaman Antrean Persetujuan Pimpinan (`ApprovalsQueuePage`)
- **Path:** `/approvals` | **File:** `src/pages/administration/ApprovalsQueuePage.tsx`
- **Tujuan Bisnis:** Halaman khusus Kepala Sekolah untuk meninjau surat yang membutuhkan tanda tangan pimpinan secara terpusat.
- **Fitur Khusus:**
  - Otomatis memfilter permohonan berstatus `MENUNGGU_PERSETUJUAN`.
  - Tombol hijau **Setujui**: Menyetujui permohonan secara instan.
  - Tombol merah **Tolak**: Membuka modal dialog yang mewajibkan pengisian alasan penolakan secara tertulis.

---

### 2.8. Halaman Laporan Eksekutif & Unduh Dokumen (`ReportsPage`)
- **Path:** `/reports` | **File:** `src/pages/reports/ReportsPage.tsx`
- **Tujuan Bisnis:** Pusat pengunduhan laporan rekapitulasi resmi sekolah:
  - Laporan Kehadiran Siswa dalam format spreadsheet Excel (`.xlsx`).
  - Laporan Rekapitulasi Pelayanan Persuratan Tata Usaha dalam format PDF resmi bertanda tangan (`.pdf`).

---

### 2.9. Halaman Jejak Audit Sistem (`AuditLogsPage`)
- **Path:** `/audit-logs` | **File:** `src/pages/audit/AuditLogsPage.tsx`
- **Tujuan Bisnis:** Transparansi operasional bagi Administrator untuk melacak seluruh aktivitas login, simpan presensi, mutasi surat, unduh berkas, alamat IP klien, dan Request ID.
