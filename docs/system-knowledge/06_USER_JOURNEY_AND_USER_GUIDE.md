# 06. Panduan Pengguna & Perjalanan Peran (User Journey)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Sasaran Pengguna | Administrator, Guru, Wali Kelas, Kesiswaan, Tata Usaha, Pimpinan |
| Pengelola | Lead Technical Writer / System Analyst |

---

## 1. Panduan Masuk Sistem & Otentikasi Terpadu

Seluruh pengguna mengakses sistem melalui peramban web modern pada alamat:
[http://localhost:3000/login](http://localhost:3000/login)

```mermaid
journey
    title Alur Pengalaman Masuk & Sesi Pengguna
    section Masuk Sistem
      Buka URL Login: 5: Pengguna
      Input Username & Password: 4: Pengguna
      Tekan Tombol "Masuk ke Sistem": 5: Pengguna
    section Evaluasi Sesi
      Verifikasi Kredensial & Argon2: 5: Sistem
      Pemeriksaan Rate Limit Brute-Force: 5: Sistem
      Penerbitan Sepasang Token JWT: 5: Sistem
    section Masuk Dasbor
      Pengalihan Otomatis Berdasarkan Peran: 5: Pengguna
      Pemuatan Widget Dasbor Real-Time: 5: Pengguna
```

### Prosedur Masuk Sistem:
1. Buka peramban (Google Chrome, Mozilla Firefox, atau Microsoft Edge).
2. Masukkan **Nama Pengguna / NIP** pada kolom *Username*.
3. Masukkan **Kata Sandi** pada kolom *Password*.
4. Klik tombol **Masuk ke Sistem**.
5. Sistem secara otomatis mengarahkan pengguna ke dasbor peran yang sesuai.
6. *Catatan Keamanan:* Jika terjadi 5 kali kegagalan kata sandi secara berurutan, sistem menahan akun selama 60 detik (*Rate Limit Exceeded*). Tunggu hingga waktu mundur selesai sebelum mencoba kembali.

---

## 2. Perjalanan Pengguna Berdasarkan Peran (Role Journeys)

### 2.1. Peran: Guru Mata Pelajaran (Daily Attendance Journey)
Fokus harian: Mencatat kehadiran siswa pada kelas jam pelajarannya secara cepat dan akurat.

```mermaid
flowchart LR
    G_LOGIN[1. Login Akun Guru] --> G_DASH[2. Lihat Dasbor Guru]
    G_DASH --> G_RECORD[3. Klik 'Catat Kehadiran Hari Ini']
    G_RECORD --> G_SELECT[4. Pilih Rombel & Tanggal]
    G_SELECT --> G_CHECK[5. Tandai Hadir/Sakit/Izin/Alpa]
    G_CHECK --> G_SUBMIT[6. Klik 'Simpan Presensi']
    G_SUBMIT --> G_RECAP[7. Periksa Rekap Kelas & Unduh Excel]
```

1. **Langkah 1:** Guru melakukan login dan diarahkan ke [http://localhost:3000/dashboard](http://localhost:3000/dashboard). Dasbor menampilkan kartu kelas penugasan dan tombol cepat *Catat Kehadiran Hari Ini*.
2. **Langkah 2:** Klik menu **Presensi Siswa > Catat Presensi** (`/attendance/record`).
3. **Langkah 3:** Pilih rombongan belajar (misal: *XI-MIPA-1*) dan pastikan tanggal terisi hari ini. Sistem memuat seluruh siswa aktif beserta status default *Hadir*.
4. **Langkah 4:** Untuk siswa yang berhalangan, klik tombol status:
   - **S (Sakit):** Wajib mengisi ringkasan surat dokter pada kolom catatan.
   - **I (Izin):** Mengisi alasan izin dari orang tua/wali siswa.
   - **A (Alpa):** Siswa tidak hadir tanpa keterangan sah.
5. **Langkah 5:** Klik tombol **Simpan Presensi**. Transaksi dieksekusi secara atomik dalam waktu < 500 ms.
6. **Langkah 6:** Guru dapat membuka menu **Rekapitulasi Presensi** (`/attendance/recap`) untuk memantau tren kehadiran siswa per bulan dan mengklik tombol **Ekspor Excel (.xlsx)** untuk arsip pribadi.

---

### 2.2. Peran: Wali Kelas (Homeroom Oversight Journey)
Fokus harian: Pengawasan holistik siswa rombongan belajar binaannya, koreksi kehadiran, dan pembinaan.

1. **Langkah 1:** Login sebagai Wali Kelas. Dasbor menampilkan ringkasan persentase kehadiran kelas binaan hari ini serta jumlah kasus kesiswaan aktif.
2. **Langkah 2 (Koreksi Presensi):** Jika ada siswa yang terlambat membawa surat izin susulan, Wali Kelas membuka `/attendance/record`, memilih kelas binaannya, mengubah status siswa, dan mengisikan alasan koreksi. Sistem mengizinkan koreksi hingga kurun waktu 24 jam.
3. **Langkah 3 (Pengawasan Kasus Siswa):** Wali Kelas membuka menu **Kasus Kesiswaan** (`/cases`). Sistem menampilkan daftar kasus kedisiplinan yang melibatkan siswa dari kelas binaannya.
4. **Langkah 4 (Tinjau Rekomendasi BK):** Buka rincian kasus (`/cases/:id`). Wali Kelas dapat membaca kronologi umum dan *rekomendasi pembinaan*, sementara rincian konseling pribadi tetap terlindungi sensor privasi BK.

---

### 2.3. Peran: Staf Kesiswaan & Guru BK (Student Affairs Journey)
Fokus harian: Penanganan kedisiplinan, bimbingan konseling pribadi, dan pembinaan karakter siswa.

```mermaid
flowchart TD
    SA_START[1. Buka Menu Kasus Kesiswaan] --> SA_NEW[2. Klik 'Catat Kasus Baru']
    SA_NEW --> SA_FORM[3. Pilih Siswa, Input Judul & Ringkasan Kejadian]
    SA_FORM --> SA_SAVE[4. Simpan Kasus (Status: BARU)]
    SA_SAVE --> SA_ASSIGN[5. Mulai Penanganan (Status: DIPROSES)]
    SA_ASSIGN --> SA_ACTION[6. Input Tindakan Konseling & Bimbingan Privat]
    SA_ACTION --> SA_CLOSE[7. Selesaikan Kasus (Status: SELESAI) / Batalkan]
```

1. **Langkah 1:** Buka menu **Kesiswaan > Daftar Kasus** (`/cases`).
2. **Langkah 2:** Klik tombol **Catat Kasus Baru**. Cari nama siswa menggunakan Nomor Induk Siswa (NIS) atau nama lengkap.
3. **Langkah 3:** Masukkan judul kasus dan ringkasan kronologi kejadian, lalu klik **Simpan Kasus**. Status kasus terbit sebagai `BARU`.
4. **Langkah 4:** Pada halaman rincian kasus (`/cases/:id`), petugas kesiswaan mengklik **Mulai Penanganan** (status berubah menjadi `DIPROSES`).
5. **Langkah 5 (Konseling Privat):** Petugas BK memasukkan uraian tindakan bimbingan konseling pada formulir *Catat Tindakan*. Catatan ini disimpan di basis data dan dilindungi dari pihak luar.
6. **Langkah 6:** Setelah siswa menunjukkan perubahan perilaku positif dan solusi tercapai, klik tombol **Selesaikan Kasus** dengan mencantumkan kesimpulan penutupan kasus.

---

### 2.4. Peran: Staf Tata Usaha (Administration & Letters Journey)
Fokus harian: Pelayanan persuratan dinas, penerimaan berkas permohonan siswa/wali, dan penyerahan surat resmi.

```mermaid
flowchart TD
    TU_REQ[1. Buka Menu 'Permohonan Baru'] --> TU_INPUT[2. Pilih Jenis Layanan Surat & Data Pemohon]
    TU_INPUT --> TU_SAVE[3. Simpan Permohonan (Status: DIAJUKAN)]
    TU_SAVE --> TU_UPLOAD[4. Unggah Berkas Persyaratan (PDF/Gambar)]
    TU_UPLOAD --> TU_VERIF[5. Verifikasi & Klik 'Ajukan ke Pimpinan']
    TU_VERIF --> TU_WAIT[6. Menunggu Persetujuan Kepala Sekolah]
    TU_WAIT --> TU_PRINT[7. Surat Disetujui -> Cetak & Serahkan Dokumen Fisik]
    TU_PRINT --> TU_DONE[8. Klik 'Selesaikan Permohonan' (Status: SELESAI)]
```

1. **Langkah 1:** Buka menu **Persuratan TU > Buat Permohonan** (`/requests/new`).
2. **Langkah 2:** Pilih jenis surat (contoh: *Surat Keterangan Aktif Siswa*), masukkan nama pemohon, nomor telepon, pilih data siswa, dan ketikkan keperluan surat.
3. **Langkah 3:** Klik **Buat Permohonan**. Nomor permohonan resmi digenerasikan otomatis oleh sistem.
4. **Langkah 4:** Pada bagian lampiran berkas, klik **Pilih Berkas** untuk mengunggah dokumen persyaratan (maksimal 5 MB, format PDF/JPG/PNG). Berkas fisik otomatis diamankan ke direktori privat backend.
5. **Langkah 5:** Klik tombol **Proses Permohonan** (`DIPROSES`), lalu klik **Ajukan Persetujuan**. Status berubah menjadi `MENUNGGU_PERSETUJUAN`.
6. **Langkah 6:** Setelah Kepala Sekolah memberikan persetujuan, staf TU mencetak surat bertanda tangan pimpinan, menyerahkannya kepada siswa/wali murid, dan mengklik **Selesaikan Permohonan** (`SELESAI`).

---

### 2.5. Peran: Pimpinan / Kepala Sekolah (Executive Approval Journey)
Fokus harian: Pengambilan keputusan strategis, persetujuan disposisi surat dinas, dan pengawasan mutu sekolah.

```mermaid
flowchart LR
    P_DASH[1. Dasbor Eksekutif] --> P_QUEUE[2. Buka 'Antrean Persetujuan']
    P_QUEUE --> P_REVIEW[3. Telaah Berkas & Surat Pemohon]
    P_REVIEW --> P_DECIDE{"Disposisi Pimpinan"}
    P_DECIDE -- Setuju --> P_APP[4. Klik 'Setujui Permohonan']
    P_DECIDE -- Tolak --> P_REJ[4. Klik 'Tolak' + Alasan Tertulis]
    P_APP --> P_EXP[5. Unduh Laporan Eksekutif PDF]
    P_REJ --> P_EXP
```

1. **Langkah 1:** Login sebagai Pimpinan. Dasbor eksekutif menyajikan metrik makro:
   - Tingkat kehadiran siswa hari ini (persentase hadir dan total siswa hadir).
   - Jumlah kasus kedisiplinan kesiswaan yang sedang berjalan.
   - Indikator antrean surat dinas yang mendesak untuk ditandatangani.
2. **Langkah 2:** Klik menu **Antrean Persetujuan** (`/approvals`). Sistem hanya menampilkan surat berstatus `MENUNGGU_PERSETUJUAN`.
3. **Langkah 3:** Klik permohonan untuk meninjau rincian pemohon, tujuan surat, dan tautan dokumen persyaratan yang terunggah.
4. **Langkah 4 (Disposisi):**
   - Jika dokumen telah lengkap dan sah: Klik tombol hijau **Setujui Permohonan**.
   - Jika berkas kurang atau tujuan tidak relevan: Klik tombol merah **Tolak Permohonan**, lalu ketikkan alasan penolakan pada kotak dialog (wajib diisi agar staf TU dapat memberitahukan pemohon).
5. **Langkah 5:** Buka menu **Laporan & Arsip** (`/reports`) untuk mengunduh laporan bulanan administrasi dalam format PDF resmi bertanda tangan digital.

---

### 2.6. Peran: Administrator Sistem (System Admin Journey)
Fokus harian: Keandalan infrastruktur, pemeliharaan data induk, manajemen akun pengguna, dan audit kepatuhan.

1. **Langkah 1:** Buka menu **Kelola Akun** (`/accounts`). Administrator dapat menambah akun staf baru, mengubah hak akses peran, atau menonaktifkan akun staf yang mutasi/pensiun.
2. **Langkah 2:** Buka menu **Data Akademik** (`/academic`). Administrator mengelola tanggal kalender akademik, mengaktifkan tahun ajaran berjalan, serta mendata nama dan tingkat rombongan belajar.
3. **Langkah 3:** Buka menu **Penugasan & Rombel** (`/assignments`). Menghubungkan guru mata pelajaran dan wali kelas ke rombel yang aktif.
4. **Langkah 4:** Buka menu **Audit Log** (`/audit-logs`). Memeriksa jejak rekam aktivitas seluruh pengguna, alamat IP klien, waktu kejadian, dan Request ID untuk keperluan investigasi keamanan dan kepatuhan sistem.

---

## 3. Fitur Kenyamanan: Pergantian Konteks Peran (Switch Role Context)

Bagi pengguna yang mengemban lebih dari satu peran (misal Guru yang juga menjabat sebagai Wali Kelas):
1. Perhatikan indikator peran pada pojok kanan atas antarmuka (*AppHeader*).
2. Klik nama peran untuk memunculkan menu tarik-turun (*dropdown*).
3. Pilih peran yang ingin difokuskan (misal: beralih dari konteks *Guru* ke *Wali Kelas*).
4. Menu sidebar dan widget dasbor akan otomatis menyesuaikan diri dengan konteks peran yang dipilih, tanpa memerlukan login ulang.
