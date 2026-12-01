# 05. Matriks Peran, Izin Akses & Resolusi Multi-Peran

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Acuan Kebijakan | `docs/RBAC_MATRIX.md` (v1.1.0), `PRD.md §8`, `BSD.md §4` |
| Prinsip Otorisasi | **Deny-by-Default & Object-Level Authorization** |

---

## 1. Definisi Enam Peran Fungsional Sistem

Sistem mendefinisikan enam peran resmi yang mencerminkan struktur organisasi dan pembagian kerja riil di SMA Negeri 1 Bunut:

```mermaid
graph TD
    subgraph ROLES_TAXONOMY ["Taksonomi Peran Pengguna"]
        ADMIN["Administrator<br/>Tata Kelola Akun & Master Data"]
        PIMPINAN["Pimpinan (Kepala Sekolah)<br/>Disposisi Persetujuan & Dasbor Eksekutif"]
        TU["Tata Usaha<br/>Persuratan & Dokumen Privat"]
        KESISWAAN["Kesiswaan / Guru BK<br/>Disiplin & Penanganan Konseling Siswa"]
        WALI["Wali Kelas<br/>Pengawasan Rombel & Pembinaan Siswa"]
        GURU["Guru Mata Pelajaran<br/>Presensi Roster Kelas Penugasan"]
    end
```

1. **Administrator:** Pengelola teknis sistem. Bertanggung jawab atas pembuatan akun staf, aktivasi tahun ajaran, pendataan rombel kelas, pendaftaran siswa dan pegawai, penempatan rombel, serta pemantauan log audit sistem. Dibatasi secara mutlak dari membaca rincian konseling privat BK atau mengunduh arsip dokumen persuratan TU tanpa penugasan fungsional.
2. **Guru (Guru Mata Pelajaran):** Tenaga pengajar akademik. Berwenang melihat jadwal kelas penugasannya, mencatat presensi siswa harian pada roster kelas terkait, serta melihat rekapitulasi kehadiran kelas yang diampunya.
3. **Wali Kelas:** Guru yang mendapatkan amanah tambahan mengelola satu rombongan belajar. Memiliki seluruh hak Guru, ditambah wewenang memantau kehadiran siswa rombel binaannya secara penuh, mengoreksi absensi rombelnya (<= 24 jam), serta melihat kasus kedisiplinan dan rekomendasi umum kesiswaan bagi siswa rombel binaannya.
4. **Kesiswaan (termasuk Guru BK):** Pengelola kedisiplinan dan pembinaan karakter siswa. Berwenang mencatat laporan kasus, menangani konseling siswa secara privat, memperbarui tahapan penanganan kasus, serta memantau statistik absensi sekolah.
5. **Tata Usaha (TU):** Pelaksana operasional persuratan dan ketatausahaan sekolah. Berwenang menerima permohonan surat dinas, mengunggah berkas syarat pemohon ke penyimpanan privat, mengajukan draf permohonan ke Kepala Sekolah, mencetak surat resmi fisik, serta mengunduh berkas lampiran pendukung.
6. **Pimpinan (Kepala Sekolah):** Pengambil keputusan tertinggi sekolah. Berwenang meninjau antrean permohonan surat dinas yang membutuhkan tanda tangan pimpinan, menerbitkan disposisi resmi (SETUJUI atau TOLAK dengan catatan tertulis), serta memantau seluruh indikator kinerja utama (*KPI*) sekolah melalui dasbor eksekutif real-time.

---

## 2. Prinsip Pokok Otorisasi & Pemisahan Kewenangan (Separation of Duties)

1. **Deny-by-Default:** Setiap kombinasi tindakan, peran, dan objek yang tidak dinyatakan secara eksplisit sebagai `ALLOWED` dalam kode backend akan ditolak seketika dengan respon **HTTP 403 Forbidden**.
2. **Object-Level Authorization (Cakupan Objek Riil):** Backend tidak hanya memeriksa nama peran pengguna, tetapi memvalidasi relasi aktual objek di basis data:
   - Guru hanya dapat mengakses kelas yang ada di tabel `class_assignments` miliknya.
   - Wali kelas hanya dapat mengakses kasus siswa yang terdaftar di kelas binaannya (`enrollments`).
   - Guru BK hanya dapat membaca catatan privat dari kasus yang menugaskan dirinya (`assigned_to_id = actor.employee_id`).
3. **Pemisahan Tampilan UI vs Otorisasi Server:**
   - Proteksi frontend (`ProtectedRoute`, penyembunyian menu sidebar) berfungsi memberikan pengalaman pengguna yang rapi (*UX convenience*).
   - Penegakan keamanan sejati berada 100% di backend Django Ninja melalui fungsi `require_roles(actor, allowed_roles)` dan validasi kepemilikan objek di lapisan `selectors.py` dan `services.py`.

---

## 3. Algoritma Resolusi Multi-Peran (Multi-Role Additive Union)

Banyak staf sekolah yang memegang peran ganda (contoh umum: seorang Guru senior yang sekaligus menjabat sebagai Wali Kelas X-A atau staf Kesiswaan). Sistem menyelesaikan hak akses peran ganda menggunakan **Algoritma Penggabungan Aditif (Additive Union)**:

$$\text{Effective Permissions} = \bigcup_{r \in \text{User.roles}} \text{Permissions}(r)$$

### Aturan Resolusi:
1. **Hak Akses Bersifat Menambah (*Additive*):** Jika suatu tindakan diizinkan oleh peran A atau peran B untuk objek sasaran, aksi tersebut **diizinkan**. Memiliki peran dengan hak lebih rendah tidak pernah membatalkan wewenang dari peran yang lebih tinggi.
2. **Batas Keamanan Global Mutlak (*Global Boundary Invariance*):** Larangan keamanan mutlak tetap ditegakkan terlepas dari gabungan peran. Contoh: Seorang Administrator yang juga bertindak sebagai Guru tetap dilarang menggunakan akun admin untuk membocorkan berkas konseling pribadi siswa di luar penugasannya.
3. **Penyelarasan Konteks Tampilan:** Pengguna dengan peran ganda dapat berpindah konteks tampilan pada header aplikasi (*Switch Role Context*), namun token otentikasi di backend tetap mengevaluasi totalitas hak sah pengguna secara aditif.

---

## 4. Matriks Lengkap Hak Akses Sistem (RBAC Matrix)

Tabel berikut mencatat seluruh kombinasi hak akses operasional yang diimplementasikan dan diverifikasi dalam sistem:

| Modul | Aksi Bisnis | Role Berwenang | Status Otorisasi | Batas Cakupan Data (*Scope*) | Titik Penegakan Backend (*Enforcement*) | Bukti Implementasi |
|---|---|---|:---:|---|---|---|
| **Auth** | Login Sesi | Publik / Semua Staf | **ALLOWED** | Kredensial mandiri | `apps.accounts.services.authenticate_user` | `test_jwt_security.py` |
| **Auth** | Refresh Sesi | Pengguna Terautentikasi | **ALLOWED** | Sesi aktif mandiri | `apps.accounts.api.auth_refresh` | `test_int_m2_auth.py` |
| **Auth** | Logout Sesi | Pengguna Terautentikasi | **ALLOWED** | Sesi aktif mandiri | `apps.accounts.services.blacklist_token` | `test_int_m2_auth.py` |
| **Accounts**| List / Create User | Administrator | **ALLOWED** | Seluruh pengguna sistem | `apps.accounts.api.accounts_router` (`require_roles`) | `test_accounts.py` |
| **Accounts**| Deactivate User | Administrator | **ALLOWED** | Selain akun diri sendiri | `apps.accounts.services.update_user` | `test_accounts.py` |
| **Accounts**| Akses Akun | Non-Administrator | **DENIED** | Dilarang akses | `require_roles(actor, ['Administrator'])` | `test_rbac_matrix.py` |
| **Master** | List Tahun/Kelas | Semua Pengguna | **ALLOWED** | Seluruh data referensi | `apps.master_data.selectors.list_classes` | `test_master_data.py` |
| **Master** | Mutasi Master | Administrator | **ALLOWED** | Seluruh entitas master | `apps.master_data.services` (CRUD) | `test_master_data.py` |
| **Master** | Mutasi Master | Guru, Wali, TU, Pimpinan | **DENIED** | Dilarang mutasi | `require_roles(actor, ['Administrator'])` | `test_rbac_matrix.py` |
| **Presensi** | Ambil Roster | Guru, Wali Kelas | **ALLOWED** | Rombel penugasan aktif | `apps.attendance.selectors.get_attendance_roster` | `test_attendance.py` |
| **Presensi** | Simpan Massal | Guru, Wali Kelas | **ALLOWED** | Rombel penugasan aktif | `apps.attendance.services.save_attendance_bulk` | `test_int_m4_attendance.py` |
| **Presensi** | Rekap Kelas | Guru, Wali Kelas | **ALLOWED** | Rombel binaan/tugas | `apps.attendance.selectors.get_attendance_recap` | `test_attendance.py` |
| **Presensi** | Rekap Sekolah | Kesiswaan, Pimpinan | **ALLOWED** | Agregat seluruh rombel | `apps.attendance.selectors.get_attendance_recap` | `test_int_m7_reports.py` |
| **Presensi** | Akses Presensi | Tata Usaha, Admin | **DENIED** | Di luar domain TU/Admin | `apps.attendance.api.attendance_router` | `test_rbac_matrix.py` |
| **Kesiswaan**| List Kasus | Kesiswaan, Wali Kelas | **ALLOWED** | Global kesiswaan / rombel wali | `apps.student_affairs.selectors.list_student_cases` | `test_student_affairs.py` |
| **Kesiswaan**| Buat Kasus | Kesiswaan, Wali Kelas | **ALLOWED** | Siswa dalam binaan | `apps.student_affairs.services.create_student_case` | `test_int_m5_affairs.py` |
| **Kesiswaan**| Detail Kasus | Guru BK Penanggung Jawab | **ALLOWED** | Kasus binaan penuh | `apps.student_affairs.selectors.get_student_case_detail` | `test_privacy_dec_tech_18.py`|
| **Kesiswaan**| Detail Kasus | Wali Kelas Siswa Terkait | **ALLOWED** | Ringkasan masked BK | `apps.student_affairs.selectors.get_student_case_detail` | `test_privacy_dec_tech_18.py`|
| **Kesiswaan**| Detail Kasus | Admin, Guru, TU, Pimpinan | **DENIED** | Dilarang akses detail BK | `apps.student_affairs.api.get_case_detail` | `test_privacy_dec_tech_18.py`|
| **Persuratan**| List Permohonan| Tata Usaha | **ALLOWED** | Seluruh antrean surat | `apps.administration.selectors.list_service_requests` | `test_administration.py` |
| **Persuratan**| Antrean Disposisi| Pimpinan | **ALLOWED** | Khusus MENUNGGU_PERSETUJUAN | `apps.administration.selectors.list_service_requests` | `test_int_m6_administration.py`|
| **Persuratan**| Buat Surat | Tata Usaha | **ALLOWED** | Seluruh permohonan | `apps.administration.services.create_service_request`| `test_administration.py` |
| **Persuratan**| Unggah Lampiran| Tata Usaha | **ALLOWED** | Permohonan terkait | `apps.administration.services.upload_request_document`| `test_private_files.py` |
| **Persuratan**| Setujui/Tolak | Pimpinan | **ALLOWED** | Permohonan butuh izin | `apps.administration.services.transition_service_request`| `test_int_m6_administration.py`|
| **Persuratan**| Unduh Privat | Tata Usaha, Pimpinan | **ALLOWED** | Terproteksi otorisasi | `apps.administration.services.get_document_file_path`| `test_private_files.py` |
| **Persuratan**| Unduh Privat | Guru, Siswa, Publik | **DENIED** | Dilarang unduh berkas TU | `require_roles(actor, ['Tata Usaha', 'Pimpinan'])` | `test_private_files.py` |
| **Dasbor** | Metrik Dasbor | Semua Peran | **ALLOWED** | Otomatis terfilter per peran | `apps.reports.selectors.get_dashboard_metrics` | `test_reports.py` |
| **Laporan** | Ekspor Excel/PDF| Guru, Wali, TU, Pimpinan | **ALLOWED** | Sesuai cakupan peran | `apps.reports.services` (Excel & PDF Generators) | `test_reports.py` |
| **Audit** | Baca Log Sistem | Administrator | **ALLOWED** | Seluruh log audit sistem | `apps.reports.selectors.list_audit_logs` | `test_reports.py` |
| **Audit** | Baca Log Sistem | Non-Administrator | **DENIED** | Dilarang akses audit | `require_roles(actor, ['Administrator'])` | `test_rbac_matrix.py` |
