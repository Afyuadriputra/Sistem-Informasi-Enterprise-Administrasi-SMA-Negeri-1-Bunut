# 10. Kamus Data Sistem (Data Dictionary)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Acuan Spesifikasi | `contracts/database.dbml`, `DBD.md` |
| Total Tabel Terpetakan | **18 Tabel Basis Data & 8 Tipe Enumerasi** |

---

## 1. Kamus Tipe Enumerasi (Enumerations Dictionary)

| Nama Enumerasi | Nilai Sah (*Allowed Values*) | Keterangan Semantik Bisnis |
|---|---|---|
| **GenderEnum** | `LAKI_LAKI`, `PEREMPUAN` | Klasifikasi jenis kelamin resmi siswa dan staf. |
| **StudentStatusEnum** | `AKTIF`, `MUTASI_KELUAR`, `LULUS`, `NONAKTIF` | Keaktifan status akademik kesiswaan. |
| **EmployeeStatusEnum**| `AKTIF`, `CUTI`, `NONAKTIF` | Keaktifan penugasan dinas tenaga pendidik/staf. |
| **ClassAssignmentRoleEnum** | `GURU_MAPEL`, `WALI_KELAS` | Jenis mandat penugasan guru di rombongan belajar. |
| **AttendanceStatusEnum** | `HADIR`, `SAKIT`, `IZIN`, `ALPA` | Status kehadiran presensi siswa pada tanggal berjalan. |
| **CaseStatusEnum** | `BARU`, `DIPROSES`, `SELESAI`, `DIBATALKAN` | Tahapan status penanganan kasus kedisiplinan/BK. |
| **ServiceRequestStatusEnum**| `DIAJUKAN`, `DIPROSES`, `MENUNGGU_PERSETUJUAN`, `DISETUJUI`, `DITOLAK`, `SELESAI` | Tahapan proses permohonan persuratan Tata Usaha. |
| **HistoryTypeEnum** | `+` (Create), `~` (Update), `-` (Delete) | Penanda tipe operasi pada tabel audit simple-history. |

---

## 2. Kamus Tabel Lengkap (18 Tabel)

### 2.1. Tabel `users`
Menyimpan akun kredensial pengguna yang memiliki akses masuk ke sistem web.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID unik akun pengguna. |
| `username` | VarChar(150) | Tidak | - | UNIQUE | NIP pegawai atau nama akun unik staf. |
| `password` | VarChar(128) | Tidak | - | - | Hash kata sandi menggunakan algoritma Argon2id. |
| `is_active` | Boolean | Tidak | True | - | Status keaktifan akun (False jika dinonaktifkan). |
| `is_staff` | Boolean | Tidak | False | - | Akses ke antarmuka administrasi Django. |
| `created_at` | DateTime | Tidak | now() | - | Stempel waktu pendaftaran akun. |
| `updated_at` | DateTime | Tidak | now() | - | Stempel waktu pembaruan profil terakhir. |

---

### 2.2. Tabel `roles`
Katalog enam peran fungsional resmi sekolah.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID peran sistem. |
| `name` | VarChar(50) | Tidak | - | UNIQUE | Nama peran resmi (`Administrator`, `Guru`, dll.). |
| `description` | VarChar(255) | Ya | Null | - | Uraian tanggung jawab operasional peran. |

---

### 2.3. Tabel `user_roles`
Tabel penghubung banyak-ke-banyak (*many-to-many*) antara pengguna dan perannya.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `user_id` | BigInt | Tidak | - | FK -> `users.id` (CASCADE) | ID akun pengguna terkait. |
| `role_id` | BigInt | Tidak | - | FK -> `roles.id` (CASCADE) | ID peran yang diberikan. |
| *PK Gabungan* | - | Tidak | - | `(user_id, role_id)` | Mencegah duplikasi peran pada pengguna yang sama. |

---

### 2.4. Tabel `activity_logs`
Merekam jejak audit aktivitas pengguna untuk akuntabilitas dan investigasi keamanan.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID log aktivitas. |
| `actor_id` | BigInt | Ya | Null | FK -> `users.id` (SET_NULL) | Pengguna pelaku aktivitas (Null jika sistem). |
| `action` | VarChar(100) | Tidak | - | Index komposit | Aksi: `LOGIN_SUCCESS`, `RECORD_ATTENDANCE`, dll. |
| `resource_type`| VarChar(50) | Tidak | - | - | Modul/entitas sasaran (`attendance`, `cases`, dll.). |
| `resource_id` | VarChar(50) | Ya | Null | - | ID record objek sasaran yang dimutasi. |
| `request_id` | VarChar(50) | Ya | Null | Index | Request ID pelacakan observability (`req-uuid`). |
| `ip_address` | VarChar(45) | Ya | Null | - | Alamat IP klien peramban. |
| `metadata` | TextField | Ya | Null | - | Cuplikan data JSON non-sensitif pendukung. |
| `created_at` | DateTime | Tidak | now() | Index | Waktu transaksi dilakukan. |

---

### 2.5. Tabel `employees`
Biodata tenaga pendidik dan tenaga kependidikan sekolah.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID unik pegawai. |
| `user_id` | BigInt | Ya | Null | FK -> `users.id` (UNIQUE, SET_NULL) | Akun web pegawai jika memiliki hak akses login. |
| `nip` | VarChar(30) | Ya | Null | UNIQUE | Nomor Induk Pegawai resmi. |
| `name` | VarChar(150) | Tidak | - | Index | Nama lengkap beserta gelar akademik. |
| `phone` | VarChar(20) | Ya | Null | - | Nomor kontak/WhatsApp dinas. |
| `status` | VarChar(20) | Tidak | 'AKTIF' | EmployeeStatusEnum | Status kepegawaian (`AKTIF`, `CUTI`, `NONAKTIF`). |
| `created_at` | DateTime | Tidak | now() | - | Waktu data pegawai ditambahkan. |
| `updated_at` | DateTime | Tidak | now() | - | Waktu data diperbarui terakhir kali. |

---

### 2.6. Tabel `academic_years`
Periode tahun ajaran sekolah.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID tahun ajaran. |
| `name` | VarChar(50) | Tidak | - | UNIQUE | Nama tahun akademik (contoh: `2026/2027`). |
| `start_date` | Date | Tidak | - | - | Tanggal awal tahun ajaran. |
| `end_date` | Date | Tidak | - | - | Tanggal akhir tahun ajaran (`> start_date`). |
| `is_active` | Boolean | Tidak | False | Index | Hanya 1 record yang berstatus True aktif. |
| `created_at` | DateTime | Tidak | now() | - | Waktu pencatatan. |
| `updated_at` | DateTime | Tidak | now() | - | Waktu pembaruan. |

---

### 2.7. Tabel `school_classes`
Daftar rombongan belajar (rombel) pada tahun ajaran aktif.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID unik rombel kelas. |
| `academic_year_id` | BigInt | Tidak | - | FK -> `academic_years.id` (PROTECT) | Tahun ajaran pelaksanaan rombel. |
| `name` | VarChar(50) | Tidak | - | Komposit UNIQUE | Nama rombel (contoh: `X-1`, `XI-MIPA-1`). |
| `level` | Integer | Tidak | - | - | Tingkat kelas (10, 11, atau 12). |
| `created_at` | DateTime | Tidak | now() | - | Waktu pembuatan rombel. |
| `updated_at` | DateTime | Tidak | now() | - | Waktu pembaruan. |

---

### 2.8. Tabel `students`
Data induk kesiswaan SMA Negeri 1 Bunut.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID unik siswa. |
| `student_number`| VarChar(30) | Tidak | - | UNIQUE, Index | Nomor Induk Siswa lokal / NISN unik. |
| `name` | VarChar(150) | Tidak | - | Index | Nama lengkap siswa sesuai ijazah. |
| `gender` | VarChar(20) | Tidak | - | GenderEnum | Jenis kelamin (`LAKI_LAKI` / `PEREMPUAN`). |
| `status` | VarChar(20) | Tidak | 'AKTIF' | StudentStatusEnum | Status keaktifan siswa. |
| `created_at` | DateTime | Tidak | now() | - | Waktu pendaftaran siswa. |
| `updated_at` | DateTime | Tidak | now() | - | Waktu pembaruan. |

---

### 2.9. Tabel `enrollments`
Mencatat riwayat penempatan siswa ke rombongan belajar.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID riwayat enrollment. |
| `student_id` | BigInt | Tidak | - | FK -> `students.id` (PROTECT) | Siswa terdaftar. |
| `school_class_id` | BigInt | Tidak | - | FK -> `school_classes.id` (PROTECT) | Rombel tempat siswa ditempatkan. |
| `start_date` | Date | Tidak | - | - | Tanggal mulai masuk rombel. |
| `end_date` | Date | Ya | Null | - | Tanggal selesai (Null jika masih aktif). |
| `created_at` | DateTime | Tidak | now() | - | Waktu penempatan. |

---

### 2.10. Tabel `class_assignments`
Penugasan guru mata pelajaran atau wali kelas pada rombel tertentu.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID penugasan. |
| `employee_id` | BigInt | Tidak | - | FK -> `employees.id` (PROTECT) | Pegawai/guru yang ditugaskan. |
| `school_class_id`| BigInt | Tidak | - | FK -> `school_classes.id` (PROTECT) | Rombel target penugasan. |
| `role` | VarChar(30) | Tidak | 'GURU_MAPEL'| ClassAssignmentRoleEnum | Peran (`GURU_MAPEL` atau `WALI_KELAS`). |
| `start_date` | Date | Tidak | - | - | Tanggal mulai penugasan. |
| `end_date` | Date | Ya | Null | - | Tanggal berakhir (Null jika aktif). |
| `created_at` | DateTime | Tidak | now() | - | Waktu penugasan. |

---

### 2.11. Tabel `attendances`
Catatan absensi harian per siswa pada setiap rombel.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID catatan presensi. |
| `student_id` | BigInt | Tidak | - | FK -> `students.id` (PROTECT) | Siswa yang diabsen. |
| `school_class_id`| BigInt | Tidak | - | FK -> `school_classes.id` (PROTECT) | Kelas tempat absensi berlangsung. |
| `date` | Date | Tidak | - | Index | Tanggal kalender absensi. |
| `status` | VarChar(20) | Tidak | 'HADIR' | AttendanceStatusEnum | Status (`HADIR`, `SAKIT`, `IZIN`, `ALPA`). |
| `note` | VarChar(255) | Ya | '' | - | Alasan sakit/izin atau keterangan tambahan. |
| `recorded_by_id` | BigInt | Tidak | - | FK -> `users.id` (PROTECT) | Guru/petugas pencatat absensi. |
| `created_at` | DateTime | Tidak | now() | - | Waktu pertama kali diinput. |
| `updated_at` | DateTime | Tidak | now() | - | Waktu koreksi terakhir. |
| *Komposit Unik*| - | Tidak | - | `(student, class, date)` | 1 record per siswa per kelas per hari. |

---

### 2.12. Tabel `historical_attendances`
Tabel audit otomatis yang dikelola `django-simple-history` untuk merekam snapshot setiap mutasi presensi.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `history_id` | BigAutoField | Tidak | Auto | Primary Key | ID riwayat mutasi. |
| `id` | BigInt | Tidak | - | Index | ID referensi dari tabel `attendances`. |
| `student_id` | BigInt | Tidak | - | - | ID siswa bersangkutan. |
| `school_class_id`| BigInt | Tidak | - | - | ID rombel bersangkutan. |
| `date` | Date | Tidak | - | - | Tanggal presensi. |
| `status` | VarChar(20) | Tidak | - | - | Nilai status kehadiran saat mutasi terjadi. |
| `note` | VarChar(255) | Ya | Null | - | Catatan keterangan saat mutasi terjadi. |
| `recorded_by_id` | BigInt | Tidak | - | - | ID pembuat data awal. |
| `history_user_id`| BigInt | Ya | Null | FK -> `users.id` | Aktor yang melakukan aksi create/update/delete. |
| `history_date` | DateTime | Tidak | now() | Index | Stempel waktu pasti mutasi terjadi. |
| `history_type` | VarChar(1) | Tidak | - | HistoryTypeEnum | `+` (Create), `~` (Update), `-` (Delete). |

---

### 2.13. Tabel `student_cases`
Pencatatan kasus kedisiplinan dan pembinaan konseling kesiswaan.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID unik kasus kesiswaan. |
| `student_id` | BigInt | Tidak | - | FK -> `students.id` (PROTECT) | Siswa yang dilaporkan. |
| `title` | VarChar(200) | Tidak | - | - | Judul ringkas perihal kasus. |
| `summary` | TextField | Tidak | - | - | Uraian masalah dan kronologi awal. |
| `status` | VarChar(30) | Tidak | 'BARU' | CaseStatusEnum | Status kasus (`BARU`, `DIPROSES`, dll.). |
| `assigned_to_id` | BigInt | Ya | Null | FK -> `employees.id` (SET_NULL) | Staf kesiswaan/guru BK penanggung jawab. |
| `version` | Integer | Tidak | 1 | - | Kolom kontrol konkurensi optimistik. |
| `created_at` | DateTime | Tidak | now() | Index komposit | Waktu pelaporan kasus. |
| `updated_at` | DateTime | Tidak | now() | - | Waktu pembaruan status. |

---

### 2.14. Tabel `case_events`
Linimasa kronologi tindakan pembinaan kasus kesiswaan.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID tindakan kasus. |
| `case_id` | BigInt | Tidak | - | FK -> `student_cases.id` (CASCADE) | Kasus kesiswaan terkait. |
| `action` | VarChar(100) | Tidak | - | - | Aksi: `MULAI_PENANGANAN`, `CATAT_TINDAKAN`, dll. |
| `initial_status` | VarChar(30) | Tidak | - | CaseStatusEnum | Status kasus sebelum aksi dieksekusi. |
| `final_status` | VarChar(30) | Tidak | - | CaseStatusEnum | Status kasus setelah aksi dieksekusi. |
| `note` | TextField | Tidak | - | - | Catatan penanganan atau konseling BK. |
| `actor_id` | BigInt | Tidak | - | FK -> `users.id` (PROTECT) | Petugas eksekutor tindakan. |
| `created_at` | DateTime | Tidak | now() | - | Waktu tindakan dicatat. |

---

### 2.15. Tabel `service_types`
Katalog jenis permohonan surat administrasi Tata Usaha.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID jenis layanan. |
| `code` | VarChar(30) | Tidak | - | UNIQUE | Kode unik (contoh: `SURAT_KETERANGAN_AKTIF`). |
| `name` | VarChar(100) | Tidak | - | - | Nama resmi layanan persuratan. |
| `description` | TextField | Ya | Null | - | Penjelasan dan persyaratan dokumen. |
| `requires_approval` | Boolean | Tidak | True | - | Apakah wajib disetujui Kepala Sekolah. |
| `is_active` | Boolean | Tidak | True | - | Status ketersediaan layanan. |
| `created_at` | DateTime | Tidak | now() | - | Waktu pembuatan master layanan. |
| `updated_at` | DateTime | Tidak | now() | - | Waktu pembaruan. |

---

### 2.16. Tabel `service_requests`
Berkas permohonan surat dinas sekolah.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID permohonan surat. |
| `request_number`| VarChar(50) | Tidak | - | UNIQUE, Index | Nomor unik registrasi surat dinas. |
| `service_type_id`| BigInt | Tidak | - | FK -> `service_types.id` (PROTECT) | Kategori surat yang diajukan. |
| `applicant_name`| VarChar(150) | Tidak | - | - | Nama lengkap orang yang memohon. |
| `applicant_phone`| VarChar(20) | Ya | Null | - | Nomor kontak telepon/WhatsApp pemohon. |
| `student_id` | BigInt | Ya | Null | FK -> `students.id` (PROTECT) | Siswa terkait (jika surat atas nama siswa). |
| `purpose` | TextField | Tidak | - | - | Alasan/keperluan pengajuan surat. |
| `status` | VarChar(30) | Tidak | 'DIAJUKAN' | ServiceRequestStatusEnum | Tahapan status permohonan. |
| `created_by_id` | BigInt | Tidak | - | FK -> `users.id` (PROTECT) | Petugas TU yang menginput permohonan. |
| `version` | Integer | Tidak | 1 | - | Kolom kontrol konkurensi optimistik. |
| `created_at` | DateTime | Tidak | now() | Index komposit | Waktu permohonan diajukan. |
| `updated_at` | DateTime | Tidak | now() | - | Waktu pembaruan status. |

---

### 2.17. Tabel `service_events`
Linimasa tahapan pemrosesan dan disposisi surat permohonan.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID event persuratan. |
| `request_id` | BigInt | Tidak | - | FK -> `service_requests.id` (CASCADE) | Permohonan surat terkait. |
| `action` | VarChar(100) | Tidak | - | - | Aksi: `PROSES`, `AJUKAN_PERSETUJUAN`, `SETUJUI`, `TOLAK`, `SELESAIKAN`. |
| `initial_status`| VarChar(30) | Tidak | - | ServiceRequestStatusEnum | Status sebelum mutasi. |
| `final_status` | VarChar(30) | Tidak | - | ServiceRequestStatusEnum | Status setelah mutasi. |
| `note` | TextField | Ya | Null | - | Catatan petugas atau alasan penolakan pimpinan. |
| `actor_id` | BigInt | Tidak | - | FK -> `users.id` (PROTECT) | Aktor pengubah status. |
| `created_at` | DateTime | Tidak | now() | - | Waktu event dicatat. |

---

### 2.18. Tabel `documents`
Metadata berkas fisik lampiran permohonan surat yang tersimpan di direktori privat.
| Kolom | Tipe Data | Null | Default | Relasi / Constraint | Keterangan Bisnis |
|---|---|:---:|---|---|---|
| `id` | BigAutoField | Tidak | Auto | Primary Key | ID dokumen lampiran. |
| `request_id` | BigInt | Tidak | - | FK -> `service_requests.id` (CASCADE) | Permohonan pemilik berkas. |
| `storage_key` | VarChar(100) | Tidak | - | UNIQUE, Index | UUID acak nama berkas di `PRIVATE_MEDIA_ROOT`. |
| `original_filename` | VarChar(255) | Tidak | - | - | Nama asli berkas saat diunggah pemohon. |
| `mime_type` | VarChar(100) | Tidak | - | - | MIME type valid berdasarkan *magic bytes*. |
| `file_size` | Integer | Tidak | - | - | Ukuran berkas dalam bytes (maksimal 5 MB). |
| `uploaded_by_id` | BigInt | Tidak | - | FK -> `users.id` (PROTECT) | Petugas yang mengunggah berkas. |
| `created_at` | DateTime | Tidak | now() | - | Waktu berkas diunggah. |
