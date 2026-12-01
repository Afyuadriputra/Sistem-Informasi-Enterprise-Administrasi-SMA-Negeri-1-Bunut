# Content for LAMPIRAN 1 SAMPAI 11 (Draf Operasional Lengkap, Kolom Hasil Dikosongkan)

APPENDICES_DATA = [
    {
        "num": "1",
        "title": "Pedoman Observasi Administrasi Sekolah",
        "intro": "Instrumen ini digunakan oleh peneliti untuk mencatat pengamatan langsung terhadap alur kerja administrasi operasional di SMA Negeri 1 Bunut sebelum dan sesudah penerapan sistem informasi enterprise.",
        "tables": [
            {
                "caption": "Tabel L1.1 Lembar Pengamatan Observasi Alur Kerja Administrasi Sekolah",
                "headers": ["No.", "Aspek Pengamatan", "Kondisi Aktual As-Is (Manual)", "Kondisi Target To-Be (Sistem)", "Titik Kritis / Hambatan", "Catatan Lapangan"],
                "rows": [
                    ["1", "Pencatatan Presensi Harian Siswa", "Pencatatan manual pada buku absen kelas oleh guru piket dan guru jam pelajaran", "Input massal terpusat melalui antarmuka web oleh guru/wali kelas", "Pencatatan ganda pada 2 buku berbeda", "[ ]"],
                    ["2", "Rekapitulasi Kehadiran Bulanan", "Wali kelas menjumlahkan manual kehadiran fisik lembar demi lembar (3-5 hari)", "Kalkulasi agregasi otomatis real-time oleh modul backend", "Rawan salah hitung persentase kehadiran", "[ ]"],
                    ["3", "Pencatatan Pelanggaran Kedisiplinan", "Dicatat pada buku catatan piket meja guru piket", "Registrasi poin pelanggaran online terintegrasi profil siswa", "Pencatatan terlambat atau tercecer", "[ ]"],
                    ["4", "Tindak Lanjut Kasus dan Konseling BK", "Buku konseling manual terpisah di ruang BK tanpa notifikasi otomatis", "Notifikasi otomatis saat poin >= 30 dan rekam konseling digital", "Guru BK tidak tahu siswa melampaui batas poin", "[ ]"],
                    ["5", "Pelayanan Surat Keterangan Siswa", "Staf TU mengetik ulang profil siswa ke template Word dan catat buku agenda", "Pemohon mengajukan online, verifikasi TU, cetak otomatis nomor surat", "Pengetikan ulang memakan waktu 30 menit", "[ ]"],
                    ["6", "Persetujuan (Approval) Surat Dinas", "Berkas fisik dibawa menghadap Kepala Sekolah secara langsung", "Digital approval dari dashboard pimpinan", "Tertunda jika pimpinan sedang tugas dinas luar", "[ ]"],
                    ["7", "Penyusunan Laporan Eksekutif", "Kompilasi manual data dari berbagai unit kerja memakan waktu berminggu-minggu", "Ekspor laporan terpadu format resmi PDF/XLSX dalam hitungan detik", "Disparitas angka antar laporan unit kerja", "[ ]"],
                    ["8", "Pengarsipan Dokumen dan Keamanan Data", "Berkas kertas disimpan pada lemari arsip fisik rentan lapuk/hilang", "Penyimpanan digital terproteksi (Private Media Root)", "Risiko kehilangan arsip historis sekolah", "[ ]"]
                ]
            }
        ]
    },
    {
        "num": "2",
        "title": "Pedoman Wawancara Mendalam Semi-Terstruktur 6 Peran",
        "intro": "Pedoman wawancara ini digunakan untuk menggali informasi mendalam dari pemangku kepentingan kunci mengenai kebutuhan operasional, kendala sistem lama, dan evaluasi kegunaan sistem informasi enterprise.",
        "subsections": [
            {
                "subtitle": "A. Pedoman Wawancara Kepala Sekolah",
                "questions": [
                    "1. Bagaimana Bapak menilai efektivitas pelaporan administrasi sekolah (presensi, kesiswaan, persuratan) yang berjalan selama ini?",
                    "2. Kendala apa saja yang sering Bapak hadapi ketika membutuhkan data agregat kehadiran siswa atau rekam jejak kedisiplinan secara cepat untuk pengambilan keputusan?",
                    "3. Bagaimana pandangan Bapak mengenai efisiensi proses disposisi persuratan yang saat ini masih memerlukan penandatanganan berkas fisik secara tatap muka?",
                    "4. Informasi strategis apa saja yang paling Bapak harapkan dapat tersaji secara langsung pada dashboard eksekutif pimpinan sekolah?",
                    "5. Bagaimana harapan Bapak terhadap penerapan sistem informasi enterprise terintegrasi dalam mendukung akreditasi dan mutu tata kelola SMAN 1 Bunut?"
                ]
            },
            {
                "subtitle": "B. Pedoman Wawancara Wakil Kepala Sekolah (Kurikulum & Kesiswaan)",
                "questions": [
                    "1. Bagaimana alur koordinasi penetapan rombongan belajar dan jadwal mengajar guru dengan pengelolaan presensi saat ini?",
                    "2. Seberapa sering terjadi perbedaan data rekap absensi siswa antara catatan guru piket dan catatan wali kelas pada akhir semester?",
                    "3. Bagaimana mekanisme pelaporan kasus pelanggaran tata tertib siswa dari guru piket ke wakasek kesiswaan dan guru BK selama ini?",
                    "4. Hambatan apa yang paling sering muncul dalam memantau siswa yang memiliki catatan kedisiplinan khusus?",
                    "5. Fitur apa yang paling mendesak dibutuhkan oleh unit kurikulum dan kesiswaan untuk mempercepat pelaporan periodik?"
                ]
            },
            {
                "subtitle": "C. Pedoman Wawancara Wali Kelas dan Guru Mata Pelajaran",
                "questions": [
                    "1. Berapa lama rata-rata waktu yang Bapak/Ibu habiskan setiap bulan untuk merekap absensi kehadiran siswa di kelas yang diampu?",
                    "2. Kendala teknis apa saja yang dialami saat mencatat absensi secara manual pada buku absen fisik?",
                    "3. Bagaimana prosedur yang Bapak/Ibu lakukan saat menemukan siswa yang sering alpa atau melakukan pelanggaran tata tertib di kelas?",
                    "4. Bagaimana pengalaman Bapak/Ibu saat menguji antarmuka pencatatan presensi massal pada sistem informasi enterprise yang diusulkan?",
                    "5. Apakah alur kerja pada sistem baru mempermudah komunikasi perkembangan siswa kepada orang tua dan pimpinan sekolah?"
                ]
            },
            {
                "subtitle": "D. Pedoman Wawancara Guru Bimbingan dan Konseling (BK)",
                "questions": [
                    "1. Bagaimana Ibu/Bapak mengetahui bahwa seorang siswa telah mengumpulkan poin pelanggaran yang mendekati ambang batas pembinaan?",
                    "2. Sejauh mana ketersediaan data historis presensi dan pelanggaran siswa membantu proses konseling pembinaan selama ini?",
                    "3. Bagaimana kerahasiaan catatan konseling siswa dijaga dalam praktik administrasi manual saat ini?",
                    "4. Apakah notifikasi otomatis kasus dan kartu kendali siswa pada sistem enterprise memenuhi kebutuhan penanganan siswa bermasalah secara preventif?",
                    "5. Apa masukan Bapak/Ibu terkait kemudahan pengisian form rekam konseling pada antarmuka sistem?"
                ]
            },
            {
                "subtitle": "E. Pedoman Wawancara Tenaga Administrasi Sekolah (Tata Usaha)",
                "questions": [
                    "1. Berapa lama waktu yang dibutuhkan staf TU untuk memproses satu permohonan surat keterangan aktif siswa mulai dari pengajuan hingga penomoran?",
                    "2. Seberapa sering terjadi penomoran surat ganda atau berkas permohonan yang terselip dalam buku agenda manual?",
                    "3. Bagaimana proses verifikasi data siswa (NISN, data orang tua) dilakukan sebelum menerbitkan surat resmi?",
                    "4. Apakah fitur penomoran surat otomatis dan penyimpanan arsip digital pada sistem enterprise membantu meringankan beban kerja rutin tata usaha?",
                    "5. Hambatan apa yang dirasakan saat pertama kali mengoperasikan modul persuratan pada sistem baru?"
                ]
            },
            {
                "subtitle": "F. Pedoman Wawancara Administrator Sistem / Tim IT Sekolah",
                "questions": [
                    "1. Bagaimana kondisi infrastruktur jaringan komputer lokal (LAN) dan perangkat keras server yang tersedia di SMAN 1 Bunut?",
                    "2. Bagaimana prosedur pemeliharaan cadangan data (backup) dan pemantauan keamanan data sekolah selama ini?",
                    "3. Bagaimana penilaian Bapak/Ibu terhadap penerapan Role-Based Access Control (RBAC) dan kebijakan keamanan fail-closed pada sistem enterprise ini?",
                    "4. Seberapa mudah prosedur pemeliharaan dan pemantauan log audit (audit trail) pada arsitektur modular monolith Django Ninja?",
                    "5. Apa rekomendasi teknis untuk menjamin keberlanjutan operasional sistem dalam jangka panjang?"
                ]
            }
        ]
    },
    {
        "num": "3",
        "title": "Instrumen Validasi Ahli Enterprise Architecture",
        "intro": "Instrumen ini digunakan oleh validator ahli Enterprise Architecture dan Rekayasa Perangkat Lunak untuk menilai kelayakan ilmiah dan keselarasan teknis cetak biru arsitektur enterprise empat domain.",
        "tables": [
            {
                "caption": "Tabel L3.1 Lembar Penilaian Validasi Ahli Arsitektur Enterprise (Skala 1 - 4)",
                "headers": ["No.", "Domain Arsitektur & Indikator Penilaian", "Skor Ahli 1 (1-4)", "Skor Ahli 2 (1-4)", "Komentar / Saran Perbaikan"],
                "rows": [
                    ["I", "ARSITEKTUR BISNIS (BUSINESS ARCHITECTURE)", "", "", ""],
                    ["1.1", "Kejelasan pemetaan peran dan wewenang pemangku kepentingan (Stakeholder Map)", "[ ]", "[ ]", ""],
                    ["1.2", "Kesesuaian pemodelan use case sistem terhadap 7 modul layanan administratif sekolah", "[ ]", "[ ]", ""],
                    ["1.3", "Ketepatan notasi BPMN 2.0 To-Be pada proses presensi massal, kesiswaan, dan persuratan", "[ ]", "[ ]", ""],
                    ["1.4", "Kemampuan proses bisnis To-Be dalam mengeliminasi redundansi dan bottleneck kerja", "[ ]", "[ ]", ""],
                    ["II", "ARSITEKTUR DATA (DATA ARCHITECTURE)", "", "", ""],
                    ["2.1", "Kelengkapan dan ketepatan relasi entitas pada skema basis data 18 tabel domain", "[ ]", "[ ]", ""],
                    ["2.2", "Kepatuhan struktur tabel terhadap kaidah normalisasi Bentuk Ketiga (3NF)", "[ ]", "[ ]", ""],
                    ["2.3", "Penerapan prinsip Single Source of Truth dalam mengintegrasikan master data siswa/guru", "[ ]", "[ ]", ""],
                    ["2.4", "Keandalan mekanisme penegakan integritas referensial dan kontrol konkurensi optimistik", "[ ]", "[ ]", ""],
                    ["III", "ARSITEKTUR APLIKASI (APPLICATION ARCHITECTURE)", "", "", ""],
                    ["3.1", "Ketepatan pemilihan pola arsitektur Modular Monolith untuk batas domain modul", "[ ]", "[ ]", ""],
                    ["3.2", "Kelayakan perancangan 49 endpoint REST API Django Ninja berbasis kontrak OpenAPI", "[ ]", "[ ]", ""],
                    ["3.3", "Penerapan metodologi Atomic Design pada 18 screen groups antarmuka React TypeScript", "[ ]", "[ ]", ""],
                    ["3.4", "Efektivitas manajemen state dan caching client-side menggunakan TanStack Query", "[ ]", "[ ]", ""],
                    ["IV", "ARSITEKTUR TEKNOLOGI (TECHNOLOGY ARCHITECTURE)", "", "", ""],
                    ["4.1", "Kesesuaian runtime server Granian ASGI dan Python 3.12 terhadap beban transaksi", "[ ]", "[ ]", ""],
                    ["4.2", "Ketepatan pemilihan DBMS PostgreSQL 17 dengan jaminan transaksi ACID", "[ ]", "[ ]", ""],
                    ["4.3", "Keandalan Redis 7 dalam manajemen token revocation dan kebijakan Fail-Closed", "[ ]", "[ ]", ""],
                    ["4.4", "Keamanan penyimpanan berkas privat dan perlindungan terhadap akses tidak sah", "[ ]", "[ ]", ""]
                ]
            }
        ]
    },
    {
        "num": "4",
        "title": "Instrumen User Acceptance Testing (UAT)",
        "intro": "Instrumen UAT ini diisi oleh 30 responden pengguna setelah melaksanakan pengujian skenario tugas operasional pada sistem baru. Pilihan jawaban menggunakan Skala Likert 5 poin (1 = Sangat Tidak Setuju, 2 = Tidak Setuju, 3 = Cukup Setuju, 4 = Setuju, 5 = Sangat Setuju).",
        "tables": [
            {
                "caption": "Tabel L4.1 Kuesioner Evaluasi User Acceptance Testing (UAT)",
                "headers": ["No.", "Pernyataan Evaluasi Alur Kerja & Fungsionalitas", "STS (1)", "TS (2)", "CS (3)", "S (4)", "SS (5)"],
                "rows": [
                    ["1", "Sistem menampilkan antarmuka login yang jelas, aman, dan mudah diakses sesuai peran saya.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["2", "Navigasi menu sistem tertata secara logis dan memudahkan saya menemukan fitur yang dibutuhkan.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["3", "Pencatatan presensi massal siswa berjalan cepat dan tidak memerlukan langkah berbelit-belit.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["4", "Informasi ringkasan kehadiran siswa tersaji secara jelas dan akurat pada tampilan wali kelas.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["5", "Pencatatan pelanggaran dan akumulasi poin kedisiplinan siswa mudah diisi dan langsung terhitung otomatis.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["6", "Pemberitahuan/alert siswa yang melampaui batas poin pelanggaran tersampaikan secara jelas ke akun BK.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["7", "Form pengajuan dan pemrosesan surat dinas sangat praktis dan mengurangi pengetikan berulang biodata siswa.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["8", "Fitur penomoran surat otomatis berjalan tertib dan mencegah terjadinya duplikasi nomor surat.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["9", "Kepala Sekolah dapat menelaah dan menyetujui permohonan surat secara fleksibel melalui antarmuka sistem.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["10", "Dokumen rekapitulasi pelaporan yang diunduh (PDF/Excel) memiliki format yang rapi dan sesuai kebutuhan dinas.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["11", "Pesan kesalahan atau validasi data muncul dengan bahasa yang jelas saat saya salah memasukkan data.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["12", "Secara keseluruhan, sistem ini sangat layak diterapkan untuk operasional harian di SMA Negeri 1 Bunut.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"]
                ]
            }
        ]
    },
    {
        "num": "5",
        "title": "Kuesioner Baku System Usability Scale (SUS)",
        "intro": "Kuesioner baku SUS (Brooke, 1996) dalam versi adaptasi Bahasa Indonesia terstandarisasi. Responden diminta memberikan penilaian secara jujur terhadap 10 butir pernyataan berikut menggunakan Skala Likert 1 (Sangat Tidak Setuju) sampai 5 (Sangat Setuju).",
        "tables": [
            {
                "caption": "Tabel L5.1 Instrumen Baku System Usability Scale (SUS)",
                "headers": ["No.", "Pernyataan Baku System Usability Scale (SUS)", "STS (1)", "TS (2)", "CS (3)", "S (4)", "SS (5)"],
                "rows": [
                    ["1", "Saya berpikir bahwa saya akan sering menggunakan sistem informasi enterprise ini.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["2", "Saya merasa sistem ini terlalu rumit untuk digunakan secara rutin.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["3", "Saya merasa sistem ini sangat mudah untuk digunakan.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["4", "Saya merasa membutuhkan bantuan orang teknis untuk dapat menggunakan sistem ini.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["5", "Saya merasa berbagai fungsi dalam sistem ini terintegrasi dengan sangat baik.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["6", "Saya merasa terdapat banyak inkonsistensi pada sistem ini.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["7", "Saya membayangkan kebanyakan orang akan dapat mempelajari sistem ini dengan sangat cepat.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["8", "Saya merasa sistem ini sangat janggal atau membingungkan untuk digunakan.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["9", "Saya merasa sangat percaya diri saat mengoperasikan sistem ini.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
                    ["10", "Saya merasa perlu mempelajari banyak hal terlebih dahulu sebelum dapat menggunakan sistem ini.", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"]
                ]
            }
        ]
    },
    {
        "num": "6",
        "title": "Matriks Skenario Pengujian Black Box Testing",
        "intro": "Matriks ini mendokumentasikan skenario pengujian fungsionalitas terhadap 49 endpoint API dan 18 screen groups sistem berdasarkan spesifikasi kontrak. Kolom 'Hasil Aktual' dan 'Status' dikosongkan untuk diisi pada saat eksekusi pengujian di lapangan.",
        "tables": [
            {
                "caption": "Tabel L6.1 Matriks Pengujian Fungsional Black Box Testing",
                "headers": ["ID Tes", "Modul / Endpoint", "Skenario Pengujian", "Masukan Data (Input)", "Hasil yang Diharapkan (Expected)", "Hasil Aktual", "Status"],
                "rows": [
                    ["BB-01", "POST /api/v1/auth/login", "Login kredensial valid admin", "Username & password benar", "HTTP 200, JWT token & profil diterima", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-02", "POST /api/v1/auth/login", "Login password salah", "Password salah", "HTTP 401 Unauthorized, pesan error", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-03", "POST /api/v1/auth/logout", "Pembatalan sesi token JWT", "Valid Bearer Token", "HTTP 200, Token terdaftar di blacklist Redis", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-04", "GET /api/v1/academic/students", "Ambil daftar siswa aktif", "Filter rombel=X-1", "HTTP 200, array siswa rombel X-1", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-05", "POST /api/v1/attendance/bulk", "Simpan absensi kelas massal", "36 data presensi siswa", "HTTP 201 Created, transaksi atomik tersimpan", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-06", "POST /api/v1/attendance/bulk", "Simpan absensi duplikat tgl sama", "Data tgl & rombel sama", "HTTP 409 Conflict, pesan duplikasi", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-07", "POST /api/v1/student-affairs/violations", "Registrasi pelanggaran siswa", "Student ID, type ID, tgl", "HTTP 201, kalkulasi poin kumulatif bertambah", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-08", "POST /api/v1/student-affairs/violations", "Pelanggaran lampaui threshold", "Poin akumulasi >= 30", "HTTP 201, event trigger notifikasi ke BK aktif", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-09", "POST /api/v1/student-affairs/counseling", "Pencatatan sesi konseling BK", "Student ID, catatan, tgl", "HTTP 201, rekam jejak konseling tersimpan", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-10", "POST /api/v1/letters/requests", "Pengajuan surat keterangan aktif", "Template ID, biodata siswa", "HTTP 201, status 'SUBMITTED', lampiran tersimpan", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-11", "PATCH /api/v1/letters/{id}/approve", "Persetujuan surat oleh Kepsek", "Letter ID, approval=true", "HTTP 200, status 'APPROVED', nomor surat terbit", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-12", "GET /api/v1/letters/{id}/download", "Unduh PDF surat resmi", "Valid Auth Token", "HTTP 200, binary stream PDF surat ber-QR code", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-13", "GET /api/v1/reports/attendance/export", "Ekspor rekap absensi sekolah", "Semester=1, format=xlsx", "HTTP 200, file Excel rekapitulasi terunduh", "[ ]", "[ PASS / FAIL ]"],
                    ["BB-14", "GET /api/v1/audit/logs", "Akses log audit sistem", "Token akun non-admin", "HTTP 403 Forbidden (RBAC Guard aktif)", "[ ]", "[ PASS / FAIL ]"]
                ]
            }
        ]
    },
    {
        "num": "7",
        "title": "Form Pengukuran Efisiensi Waktu Kerja (Paired Time-and-Motion Study)",
        "intro": "Lembar pencatatan stopwatch ini digunakan untuk mengukur durasi penyelesaian tugas administrasi secara berpasangan antara metode As-Is (manual) dan To-Be (sistem enterprise) pada responden yang sama. Kolom waktu dikosongkan untuk pengisian observasi lapangan.",
        "tables": [
            {
                "caption": "Tabel L7.1 Form Pencatatan Durasi Pengerjaan Tugas Berpasangan",
                "headers": ["ID Skenario", "Deskripsi Tugas Administrasi Standar", "Peran Pelaksana", "Durasi As-Is (Menit)", "Durasi To-Be (Menit)", "Selisih Waktu (D)", "Reduksi (%)"],
                "rows": [
                    ["T-01", "Pencatatan presensi harian 1 kelas (36 siswa)", "Wali Kelas / Guru", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-02", "Perekapan kehadiran bulanan 1 rombel", "Wali Kelas", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-03", "Pencarian riwayat kehadiran 1 siswa dalam 1 semester", "Guru BK / TU", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-04", "Pencatatan 1 insiden pelanggaran dan perhitungan poin", "Guru Piket / Kesiswaan", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-05", "Pemeriksaan akumulasi poin kedisiplinan dan status BK", "Guru BK", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-06", "Pembuatan dan penomoran 1 surat keterangan aktif siswa", "Staf Tata Usaha", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-07", "Verifikasi berkas dan persetujuan surat dinas", "Kepala Sekolah", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-08", "Pencarian arsip surat keluar berdasarkan nomor/nama", "Staf Tata Usaha", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-09", "Penyusunan laporan rekapitulasi kehadiran sekolah", "Wakasek Kurikulum", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"],
                    ["T-10", "Penyusunan laporan rekap kasus kesiswaan semesteran", "Wakasek Kesiswaan", "[ ... ]", "[ ... ]", "[ ... ]", "[ ... % ]"]
                ]
            }
        ]
    },
    {
        "num": "8",
        "title": "Form Pengujian Integritas dan Konsistensi Data Lintas Modul",
        "intro": "Form ini digunakan untuk memvalidasi bahwa setiap mutasi data pada modul sumber terpropagasi secara konsisten ke modul tujuan tanpa anomali (Zero Disparity). Kolom 'Nilai Aktual' dan 'Hasil Uji' dikosongkan untuk eksekusi lapangan.",
        "tables": [
            {
                "caption": "Tabel L8.1 Matriks Validasi Konsistensi Data Lintas Modul",
                "headers": ["No.", "Skenario Mutasi Entitas", "Modul Sumber", "Modul Tujuan", "Nilai yang Diharapkan (Expected)", "Nilai Aktual", "Hasil Uji"],
                "rows": [
                    ["1", "Perubahan Nama/NISN Siswa", "Master Data Siswa", "Roster Presensi Rombel", "Nama baru langsung tampil di daftar presensi", "[ ... ]", "[ KONSISTEN / DISPARITAS ]"],
                    ["2", "Perubahan Status Siswa (Pindah/Keluar)", "Master Data Siswa", "Kalkulasi Presensi Kelas", "Siswa tidak aktif otomatis dikecualikan dari rekap", "[ ... ]", "[ KONSISTEN / DISPARITAS ]"],
                    ["3", "Pencatatan Presensi Massal (H/S/I/A)", "Modul Presensi", "Dashboard Eksekutif Kepsek", "Total persentase kehadiran terupdate real-time", "[ ... ]", "[ KONSISTEN / DISPARITAS ]"],
                    ["4", "Penambahan Poin Pelanggaran Siswa", "Modul Kesiswaan", "Kartu Riwayat Siswa di BK", "Akumulasi poin bertambah sesuai bobot jenis", "[ ... ]", "[ KONSISTEN / DISPARITAS ]"],
                    ["5", "Pemicuan Threshold Poin >= 30", "Modul Kesiswaan", "Kotak Masuk Notifikasi BK", "Notifikasi kasus kritis terbit tanpa delay", "[ ... ]", "[ KONSISTEN / DISPARITAS ]"],
                    ["6", "Persetujuan Surat Keterangan Siswa", "Dashboard Kepsek", "Status Permohonan di TU", "Status berubah 'APPROVED' & nomor terbit", "[ ... ]", "[ KONSISTEN / DISPARITAS ]"],
                    ["7", "Ekspor Laporan PDF Bulanan", "Modul Pelaporan", "Rekap Nilai Data Riil DB", "Angka rekapitulasi identik dengan kueri agregat ORM", "[ ... ]", "[ KONSISTEN / DISPARITAS ]"]
                ]
            }
        ]
    },
    {
        "num": "9",
        "title": "Matriks Keterlacakan (Traceability Matrix) Penelitian",
        "intro": "Matriks keterlacakan ini menyajikan pemetaan komprehensif dari setiap rumusan masalah, tujuan penelitian, kebutuhan arsitektur TOGAF, fitur sistem, instrumen evaluasi, hingga luaran yang ditargetkan.",
        "tables": [
            {
                "caption": "Tabel L9.1 Matriks Keterlacakan Komprehensif Penelitian",
                "headers": ["ID", "Rumusan Masalah", "Tujuan Penelitian", "Fase TOGAF ADM", "Fitur / Komponen Sistem", "Instrumen Evaluasi", "Target Luaran Ilmiah & Praktis"],
                "rows": [
                    ["TR-1", "Perancangan arsitektur enterprise 4 domain", "Menyusun cetak biru arsitektur enterprise lengkap", "Fase A, B, C, D", "4 Domain EA (Bisnis, Data, Aplikasi, Teknologi)", "Pedoman Wawancara & Rubrik Ahli EA", "Cetak Biru (Blueprint) Arsitektur Enterprise Sekolah"],
                    ["TR-2", "Pemodelan proses bisnis To-Be terstandarisasi", "Mengeliminasi redundansi proses administrasi", "Fase B (Business Arch)", "BPMN To-Be Presensi, Kesiswaan, Persuratan", "Pedoman Observasi & Wawancara Staf", "Diagram Model BPMN 2.0 Proses Bisnis To-Be"],
                    ["TR-3", "Pengembangan artefak sistem enterprise web", "Membangun sistem modular monolith terintegrasi", "Fase C & D (App & Tech)", "Django Ninja API (49 EP), React SPA (18 Screen Groups)", "Black Box Testing Matrix", "Artefak Sistem Informasi Enterprise Fungsional"],
                    ["TR-4", "Tingkat kelayakan fungsional, UAT, dan SUS", "Mengevaluasi akseptansi dan kebergunaan sistem", "Fase G (Governance)", "Seluruh Modul & Antarmuka Pengguna 6 Peran", "Kuesioner UAT (12 butir) & Kuesioner SUS (10 butir)", "Tingkat Akseptansi >= 80% & Skor SUS >= 70 (Good)"],
                    ["TR-5", "Pengaruh sistem thd efisiensi & konsistensi", "Membuktikan efisiensi waktu & konsistensi data", "Fase G (Governance)", "Core Processing Engine & Database PostgreSQL 17", "Form Waktu Siklus (Paired) & Form Konsistensi Data", "Signifikansi Reduksi Waktu > 50% & Zero Disparity Data"]
                ]
            }
        ]
    },
    {
        "num": "10",
        "title": "Katalog Diagram dan Artefak Arsitektur Sistem",
        "intro": "Katalog ini memuat inventarisasi dan deskripsi teknis dari 18 diagram dan artefak arsitektur sistem informasi enterprise yang dihasilkan dalam penelitian ini.",
        "tables": [
            {
                "caption": "Tabel L10.1 Katalog Artefak Arsitektur dan Diagram Sistem",
                "headers": ["No.", "Nomor & Nama Diagram", "Domain / Kategori", "Notasi / Standar", "Tujuan & Deskripsi Teknis"],
                "rows": [
                    ["1", "Gambar 2.1: Pemetaan DSRM dan TOGAF ADM", "Metodologi Riset", "Matriks Penyelarasan", "Menyelaraskan 6 tahap DSRM dengan fase siklus TOGAF 9.2 ADM."],
                    ["2", "Gambar 2.2: Model Konseptual SIE Sekolah", "Konseptual Sistem", "Input-Process-Output", "Memetakan hubungan masukan, mesin enterprise, kontrol, dan luaran."],
                    ["3", "Gambar 2.3: EA Empat Domain (TOGAF)", "Arsitektur Enterprise", "4 Domain TOGAF", "Menggambarkan keterpaduan domain Bisnis, Data, Aplikasi, dan Teknologi."],
                    ["4", "Gambar 2.4: Kerangka Pemikiran Penelitian", "Kerangka Riset", "Diagram Alir Logika", "Sintesis menyeluruh permasalahan, teori, metode, dan luaran riset."],
                    ["5", "Gambar 3.1: Flowchart Tahapan DSRM", "Metodologi Riset", "Flowchart Standar", "Alur eksekusi penelitian 6 tahap DSRM beserta loop iterasi evaluasi."],
                    ["6", "Gambar 3.2: Stakeholder Power/Interest Grid", "Arsitektur Bisnis", "Matriks 4 Kuadran", "Klasifikasi 6 peran pemangku kepentingan SMAN 1 Bunut."],
                    ["7", "Gambar 3.3: Use Case Diagram Sistem", "Arsitektur Bisnis", "UML 2.5 Use Case", "Pemetaan interaksi 6 aktor terhadap 7 modul layanan bisnis utama."],
                    ["8", "Gambar 3.4: BPMN To-Be Presensi Kelas Massal", "Arsitektur Bisnis", "BPMN 2.0 Swimlanes", "Alur kerja presensi massal terpadu dengan transaksi atomik."],
                    ["9", "Gambar 3.5: BPMN To-Be Kesiswaan dan BK", "Arsitektur Bisnis", "BPMN 2.0 Swimlanes", "Alur pencatatan poin pelanggaran, threshold alert, dan konseling BK."],
                    ["10", "Gambar 3.6: BPMN To-Be Pelayanan Persuratan", "Arsitektur Bisnis", "BPMN 2.0 Swimlanes", "Alur pengajuan surat, verifikasi TU, digital approval, dan penomoran."],
                    ["11", "Gambar 3.7: Workflow Pelaporan Terpadu", "Arsitektur Bisnis", "Pipeline Workflow", "Alur agregasi multi-sumber data operasional menjadi laporan resmi."],
                    ["12", "Gambar 3.8: ERD Aktual 18 Tabel Domain", "Arsitektur Data", "ERD Relasional 3NF", "Struktur 18 tabel domain basis data dengan penegakan relasi FK."],
                    ["13", "Gambar 3.9: Model Integrasi Data Lintas Modul", "Arsitektur Data", "Hub-and-Spoke Model", "Penerapan Single Source of Truth master siswa & guru ke seluruh modul."],
                    ["14", "Gambar 3.10: Arsitektur Aplikasi Modular Monolith", "Arsitektur Aplikasi", "Layered Architecture", "Pola 5 lapisan (Presentation, API Gateway, Service, Selector, Storage)."],
                    ["15", "Gambar 3.11: Integrasi Frontend SPA & Backend API", "Arsitektur Aplikasi", "Client-Server Topology", "Interaksi komponen React Atomic Design, TanStack Query, dan Ninja API."],
                    ["16", "Gambar 3.12: Arsitektur Teknologi & Deployment", "Arsitektur Teknologi", "4-Tier Infrastructure", "Topologi hardware, jaringan LAN, Granian ASGI, PostgreSQL, dan Redis."],
                    ["17", "Gambar 3.13: Sequence Diagram Presensi Massal", "Arsitektur Aplikasi", "UML Sequence Diagram", "Urutan pertukaran pesan asinkron pada workflow presensi kelas atomik."],
                    ["18", "Gambar 3.14: Desain Metodologi Evaluasi", "Metodologi Evaluasi", "5-Pillar Evaluation", "Struktur pengujian Black Box, UAT, SUS, Efisiensi Waktu, dan Konsistensi."]
                ]
            }
        ]
    },
    {
        "num": "11",
        "title": "Lembar Protokol Perizinan dan Kelaikan Etik Penelitian",
        "intro": "Dokumen ini menjelaskan status administrasi perizinan penelitian serta memuat formulir persetujuan responden (informed consent) dan klausul jaminan kerahasiaan data institusi.",
        "subsections": [
            {
                "subtitle": "A. Status Administrasi Perizinan Penelitian",
                "text": "Penelitian ini direncanakan dilaksanakan di SMA Negeri 1 Bunut, Kabupaten Pelalawan, Provinsi Riau. "
                        "Surat permohonan izin penelitian resmi dari Direktur Sekolah Pascasarjana Universitas Lancang Kuning "
                        "akan diajukan kepada Dinas Penanaman Modal dan Pelayanan Terpadu Satu Pintu (DPMPTSP) Provinsi Riau "
                        "dan Dinas Pendidikan Provinsi Riau setelah naskah proposal tesis ini disetujui dalam Seminar Proposal Tesis. "
                        "Surat izin resmi yang diterbitkan oleh instansi berwenang akan dilampirkan pada naskah tesis final."
            },
            {
                "subtitle": "B. Formulir Persetujuan Responden (Informed Consent)",
                "text": "Saya yang bertanda tangan di bawah ini:\n"
                        "Nama Lengkap: ........................................................................................\n"
                        "NIP / NUPTK: ........................................................................................\n"
                        "Jabatan / Peran: [ ] Kepala Sekolah  [ ] Wakasek  [ ] Wali Kelas  [ ] Guru Mapel  [ ] Guru BK  [ ] Staf TU\n"
                        "Unit Kerja: SMA Negeri 1 Bunut\n\n"
                        "Menyatakan secara sukarela bersedia menjadi responden dalam penelitian tesis berjudul \"PENGEMBANGAN DAN "
                        "EVALUASI SISTEM INFORMASI ENTERPRISE UNTUK EFISIENSI ADMINISTRASI SEKOLAH MENENGAH ATAS NEGERI 1 BUNUT\". "
                        "Saya telah mendapatkan penjelasan mengenai tujuan penelitian, prosedur pengujian sistem, pengisian "
                        "kuesioner, serta pencatatan durasi kerja. Saya memahami bahwa data pribadi saya akan dijaga kerahasiaannya "
                        "dan semata-mata digunakan untuk kepentingan pengembangan ilmu pengetahuan.\n\n"
                        "Bunut, ......................................... 2026\n\n"
                        "Responden,\n\n\n( ................................................................ )"
            },
            {
                "subtitle": "C. Klausul Jaminan Kerahasiaan dan Kelaikan Etik",
                "text": "Peneliti menjamin sepenuhnya prinsip-prinsip etika penelitian:\n"
                        "1. Anonimitas dan Privasi: Seluruh data pribadi identitas siswa (seperti NIK, nomor telepon orang tua, dan rincian sensitif rekam konseling BK) diperlakukan secara konfidensial dan disamarkan dalam laporan publikasi ilmiah.\n"
                        "2. Keamanan Penyimpanan Data: Berkas permohonan surat dan arsip privat sekolah disimpan pada repositori privat dengan enkripsi dan kontrol akses berbasis peran (RBAC).\n"
                        "3. Integritas Data Tanpa Fabrikasi: Seluruh data hasil pengujian yang disajikan dalam penelitian ini bersumber dari observasi dan pengujian sistem riil di lapangan, bebas dari manipulasi atau rekayasa data."
            }
        ]
    }
]
