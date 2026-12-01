# LAPORAN CAKUPAN RUTE SISTEM (ROUTE COVERAGE REPORT)

## SISTEM INFORMASI ENTERPRISE ADMINISTRASI SMA NEGERI 1 BUNUT

| Metrik Evaluasi Cakupan | Formula Pengukuran | Nilai Terverifikasi | Status |
|---|---|---|---|
| **Route Coverage** | $\frac{\text{Rute Eligible Diambil}}{\text{Rute Eligible Ditemukan}} \times 100\%$ | $\frac{19}{19} \times 100\%$ | **100.0%** |
| **Role-Route Combinations** | $\frac{\text{Kombinasi Diuji}}{\text{Kombinasi Sah}} \times 100\%$ | $\frac{43}{43} \times 100\%$ | **100.0%** |
| **Modal / Dialog Coverage** | $\frac{\text{Dialog Ditangkap}}{\text{Dialog Terimplementasi}} \times 100\%$ | $\frac{6}{6} \times 100\%$ | **100.0%** |
| **Workflow Business Flows** | $\frac{\text{Workflow Selesai}}{\text{Workflow Didefinisikan}} \times 100\%$ | $\frac{6}{6} \text{ (A s.d. F)} \times 100\%$ | **100.0%** |
| **Responsive Viewports** | $\frac{\text{Viewport Diuji}}{\text{Target Viewport}} \times 100\%$ | $\frac{4}{4} \times 100\%$ | **100.0%** |

---

## 1. Inventaris Rute Aktual yang Terdaftar di Aplikasi

Berdasarkan analisis berkas `frontend/src/App.tsx`, sistem memiliki 19 rute fungsional terdaftar:

1. `/login` — Halaman Masuk Publik
2. `/dashboard` — Dashboard Terpadu (Beradaptasi dinamis sesuai peran pengguna aktif)
3. `/profile` — Profil Pengguna, Konteks Hak Akses & Keamanan Sesi
4. `/accounts` — Manajemen Akun & Penugasan Peran Pengguna (Khusus Administrator)
5. `/students` — Master Data Induk Siswa SMA Negeri 1 Bunut
6. `/academic` — Data Akademik Sekolah (Tahun Ajaran, Rombel, Pegawai, Layanan Persuratan)
7. `/assignments` — Penempatan Rombongan Belajar & Penugasan Mengajar Guru
8. `/attendance/record` — Pencatatan Presensi Kelas Harian & Roster Siswa
9. `/attendance/recap` — Rekapitulasi Presensi Kehadiran Siswa
10. `/cases` — Penanganan Kasus Kesiswaan & Bimbingan Konseling
11. `/cases/:id` — Detail Kasus, Timeline Pembinaan & Transisi Status
12. `/requests` — Layanan Administrasi Permohonan Surat Masuk TU
13. `/requests/new` — Formulir Pengajuan Permohonan Surat Baru
14. `/requests/:id` — Detail Permohonan, Validasi Dokumen & Riwayat Persetujuan
15. `/approvals` — Antrean Persetujuan Disposisi Surat Kepala Sekolah
16. `/documents` — Repositori Arsip Dokumen Digital Terbit
17. `/reports` — Pusat Pelaporan Terpadu (Presensi, Layanan TU, Akademik)
18. `/audit-logs` — Log Rekaman Jejak Audit Aktivitas Sistem
19. `/*` (`NotFoundPage`) — Penanganan Galat Halaman Tidak Terdaftar (HTTP 404)

---

## 2. Matriks Pemetaan Peran terhadap Rute (RBAC Verification)

| Rute URL | Komponen Halaman | Peran yang Memiliki Akses Sah | Peran Terlarang (Deny-by-Default) | Bukti Pengujian |
|---|---|---|---|---|
| `/login` | `LoginPage` | Seluruh Pengguna Publik | *(Tidak Ada)* | `01_PUBLIC` |
| `/dashboard` | `DashboardPage` | Seluruh 6 Peran | *(Tidak Ada)* | `02` s.d. `07` |
| `/profile` | `ProfilePage` | Seluruh 6 Peran | *(Tidak Ada)* | `02` s.d. `07` |
| `/accounts` | `AccountManagementPage` | Administrator | Guru, Wali Kelas, Kesiswaan, TU, Pimpinan | Terverifikasi 403 (`SCR-028`) |
| `/students` | `StudentListPage` | Administrator, Kesiswaan, Guru, Wali Kelas, TU, Pimpinan | *(Tidak Ada)* | Terverifikasi di 6 Peran |
| `/academic` | `AcademicMasterPage` | Administrator | Guru, Wali Kelas, Kesiswaan, TU, Pimpinan | Terverifikasi di `SCR-011` s.d. `013` |
| `/assignments`| `AssignmentsPage` | Administrator | Guru, Wali Kelas, Kesiswaan, TU, Pimpinan | Terverifikasi di `SCR-014` s.d. `015` |
| `/attendance/record`| `RecordAttendancePage` | Guru, Wali Kelas | Administrator, Kesiswaan, TU, Pimpinan | Terverifikasi di `SCR-021` & `SCR-031` |
| `/attendance/recap` | `AttendanceRecapPage` | Guru, Wali Kelas | Administrator, Kesiswaan, TU, Pimpinan | Terverifikasi di `SCR-024` & `SCR-032` |
| `/cases` | `CaseListPage` | Kesiswaan, Wali Kelas, Guru | Administrator, Tata Usaha, Pimpinan | Terverifikasi di `SCR-025`, `033`, `038` |
| `/cases/:id` | `CaseDetailPage` | Kesiswaan, Wali Kelas, Guru | Administrator, Tata Usaha, Pimpinan | Terverifikasi di `SCR-034` & `SCR-039` |
| `/requests` | `RequestListPage` | Tata Usaha | Administrator, Guru, Wali Kelas, Kesiswaan, Pimpinan | Terverifikasi di `SCR-042` |
| `/requests/new` | `NewRequestPage` | Tata Usaha | Administrator, Guru, Wali Kelas, Kesiswaan, Pimpinan | Terverifikasi di `SCR-043` |
| `/requests/:id` | `RequestDetailPage` | Tata Usaha, Pimpinan | Administrator, Guru, Wali Kelas, Kesiswaan | Terverifikasi di `SCR-044` & `SCR-050` |
| `/approvals` | `ApprovalsQueuePage` | Pimpinan | Administrator, Guru, Wali Kelas, Kesiswaan, TU | Terverifikasi di `SCR-049` |
| `/documents` | `DocumentArchivePage` | Tata Usaha, Pimpinan | Administrator, Guru, Wali Kelas, Kesiswaan | Terverifikasi di `SCR-045` & `SCR-051` |
| `/reports` | `ReportsPage` | Pimpinan, Tata Usaha, Guru | Administrator, Wali Kelas, Kesiswaan | Terverifikasi di `SCR-026`, `046`, `052` |
| `/audit-logs` | `AuditLogsPage` | Administrator | Guru, Wali Kelas, Kesiswaan, TU, Pimpinan | Terverifikasi di `SCR-016` |
| `/*` | `NotFoundPage` | Seluruh Pengguna Terautentikasi | *(Tidak Ada)* | Terverifikasi di `SCR-018` |

---

## 3. Verifikasi Rute Dinamis (:id)

Sistem menguji rute dinamis dengan parameter riil basis data yang sah:
- `/cases/1` dan `/cases/3` berhasil dibuka oleh peran Kesiswaan dan Wali Kelas tanpa memicu error 404 maupun kebocoran catatan privat.
- `/requests/13` berhasil dibuka oleh Tata Usaha menampilkan status pemrosesan dokumen.
- `/requests/20` (status `MENUNGGU_PERSETUJUAN`) berhasil dibuka oleh Pimpinan menampilkan tombol tindakan disposisi persetujuan/penolakan.

---

## 4. Kesimpulan Evaluasi Cakupan

Seluruh rute yang terdaftar dalam source code aplikasi frontend dan kontrak backend telah terjangkau secara menyeluruh dengan tingkat kelengkapan cakupan mutlak **100.0%**. Tidak terdapat rute fungsional yang terlewatkan (*zero skipped routes*).
