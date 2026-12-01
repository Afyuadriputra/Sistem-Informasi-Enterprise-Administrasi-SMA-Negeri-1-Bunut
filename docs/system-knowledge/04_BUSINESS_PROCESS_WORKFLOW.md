# 04. Alur Proses Bisnis & Diagram Alir Kerja Terpadu

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Acuan Spesifikasi | `PRD.md`, `AFD.md` (Alur Bisnis & Transisi Status), `BSD.md` |
| Pengelola | Lead Business Analyst / System Architect |

---

## 1. Ikhtisar Alur Kerja Operasional Sekolah

Sistem mengintegrasikan enam proses bisnis utama sekolah ke dalam alur kerja digital yang terhubung secara otomatis antar-peran fungsional:

```mermaid
flowchart TD
    subgraph FASE_1_PERSIAPAN ["Fase 1: Konfigurasi & Data Master"]
        ADM_SETUP["Administrator:<br/>Setup Tahun Ajaran, Rombel,<br/>Siswa, Pegawai & Penugasan"]
    end

    subgraph FASE_2_HARIAN ["Fase 2: Operasional Harian Sekolah"]
        PRESENSI["Guru & Wali Kelas:<br/>Pencatatan Absensi Harian Kelas<br/>(Bulk Record, Atomik)"]
        KASUS["Kesiswaan & Wali Kelas:<br/>Pencatatan Kasus Siswa &<br/>Konseling BK (DEC-TECH-18)"]
        SURAT["Tata Usaha:<br/>Penerimaan Permohonan Surat &<br/>Unggah Berkas Privat"]
    end

    subgraph FASE_3_DISPOSISI ["Fase 3: Persetujuan Pimpinan"]
        KEPSEK["Pimpinan (Kepala Sekolah):<br/>Tinjau Antrean Disposisi &<br/>Persetujuan/Penolakan Surat"]
    end

    subgraph FASE_4_OUTPUT ["Fase 4: Output & Pelaporan"]
        DOK_SELESAI["Tata Usaha:<br/>Penyerahan Surat Fisik &<br/>Arsip Dokumen"]
        LAPORAN["Semua Peran:<br/>Dasbor Eksekutif Real-Time &<br/>Ekspor Resmi (Excel / PDF)"]
    end

    ADM_SETUP --> PRESENSI
    ADM_SETUP --> KASUS
    ADM_SETUP --> SURAT
    SURAT --> KEPSEK
    KEPSEK --> DOK_SELESAI
    PRESENSI --> LAPORAN
    KASUS --> LAPORAN
    DOK_SELESAI --> LAPORAN
```

---

## 2. Alur 1: Pencatatan & Koreksi Presensi Harian Siswa

Pencatatan kehadiran harian merupakan proses dengan frekuensi tertinggi dalam sistem, dilakukan oleh Guru Mata Pelajaran yang sedang mengajar atau Wali Kelas penanggung jawab rombongan belajar.

### 2.1. Diagram Sekuensial Pencatatan Presensi Massal

```mermaid
sequenceDiagram
    autonumber
    actor Guru as Guru / Wali Kelas
    participant UI as RecordAttendancePage (React)
    participant API as /api/attendance/bulk (Django Ninja)
    participant SEC as Object-Level Auth Guard
    participant SVC as AttendanceService
    participant DB as Basis Data (SQLite / PostgreSQL)
    participant HIST as HistoricalAttendance

    Guru->>UI: Buka halaman "Catat Kehadiran" & pilih Rombel/Tanggal
    UI->>API: GET /api/attendance/roster?class_id=X&date=Y
    API->>SEC: Periksa apakah Guru ditugaskan di Class X
    SEC-->>API: Terotorisasi (Assignment Sah)
    API->>DB: Kueri daftar siswa aktif rombel & status presensi yang ada
    DB-->>API: Roster siswa + roster_version saat ini
    API-->>UI: Data Roster (roster_version, daftar siswa, status)
    
    Guru->>UI: Tandai status siswa (Hadir, Sakit, Izin, Alpa) + Klik "Simpan Presensi"
    UI->>API: POST /api/attendance/bulk<br/>Payload: {class_id, date, expected_roster_version, items: [...]}
    API->>SEC: Validasi izin penugasan guru pada rombel
    API->>SVC: save_attendance_bulk(actor, data)
    
    rect rgb(240, 248, 255)
        Note over SVC,DB: Transaksi Atomik Dimulai
        SVC->>DB: Hitung versi roster terkini di basis data
        alt Versi basis data != expected_roster_version
            SVC-->>API: Lempar ConcurrencyConflictException (HTTP 409)
            API-->>UI: 409 Conflict ("Data telah diubah oleh pengguna lain")
            UI-->>Guru: Notifikasi benturan & tombol "Muat Ulang Roster"
        else Versi Cocok (Tidak Ada Benturan)
            SVC->>DB: Upsert baris data presensi (bulk_create / bulk_update)
            SVC->>HIST: Catat snapshot ke historical_attendances (simple_history)
            SVC->>DB: Catat aktivitas LOGIN/RECORD ke activity_logs
            DB-->>SVC: Transaksi Sukses & Commit
            SVC-->>API: Hasil simpan (saved_count, new_roster_version)
            API-->>UI: HTTP 200 OK
            UI-->>Guru: Notifikasi Toast "Presensi berhasil disimpan"
        end
    end
```

### 2.2. Aturan Bisnis & Pembatasan Otorisasi Presensi
1. **Objek Lingkup Penugasan:** Guru hanya berhak membuka dan menyimpan absensi untuk kelas yang tercatat dalam penugasannya (`ClassAssignment`) pada tahun ajaran aktif. Guru yang mencoba mencatat kelas lain ditolak langsung dengan status HTTP 403 Forbidden.
2. **Pembatasan Tanggal Masa Lalu / Depan:** Absensi hanya dapat dicatat untuk tanggal hari ini atau tanggal lampau dalam tahun ajaran aktif (`date <= today`). Pencatatan tanggal masa depan ditolak dengan kode validasi 422.
3. **Koreksi Transaksi 24 Jam:** Koreksi terhadap data kehadiran yang sudah tersimpan sebelumnya diperbolehkan dalam kurun waktu 24 jam dengan wajib menyertakan alasan keterangan perubahan (`note`).
4. **Optimistic Locking:** Jika dua guru secara simultan membuka halaman presensi untuk kelas yang sama, guru kedua yang menekan tombol simpan akan menerima respon HTTP 409 Conflict sehingga tidak menimpa data guru pertama secara diam-diam.

---

## 3. Alur 2: Penanganan Kasus Kesiswaan & Bimbingan Konseling (BK)

Proses kesiswaan mengatur penanganan pelanggaran kedisiplinan dan pembinaan siswa dengan perlindungan privasi ketat sesuai kebijakan **DEC-TECH-18**.

### 3.1. Siklus Hidup Kasus Kesiswaan (State Machine Flowchart)

```mermaid
flowchart LR
    S_BARU(["Status: BARU<br/>(Laporan Baru Masuk)"])
    S_PROSES(["Status: DIPROSES<br/>(Dalam Penanganan BK)"])
    S_SELESAI(["Status: SELESAI<br/>(Telah Ditutup Resmi)"])
    S_BATAL(["Status: DIBATALKAN<br/>(Laporan Tidak Valid)"])

    S_BARU -->|Aksi: MULAI_PENANGANAN<br/>(Aktor: Kesiswaan/BK)| S_PROSES
    S_BARU -->|Aksi: BATALKAN<br/>(Aktor: Kesiswaan, Wajib Catatan)| S_BATAL
    S_PROSES -->|Aksi: CATAT_TINDAKAN<br/>(Aktor: Kesiswaan/BK, Menambah Timeline)| S_PROSES
    S_PROSES -->|Aksi: SELESAIKAN<br/>(Aktor: Kesiswaan, Wajib Solusi)| S_SELESAI
    S_PROSES -->|Aksi: BATALKAN<br/>(Aktor: Kesiswaan)| S_BATAL
```

### 3.2. Penegakan Privasi DEC-TECH-18 (Counseling Privacy Masking)
- **Aktor Konselor/Kesiswaan Ditugaskan (`assigned_to`):** Menerima objek lengkap termasuk catatan riwayat konseling pribadi, catatan latar belakang keluarga siswa, dan rincian psikologis.
- **Wali Kelas Siswa Terkait:** Hanya dapat melihat judul kasus, tanggal kejadian, status terkini, dan *ringkasan rekomendasi pembinaan umum*. Seluruh catatan konseling privat disamarkan (*masked*) dengan teks `[CATATAN_TERLINDUNGI_PRIVASI_BK]`.
- **Guru Mata Pelajaran, Tata Usaha, dan Administrator:** Dilarang mengakses endpoint rincian kasus individu (HTTP 403 Forbidden).
- **Pimpinan (Kepala Sekolah):** Hanya menerima data agregat metrik jumlah kasus pada dasbor eksekutif tanpa membaca berkas konseling mentah, guna mematuhi kode etik bimbingan konseling nasional.

---

## 4. Alur 3: Pelayanan Persuratan Tata Usaha & Dokumen Privat

Alur ini mengelola pengajuan surat resmi sekolah (Surat Keterangan Aktif Siswa, Surat Rekomendasi, Legalisasi Ijazah, dll.) yang memerlukan verifikasi administrasi dan persetujuan pimpinan.

### 4.1. Diagram Sekuensial Pengajuan & Persetujuan Permohonan Surat

```mermaid
sequenceDiagram
    autonumber
    actor Pemohon as Pemohon (Siswa/Wali)
    actor TU as Staf Tata Usaha
    actor Kepsek as Pimpinan (Kepala Sekolah)
    participant UI_TU as RequestListPage / NewRequestPage
    participant UI_KEPSEK as ApprovalsQueuePage
    participant API as API Administration Router
    participant SEC as File Validation & Storage Engine
    participant DB as Basis Data & Event Log

    Pemohon->>TU: Datang ke ruang TU mengajukan pembuatan surat
    TU->>UI_TU: Input formulir permohonan baru
    UI_TU->>API: POST /api/administration/requests<br/>Payload: {service_type_id, applicant_name, student_id, purpose}
    API->>DB: Insert service_requests (status: DIAJUKAN, request_number otomatis)
    DB-->>API: Request ID terbit
    API-->>UI_TU: Permohonan Tercatat (Status: DIAJUKAN)

    TU->>UI_TU: Unggah berkas persyaratan (KTP/Kartu Pelajar)
    UI_TU->>API: POST /api/administration/requests/{id}/documents (Multipart Form)
    API->>SEC: Periksa Magic Bytes (.pdf/.jpg/.png) & Ukuran (<= 5 MB)
    SEC->>SEC: Generate UUID Storage Key & Simpan ke PRIVATE_MEDIA_ROOT
    SEC->>DB: Insert documents (storage_key, mime_type, file_size)
    DB-->>API: Berkas tersimpan aman
    API-->>UI_TU: Berkas berhasil diunggah

    TU->>UI_TU: Klik "Proses Permohonan" lalu "Ajukan ke Pimpinan"
    UI_TU->>API: POST /api/administration/requests/{id}/transitions (Aksi: AJUKAN_PERSETUJUAN)
    API->>DB: Update status -> MENUNGGU_PERSETUJUAN
    API->>DB: Insert service_events (action: AJUKAN_PERSETUJUAN)
    
    Kepsek->>UI_KEPSEK: Membuka Dasbor / Menu "Antrean Persetujuan"
    UI_KEPSEK->>API: GET /api/administration/requests?status=MENUNGGU_PERSETUJUAN
    API-->>UI_KEPSEK: Daftar antrean surat yang menunggu tanda tangan
    
    alt Kepsek Menyetujui Surat
        Kepsek->>UI_KEPSEK: Klik "Setujui Permohonan"
        UI_KEPSEK->>API: POST /api/administration/requests/{id}/transitions (Aksi: SETUJUI)
        API->>DB: Update status -> DISETUJUI, catat service_event
        API-->>UI_KEPSEK: Notifikasi "Permohonan disetujui"
        
        TU->>UI_TU: Cetak surat fisik bertanda tangan & serahkan ke pemohon
        TU->>UI_TU: Klik "Selesaikan Permohonan"
        UI_TU->>API: POST /api/administration/requests/{id}/transitions (Aksi: SELESAIKAN)
        API->>DB: Update status -> SELESAI
    else Kepsek Menolak Permohonan
        Kepsek->>UI_KEPSEK: Klik "Tolak" + Input Alasan Penolakan Tertulis
        UI_KEPSEK->>API: POST /api/administration/requests/{id}/transitions (Aksi: TOLAK, note: "Alasan...")
        API->>DB: Update status -> DITOLAK, catat service_event penolakan
        API-->>UI_KEPSEK: Notifikasi "Permohonan ditolak"
        TU->>UI_TU: Menghubungi pemohon untuk melengkapi kekurangan berkas
    end
```

---

## 5. Alur 4: Pengelolaan Akun, Otentikasi & Rotasi Sesi

Sistem menerapkan protokol keamanan otentikasi token ganda (*dual JWT token*) tanpa penyimpanan kredensial pada penyimpanan lokal peramban (*memory-only architecture*):

```mermaid
flowchart TD
    LOGIN_START["Pengguna memasukkan Username & Password di LoginPage"] --> POST_LOGIN["POST /api/auth/login"]
    POST_LOGIN --> RL_CHECK{"Percobaan Login < 5 kali / 60 detik?"}
    
    RL_CHECK -- Tidak (Brute Force) --> RL_DENY["HTTP 429 Too Many Requests<br/>(Retry-After: 60s, Akun Ditahan)"]
    
    RL_CHECK -- Ya --> HASH_CHECK{"Verifikasi Password via Argon2"}
    HASH_CHECK -- Gagal --> LOG_FAIL["Catat LOGIN_FAILED di activity_logs<br/>Tingkatkan Counter Brute Force di Redis"] --> ERR_401["HTTP 401 Unauthorized"]
    
    HASH_CHECK -- Berhasil --> GEN_JWT["Terbitkan Token:<br/>1. access_token (15 menit)<br/>2. refresh_token (7 hari)"]
    GEN_JWT --> FETCH_ME["GET /api/auth/me<br/>Ambil Profil & Daftar Peran"]
    FETCH_ME --> SET_MEM["Simpan Token di RAM Memory JavaScript<br/>(Zustand Auth Store)"]
    SET_MEM --> REDIRECT["Arahkan ke Dasbor Peran"]
    
    subgraph ROTASI_SESI ["Rotasi Sesi Otomatis di Latar Belakang"]
        API_CALL["Permintaan API menerima HTTP 401 Unauthorized"] --> REQ_REFRESH["POST /api/auth/refresh<br/>Kirim refresh_token"]
        REQ_REFRESH --> BLACKLIST_OLD["Blacklist refresh_token lama di Redis"]
        BLACKLIST_OLD --> ISSUE_NEW["Terbitkan pasangan token baru & replay permintaan"]
    end
```
