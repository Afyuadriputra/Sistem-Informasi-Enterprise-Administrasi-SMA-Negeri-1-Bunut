# Content for BAB III METODOLOGI PENELITIAN

BAB3_TITLE = "BAB III\nMETODOLOGI PENELITIAN"

SECTIONS_BAB3 = [
    {
        "heading": "3.1 Jenis Penelitian dan Kerangka Kerja",
        "subsections": [
            {
                "heading": "3.1.1 Pendekatan Design Science Research Methodology (DSRM)",
                "paragraphs": [
                    "Penelitian ini merupakan penelitian terapan bidang ilmu komputer dan sistem informasi yang "
                    "mengadopsi pendekatan Design Science Research Methodology (DSRM) yang dirumuskan oleh Peffers et al. "
                    "(2007). Paradigma DSRM dipilih secara khusus karena berfokus pada penciptaan dan evaluasi artefak "
                    "teknologi informasi yang inovatif guna memecahkan masalah praktis yang dihadapi oleh organisasi "
                    "(Hevner et al., 2004). Artefak yang dihasilkan dalam penelitian ini berwujud ganda, yaitu artefak "
                    "konseptual berupa cetak biru (blueprint) arsitektur enterprise empat domain dan artefak fungsional "
                    "berupa sistem informasi enterprise berbasis web yang operasional.",

                    "Untuk menjamin kedalaman perancangan tingkat enterprise, tahapan DSRM disintesiskan secara sistematis "
                    "dengan fase-fase dalam Architecture Development Method (ADM) dari The Open Group Architecture "
                    "Framework (TOGAF 9.2). Diagram alir tahapan penelitian secara keseluruhan disajikan pada Gambar 3.1."
                ]
            },
            {
                "heading": "3.1.2 Tahap 1 DSRM: Identifikasi Masalah dan Motivasi (Problem Identification and Motivation)",
                "paragraphs": [
                    "Tahap awal DSRM bertujuan untuk mendefinisikan masalah penelitian secara presisi dan menetapkan "
                    "urgensi pemecahannya. Kegiatan yang dilaksanakan meliputi studi pendahuluan melalui observasi lapangan "
                    "dan telaah dokumen administratif di SMA Negeri 1 Bunut. Peneliti mengidentifikasi fragmentasi data "
                    "pada sedikitnya tujuh buku administrasi manual, ketiadaan integrasi data antara buku piket presensi "
                    "dengan rekap wali kelas, keterlambatan penanganan kasus kesiswaan akibat pencatatan terpisah di meja "
                    "BK, serta lambatnya pelayanan persuratan dinas pada unit tata usaha.",

                    "Pada tahap ini, dilakukan pula pemetaan pemangku kepentingan (Stakeholder Map) menggunakan matriks "
                    "Power/Interest Grid untuk mengidentifikasi ekspektasi dan wewenang masing-masing aktor, sebagaimana "
                    "disajikan pada Gambar 3.2. Luaran dari tahap ini adalah rumusan kesenjangan As-Is dan penegasan motivasi "
                    "penelitian."
                ]
            },
            {
                "heading": "3.1.3 Tahap 2 DSRM: Perumusan Tujuan Solusi (Define Objectives of a Solution)",
                "paragraphs": [
                    "Berdasarkan permasalahan yang telah diidentifikasi, dirumuskan tujuan kualitatif dan kuantitatif "
                    "dari solusi sistem yang akan dibangun (selaras dengan TOGAF Preliminary Phase dan Phase A: Architecture "
                    "Vision). Sasaran utama solusi adalah menghadirkan sistem informasi enterprise berbasis Single Source of "
                    "Truth yang mampu mengeliminasi duplikasi pencatatan, memangkas waktu kerja administrasi hingga lebih "
                    "dari 50%, menjamin konsistensi data 100%, serta memenuhi standar usability 'Good' (skor SUS >= 70).",

                    "Kebutuhan fungsional dipetakan ke dalam Use Case Diagram sistem yang mencakup interaksi enam peran "
                    "pengguna terhadap tujuh modul layanan utama, sebagaimana ditunjukkan pada Gambar 3.3."
                ]
            },
            {
                "heading": "3.1.4 Tahap 3 DSRM: Perancangan dan Pengembangan Artefak (Design and Development)",
                "paragraphs": [
                    "Tahap ini merupakan fase inti penciptaan artefak di mana kerangka kerja TOGAF ADM diintegrasikan "
                    "secara intensif untuk merancang empat domain arsitektur enterprise: Arsitektur Bisnis, Arsitektur Data, "
                    "Arsitektur Aplikasi, dan Arsitektur Teknologi, yang kemudian direalisasikan ke dalam kode program perangkat lunak."
                ]
            },
            {
                "heading": "3.1.5 Integrasi TOGAF ADM Fase B: Perancangan Arsitektur Bisnis (Business Architecture)",
                "paragraphs": [
                    "Arsitektur bisnis memodelkan alur proses bisnis target (To-Be) terstandarisasi untuk menggantikan "
                    "praktik manual yang tidak efisien. Pemodelan proses bisnis dinyatakan menggunakan standar Business "
                    "Process Model and Notation (BPMN 2.0):\n"
                    "1. BPMN To-Be Presensi Kelas Massal (Gambar 3.4): Memodelkan alur input presensi harian oleh guru kelas secara terpadu dengan eksekusi transaksi atomik di backend dan pembaruan instan pada dashboard pimpinan.\n"
                    "2. BPMN To-Be Kesiswaan dan Konseling BK (Gambar 3.5): Memodelkan alur registrasi poin pelanggaran/prestasi siswa, evaluasi ambang batas otomatis (threshold poin >= 30), pemicuan notifikasi dini ke guru BK, hingga pencatatan sesi konseling pembinaan.\n"
                    "3. BPMN To-Be Pelayanan Persuratan (Gambar 3.6): Memodelkan alur pengajuan online, verifikasi berkas oleh staf tata usaha, telaah dan persetujuan digital (digital approval) oleh Kepala Sekolah, penomoran otomatis, dan pengunduhan dokumen PDF resmi.\n"
                    "4. Workflow Pelaporan Administrasi Terpadu (Gambar 3.7): Memodelkan agregasi multi-sumber data operasional menjadi laporan resmi periodik berstandar pendidikan."
                ]
            },
            {
                "heading": "3.1.6 Integrasi TOGAF ADM Fase C: Perancangan Arsitektur Data (Data Architecture)",
                "paragraphs": [
                    "Arsitektur data mendefinisikan struktur logis dan fisik repositori informasi sekolah yang berorientasi "
                    "pada penegakan Single Source of Truth. Skema basis data dirancang mencakup 18 tabel domain relasional "
                    "yang dinormalisasi hingga memenuhi Third Normal Form (3NF), sebagaimana digambarkan pada Entity "
                    "Relationship Diagram (ERD) aktual pada Gambar 3.8.",

                    "Model integrasi data lintas modul (Gambar 3.9) memastikan bahwa seluruh entitas transaksi (presensi, "
                    "pelanggaran kedisiplinan, sesi konseling BK, dan berkas persuratan) merujuk secara konsisten pada satu "
                    "entitas master siswa dan master pegawai yang sama tanpa redundansi atribut data."
                ]
            },
            {
                "heading": "3.1.7 Integrasi TOGAF ADM Fase C: Perancangan Arsitektur Aplikasi (Application Architecture)",
                "paragraphs": [
                    "Arsitektur aplikasi dirancang menggunakan pola Modular Monolith berkinerja tinggi guna memadukan "
                    "kemudahan pemeliharaan kode dengan isolasi domain yang ketat (Gambar 3.10). Backend dibangun "
                    "menggunakan framework Django 5.x dan Django Ninja 1.3 REST API yang melayani 49 endpoint operasional "
                    "bisnis dengan validasi skema otomatis Pydantic v2.",

                    "Antarmuka pengguna dikembangkan sebagai Single Page Application (SPA) berbasis React 18, TypeScript, "
                    "Tailwind CSS, dan Shadcn/UI yang mengikuti metodologi Atomic Design terstruktur (Atoms, Molecules, "
                    "Organisms, Templates, Pages) yang terdistribusi ke dalam 18 screen groups sesuai matriks hak akses "
                    "enam peran pengguna (Gambar 3.11)."
                ]
            },
            {
                "heading": "3.1.8 Integrasi TOGAF ADM Fase D: Perancangan Arsitektur Teknologi (Technology Architecture)",
                "paragraphs": [
                    "Arsitektur teknologi mendefinisikan platform infrastruktur komputasi, jaringan, dan keamanan yang "
                    "mendukung eksekusi aplikasi secara handal pada lingkungan SMA Negeri 1 Bunut (Gambar 3.12). Server "
                    "aplikasi dijalankan di atas Asynchronous Server Gateway Interface (ASGI) Granian berbasis Rust, "
                    "didukung basis data objek-relasional PostgreSQL 17 (port 5432) dengan jaminan transaksi ACID, serta "
                    "in-memory cache engine Redis 7 (port 6379).",

                    "Pada lapisan keamanan, diterapkan kebijakan Fail-Closed Security Policy: jika koneksi Redis terputus, "
                    "sistem secara otomatis menolak akses token atau beralih ke verifikasi basis data langsung guna "
                    "mencegah kebocoran hak akses. Berkas-berkas dokumen persuratan dan bukti pelanggaran disimpan pada "
                    "direktori privat terproteksi (Private Media Root). Sequence diagram dari workflow utama presensi massal "
                    "dan agregasi real-time disajikan pada Gambar 3.13."
                ]
            },
            {
                "heading": "3.1.9 Tahap 4 DSRM: Demonstrasi Artefak Sistem (Demonstration)",
                "paragraphs": [
                    "Tahap demonstrasi bertujuan untuk membuktikan bahwa artefak perangkat lunak yang dibangun mampu "
                    "beroperasi secara nyata dalam menyelesaikan permasalahan operasional administrasi sekolah. Demonstrasi "
                    "dilaksanakan melalui penyebaran (deployment) sistem pada server lokal dan jaringan Local Area Network (LAN) "
                    "SMA Negeri 1 Bunut.",

                    "Skenario demonstrasi melibatkan simulasi operasional penuh yang merepresentasikan aktivitas harian sekolah: "
                    "guru piket membuka kelas dan mencatat presensi 36 siswa rombel secara simultan, guru mencatat insiden "
                    "pelanggaran siswa, sistem mengevaluasi ambang batas dan menerbitkan notifikasi ke akun guru BK, staf TU "
                    "memproses permohonan surat keterangan aktif siswa, Kepala Sekolah menelaah dan menyetujui surat dari "
                    "dashboard, dan sistem menerbitkan dokumen resmi dengan nomor surat otomatis."
                ]
            },
            {
                "heading": "3.1.10 Tahap 5 DSRM: Evaluasi Artefak Sistem (Evaluation)",
                "paragraphs": [
                    "Tahap evaluasi merupakan fase krusial dalam paradigma DSRM untuk mengukur kinerja, kualitas, efisiensi, "
                    "dan kebergunaan artefak secara ilmiah dan empiris. Desain metodologi evaluasi dirancang secara komprehensif "
                    "mencakup lima pilar evaluasi independen (Gambar 3.14):\n"
                    "1. Black Box Testing: Menguji fungsionalitas 49 endpoint API dan 18 screen groups terhadap spesifikasi kontrak sistem (Kriteria kelayakan: 100% skenario pengujian lulus/pass).\n"
                    "2. User Acceptance Testing (UAT): Mengukur penerimaan pengguna operasional dari enam peran menggunakan skenario tugas nyata dan kuesioner Skala Likert 5 poin (Kriteria kelayakan: Rata-rata persentase skor >= 80% kategori Sangat Layak).\n"
                    "3. System Usability Scale (SUS): Mengukur tingkat kebergunaan sistem secara terstandarisasi menggunakan instrumen baku 10 butir kuesioner SUS (Kriteria kelayakan: Rata-rata skor SUS >= 70 kategori Good/Acceptable).\n"
                    "4. Pengukuran Efisiensi Waktu Kerja: Menguji secara komparatif durasi penyelesaian tugas administrasi antara kondisi As-Is (manual) dan To-Be (sistem enterprise) menggunakan uji beda berpasangan (Paired Samples t-test atau Wilcoxon Signed-Rank Test) dengan target reduksi waktu > 50% dan nilai signifikansi p < 0.05.\n"
                    "5. Pengujian Integritas dan Konsistensi Data: Memverifikasi ketiadaan anomali atau disparitas nilai entitas data saat dipropagasi melintasi tujuh modul sistem (Kriteria kelayakan: 100% data konsisten/zero disparity)."
                ]
            },
            {
                "heading": "3.1.11 Tahap 6 DSRM: Komunikasi Hasil Penelitian (Communication)",
                "paragraphs": [
                    "Tahap akhir DSRM berfokus pada penyebarluasan hasil penelitian, prinsip perancangan, dan temuan "
                    "empiris kepada komunitas akademis dan praktisi. Komunikasi diwujudkan melalui penulisan naskah tesis "
                    "magister yang lengkap, publikasi artikel ilmiah pada jurnal nasional terakreditasi SINTA / jurnal "
                    "internasional bereputasi, serta presentasi dan sosialisasi panduan operasional kepada pimpinan dan "
                    "dewan guru SMA Negeri 1 Bunut."
                ]
            }
        ]
    },
    {
        "heading": "3.2 Populasi, Sampel, dan Informan Penelitian",
        "subsections": [
            {
                "heading": "3.2.1 Lokasi dan Waktu Penelitian",
                "paragraphs": [
                    "Penelitian ini dilaksanakan di SMA Negeri 1 Bunut, yang beralamat di Jalan Lintas Bono, Kecamatan "
                    "Bunut, Kabupaten Pelalawan, Provinsi Riau. Waktu pelaksanaan penelitian direncanakan berlangsung "
                    "selama enam bulan, terhitung mulai bulan Maret 2026 hingga Agustus 2026."
                ]
            },
            {
                "heading": "3.2.2 Populasi Sasaran Pengguna Sistem",
                "paragraphs": [
                    "Populasi dalam penelitian ini mencakup seluruh pemangku kepentingan (stakeholder) internal yang terlibat "
                    "dalam tata kelola administrasi dan operasional SMA Negeri 1 Bunut, yang terdiri atas:\n"
                    "1. Kepala Sekolah: 1 orang.\n"
                    "2. Wakil Kepala Sekolah (Kurikulum, Kesiswaan, Sarpras, Humas): 4 orang.\n"
                    "3. Guru Mata Pelajaran dan Wali Kelas: 40 orang.\n"
                    "4. Tenaga Administrasi Sekolah (Tata Usaha): 5 orang.\n"
                    "5. Guru Bimbingan dan Konseling (BK): 2 orang.\n"
                    "6. Peserta Didik Aktif: 533 orang yang tersebar dalam 51 rombongan belajar (Tingkat X, XI, dan XII).\n"
                    "Total populasi tenaga pendidik dan kependidikan (GTK) berjumlah 50 orang."
                ]
            },
            {
                "heading": "3.2.3 Teknik Penentuan Sampel dan Informan",
                "paragraphs": [
                    "Pengambilan sampel untuk pengujian sistem (UAT, SUS, dan pengukuran efisiensi waktu) dilakukan "
                    "menggunakan teknik Purposive Sampling yang dikombinasikan dengan Stratified Proportional Sampling. "
                    "Purposive sampling digunakan untuk memilih informan kunci yang memiliki otoritas fungsional spesifik "
                    "(Kepala Sekolah, Wakil Kepala Sekolah, Koordinator TU, dan Guru BK), sedangkan stratified sampling "
                    "digunakan untuk memilih perwakilan wali kelas dan guru dari setiap tingkatan kelas (X, XI, XII).",

                    "Berdasarkan literatur usability testing standar (Nielsen, 1994; Faulkner, 2003; Brooke, 1996), ukuran "
                    "sampel antara 20 hingga 30 orang responden representatif telah mampu mengungkap lebih dari 95% "
                    "masalah kebergunaan antarmuka dan memenuhi syarat kecukupan uji statistik parametrik (Central Limit Theorem). "
                    "Oleh karena itu, ditetapkan ukuran sampel evaluasi sistem sebanyak 30 responden pengguna aktif."
                ]
            },
            {
                "heading": "3.2.4 Distribusi Responden Uji Coba Berdasarkan Peran",
                "paragraphs": [
                    "Distribusi 30 responden uji coba evaluasi artefak sistem informasi enterprise dirinci pada Tabel 3.1 berikut:"
                ]
            },
            {
                "heading": "3.2.5 Kriteria Inklusi dan Eksklusi Responden",
                "paragraphs": [
                    "Guna memastikan validitas data evaluasi, ditetapkan kriteria inklusi dan eksklusi responden sebagai berikut:\n"
                    "a. Kriteria Inklusi:\n"
                    "   1) Merupakan pegawai aktif (guru atau staf tata usaha) di SMA Negeri 1 Bunut dengan masa kerja minimal 1 tahun.\n"
                    "   2) Menjalankan tugas operasional rutin yang berkaitan langsung dengan modul administrasi yang diuji (misalnya: mencatat absensi, mengelola kasus siswa, atau memproses surat).\n"
                    "   3) Bersedia mengikuti seluruh rangkaian demonstrasi, pengujian tugas terstruktur, dan pengisian kuesioner secara sukarela (menandatangani informed consent).\n"
                    "b. Kriteria Eksklusi:\n"
                    "   1) Guru atau staf yang sedang menjalani cuti dinas panjang atau tugas belajar luar daerah selama periode evaluasi.\n"
                    "   2) Responden yang tidak menyelesaikan seluruh rangkaian skenario tugas uji coba."
                ]
            }
        ]
    },
    {
        "heading": "3.3 Teknik Pengumpulan Data",
        "subsections": [
            {
                "heading": "3.3.1 Observasi Langsung Partisipatif Terstruktur",
                "paragraphs": [
                    "Observasi dilakukan secara terstruktur menggunakan panduan observasi (Lampiran 1) guna mengamati alur "
                    "kerja aktual, waktu penyelesaian tugas, titik-titik penumpukan berkas (bottlenecks), dan interaksi antar-petugas "
                    "pada kondisi As-Is dan To-Be di ruang tata usaha, ruang piket guru, dan ruang bimbingan konseling."
                ]
            },
            {
                "heading": "3.3.2 Wawancara Mendalam (In-depth Interview) Semi-Terstruktur 6 Peran",
                "paragraphs": [
                    "Wawancara mendalam dilakukan dengan panduan pertanyaan semi-terstruktur (Lampiran 2) yang disesuaikan "
                    "untuk enam peran pengguna. Pertanyaan bersifat netral, mendalam, dan terbuka guna menggali kendala "
                    "subyektif, kebutuhan informasi, ekspektasi antarmuka, serta konfirmasi atas alur proses bisnis target."
                ]
            },
            {
                "heading": "3.3.3 Studi Dokumentasi Administrasi Sekolah (As-Is Documentation)",
                "paragraphs": [
                    "Pengumpulan data dilakukan melalui telaah terhadap dokumen-dokumen resmi sekolah, meliputi: Buku Induk "
                    "Siswa, Buku Klapper, Buku Agenda Surat Masuk/Keluar, Buku Ekspedisi, Buku Piket Presensi Harian, Buku "
                    "Catatan Pelanggaran Tata Tertib, Buku Catatan Konseling BK, Kalender Pendidikan, dan Struktur Organisasi."
                ]
            },
            {
                "heading": "3.3.4 Expert Judgment / Penilaian Ahli Enterprise Architecture",
                "paragraphs": [
                    "Validasi terhadap cetak biru arsitektur enterprise empat domain dilakukan oleh dua orang validator "
                    "ahli (expert judgment) yang memiliki keahlian di bidang Enterprise Architecture dan Rekayasa Perangkat "
                    "Lunak menggunakan rubrik penilaian validasi terstruktur (Lampiran 3)."
                ]
            },
            {
                "heading": "3.3.5 Pengujian Black Box Berbasis Skenario",
                "paragraphs": [
                    "Pengujian Black Box dilakukan untuk memverifikasi fungsionalitas 49 endpoint API dan 18 screen groups "
                    "menggunakan teknik Equivalence Partitioning dan Boundary Value Analysis berdasarkan matriks skenario "
                    "pengujian terstandarisasi (Lampiran 6)."
                ]
            },
            {
                "heading": "3.3.6 Kuesioner User Acceptance Testing (UAT)",
                "paragraphs": [
                    "Setelah menyelesaikan skenario tugas operasional yang telah ditetapkan, 30 responden mengisi instrumen "
                    "kuesioner UAT (Lampiran 4) yang mengukur kesesuaian alur kerja, kemudahan input data, kejelasan visual, "
                    "dan ketepatan keluaran sistem menggunakan Skala Likert 5 poin (1 = Sangat Tidak Setuju hingga 5 = Sangat Setuju)."
                ]
            },
            {
                "heading": "3.3.7 Kuesioner System Usability Scale (SUS)",
                "paragraphs": [
                    "Pengukuran kebergunaan antarmuka menggunakan instrumen baku System Usability Scale (SUS) yang terdiri "
                    "atas 10 butir pernyataan standar Bahasa Indonesia (Lampiran 5). Instrumen ini memadukan pernyataan bernada "
                    "positif pada butir bernomor ganjil dan pernyataan bernada negatif pada butir bernomor genap."
                ]
            },
            {
                "heading": "3.3.8 Pencatatan Waktu Siklus Tugas Administrasi (Time-and-Motion Study)",
                "paragraphs": [
                    "Pengukuran efisiensi waktu dilakukan melalui pencatatan stopwatch terstruktur (Lampiran 7) pada "
                    "serangkaian tugas administrasi standar berpasangan (paired tasks) yang dikerjakan oleh responden yang sama "
                    "pada metode As-Is (manual) dan metode To-Be (sistem enterprise), mencakup: pencatatan presensi kelas, "
                    "rekap kehadiran bulanan rombel, registrasi pelanggaran siswa, pembuatan surat keterangan aktif, dan "
                    "penyusunan laporan rekapitulasi sekolah."
                ]
            }
        ]
    },
    {
        "heading": "3.4 Teknik Analisis Data",
        "subsections": [
            {
                "heading": "3.4.1 Analisis Kebutuhan Sistem dan Gap Architecture",
                "paragraphs": [
                    "Analisis kesenjangan arsitektur (Architecture Gap Analysis) dilakukan dengan membandingkan baseline "
                    "arsitektur (As-Is) terhadap target arsitektur (To-Be) pada keempat domain TOGAF guna mengidentifikasi "
                    "komponen bisnis yang perlu dieliminasi, dimodifikasi, atau diciptakan baru."
                ]
            },
            {
                "heading": "3.4.2 Analisis Validitas Konstruk dan Konten Instrumen (Aiken's V)",
                "paragraphs": [
                    "Validitas isi (content validity) dari instrumen kuesioner dan rubrik penilaian ahli diuji menggunakan "
                    "formula koefisien Aiken's V (Aiken, 1985):\n\n"
                    "V = \\sum s / [ n \\cdot (c - 1) ]\n\n"
                    "di mana s = r - l_o (dengan r adalah skor penilaian ahli dan l_o adalah skor terendah pada skala), "
                    "n adalah jumlah validator ahli, dan c adalah jumlah kategori pilihan jawaban. Suatu butir instrumen "
                    "dinyatakan valid secara isi apabila memiliki nilai koefisien Aiken's V >= 0.75."
                ]
            },
            {
                "heading": "3.4.3 Analisis Hasil Black Box Testing",
                "paragraphs": [
                    "Hasil pengujian fungsionalitas Black Box dianalisis dengan menghitung persentase tingkat kelulusan "
                    "(Functionality Pass Rate):\n\n"
                    "Tingkat Kelulusan (%) = (Jumlah Skenario Valid / Total Skenario Diuji) \\times 100%\n\n"
                    "Kriteria keberhasilan yang ditetapkan adalah 100% skenario kritis wajib berstatus PASS."
                ]
            },
            {
                "heading": "3.4.4 Analisis User Acceptance Testing (UAT)",
                "paragraphs": [
                    "Data kuesioner UAT dianalisis menggunakan persentase kelayakan rata-rata:\n\n"
                    "Persentase Akseptansi (%) = (\\sum Skor Aktual / \\sum Skor Maksimum) \\times 100%\n\n"
                    "Tingkat kelayakan diinterpretasikan berdasarkan kriteria baku: 81%-100% = Sangat Layak; "
                    "61%-80% = Layak; 41%-60% = Cukup Layak; 21%-40% = Kurang Layak; < 20% = Tidak Layak. "
                    "Sistem ditargetkan mencapai kategori minimal 'Sangat Layak' (>= 80%)."
                ]
            },
            {
                "heading": "3.4.5 Analisis Skor System Usability Scale (SUS)",
                "paragraphs": [
                    "Penghitungan skor SUS dilakukan mengikuti prosedur standar Brooke (1996):\n"
                    "1. Untuk butir bernomor ganjil (1, 3, 5, 7, 9), skor kontribusi = Skor Skala - 1.\n"
                    "2. Untuk butir bernomor genap (2, 4, 6, 8, 10), skor kontribusi = 5 - Skor Skala.\n"
                    "3. Jumlahkan skor kontribusi dari seluruh 10 butir pernyataan (rentang 0 - 40).\n"
                    "4. Kalikan jumlah total tersebut dengan konstanta 2.5 guna menghasilkan skor komposit akhir berskala 0 hingga 100:\n\n"
                    "Skor SUS = 2.5 \\times \\sum (Skor Kontribusi)\n\n"
                    "Skor rata-rata SUS selanjutnya dipetakan ke dalam kurva akseptabilitas dan peringkat persentil Bangor et al. (2008), "
                    "di mana skor di atas 70 menunjukkan tingkat usability yang baik ('Good' / Acceptable)."
                ]
            },
            {
                "heading": "3.4.6 Analisis Komparasi Efisiensi Waktu (Paired Samples t-test / Wilcoxon)",
                "paragraphs": [
                    "Persentase peningkatan efisiensi waktu penyelesaian tugas dihitung dengan formula:\n\n"
                    "Efisiensi Waktu (%) = [ (Durasi As-Is - Durasi To-Be) / Durasi As-Is ] \\times 100%\n\n"
                    "Guna membuktikan apakah penurunan durasi kerja tersebut signifikan secara statistik, dilakukan "
                    "pengujian hipotesis berpasangan:\n"
                    "• H_0: Tidak terdapat perbedaan rata-rata waktu pengerjaan tugas administrasi yang signifikan antara kondisi As-Is dan To-Be (\\mu_d = 0).\n"
                    "• H_1: Terdapat perbedaan rata-rata waktu pengerjaan tugas administrasi yang signifikan antara kondisi As-Is dan To-Be di mana kondisi To-Be lebih cepat (\\mu_d > 0).\n\n"
                    "Data selisih waktu (D = As-Is - To-Be) terlebih dahulu diuji normalitasnya menggunakan Uji Shapiro-Wilk pada taraf signifikansi \\alpha = 0.05. "
                    "Jika data terdistribusi normal, digunakan Uji Paired Samples t-test dengan formula:\n\n"
                    "t = \\bar{D} / [ s_D / \\sqrt{n} ]\n\n"
                    "Jika data tidak terdistribusi normal, digunakan uji non-parametrik Wilcoxon Signed-Rank Test. Hipotesis nol (H_0) ditolak jika p-value < 0.05."
                ]
            },
            {
                "heading": "3.4.7 Analisis Integritas dan Konsistensi Data Lintas Modul",
                "paragraphs": [
                    "Verifikasi konsistensi data dilakukan dengan memeriksa kesesuaian nilai atribut entitas (Zero Disparity) "
                    "saat dipropagasi melintasi tujuh modul sistem (misalnya: mutasi nama/rombel siswa pada data induk wajib "
                    "langsung terefleksi pada roster presensi, kartu kasus kedisiplinan, dan draf surat keterangan siswa tanpa jeda). "
                    "Hasil dicatat pada lembar audit konsistensi data (Lampiran 8)."
                ]
            },
            {
                "heading": "3.4.8 Triangulasi Data dan Penjaminan Keabsahan Temuan",
                "paragraphs": [
                    "Keabsahan temuan penelitian dijamin melalui teknik Triangulasi Sumber dan Triangulasi Metode. Triangulasi "
                    "sumber membandingkan informasi yang diperoleh dari guru, staf tata usaha, dan pimpinan sekolah. "
                    "Triangulasi metode mengkombinasikan data observasi kuantitatif (stopwatch durasi tugas), data kuesioner "
                    "persepsi (UAT dan SUS), serta data log sistem otomatis (audit logs basis data)."
                ]
            }
        ]
    },
    {
        "heading": "3.5 Jadwal dan Rencana Pelaksanaan Penelitian",
        "paragraphs": [
            "Penelitian direncanakan berlangsung selama enam bulan dengan tahapan kerja yang terstruktur mengikuti "
            "siklus DSRM dan TOGAF ADM. Rincian jadwal pelaksanaan penelitian disajikan pada Tabel 3.2 berikut:"
        ]
    },
    {
        "heading": "3.6 Matriks Pemetaan Rumusan Masalah, Metodologi, dan Luaran",
        "paragraphs": [
            "Penyelarasan antara rumusan masalah, tujuan khusus, tahapan metodologis, sumber data, instrumen evaluasi, "
            "dan luaran yang ditargetkan dirangkum dalam Matriks Traceability Penelitian pada Tabel 3.3 berikut:"
        ]
    }
]

# Table 3.1: Responden Distribution
TABLE_3_1_HEADERS = [
    "No.", "Kelompok Pengguna / Peran", "Populasi (N)", "Sampel (n)",
    "Teknik Sampling", "Fokus Modul Evaluasi"
]

TABLE_3_1_DATA = [
    ["1", "Kepala Sekolah", "1", "1", "Purposive Sampling", "Dashboard Eksekutif, Validasi & Approval Surat, Laporan"],
    ["2", "Wakil Kepala Sekolah (Kurikulum & Kesiswaan)", "4", "2", "Purposive Sampling", "Master Rombel, Presensi, Monitoring Kasus & Kedisiplinan"],
    ["3", "Koordinator & Staf Tata Usaha", "5", "3", "Purposive Sampling", "Master Siswa & GTK, Pelayanan Persuratan, Buku Induk"],
    ["4", "Guru Bimbingan dan Konseling (BK)", "2", "2", "Total Sampling", "Poin Pelanggaran, Alert Threshold Kasus, Sesi Konseling"],
    ["5", "Wali Kelas (Tingkat X, XI, XII)", "15", "12", "Stratified Random", "Pencatatan Presensi Massal, Rekap Absensi, Catatan Siswa"],
    ["6", "Guru Mata Pelajaran", "23", "10", "Random Sampling", "Presensi Harian Kelas, Pelaporan Kejadian Siswa"],
    ["Total", "Seluruh Pemangku Kepentingan", "50", "30", "Kombinasi Purposive & Stratified", "Seluruh 7 Modul Layanan Sistem Enterprise"]
]

# Table 3.2: Jadwal Penelitian (Gantt Chart 6 Bulan)
TABLE_3_2_HEADERS = [
    "No.", "Aktivitas Penelitian (DSRM & TOGAF ADM)", "Bln 1", "Bln 2", "Bln 3", "Bln 4", "Bln 5", "Bln 6"
]

TABLE_3_2_DATA = [
    ["1", "Studi Pendahuluan, Observasi Lapangan As-Is, & Wawancara Awal", "X", "", "", "", "", ""],
    ["2", "Penyusunan & Seminar Proposal Tesis", "X", "X", "", "", "", ""],
    ["3", "TOGAF Phase A & B: Perancangan Arsitektur Bisnis & BPMN To-Be", "", "X", "X", "", "", ""],
    ["4", "TOGAF Phase C: Perancangan Arsitektur Data (ERD 3NF) & Aplikasi", "", "", "X", "X", "", ""],
    ["5", "TOGAF Phase D: Perancangan Arsitektur Teknologi & Integrasi", "", "", "X", "X", "", ""],
    ["6", "DSRM Tahap 3: Implementasi & Integrasi Artefak Perangkat Lunak", "", "", "", "X", "X", ""],
    ["7", "DSRM Tahap 4: Demonstrasi Sistem pada Lingkungan LAN SMAN 1 Bunut", "", "", "", "", "X", ""],
    ["8", "DSRM Tahap 5: Pengujian Black Box Testing 49 Endpoint API", "", "", "", "", "X", ""],
    ["9", "DSRM Tahap 5: Evaluasi UAT, SUS, & Pengukuran Efisiensi Waktu (Paired)", "", "", "", "", "X", "X"],
    ["10", "DSRM Tahap 5: Pengujian Integritas & Konsistensi Data Lintas Modul", "", "", "", "", "", "X"],
    ["11", "Analisis Data Statistik & Pembahasan Hasil Evaluasi Artefak", "", "", "", "", "", "X"],
    ["12", "DSRM Tahap 6: Penyusunan Laporan Tesis Lengkap & Penulisan Artikel Ilmiah", "", "", "", "", "", "X"]
]

# Table 3.3: Traceability Matrix
TABLE_3_3_HEADERS = [
    "Rumusan Masalah", "Tujuan Khusus", "Tahap DSRM & TOGAF",
    "Instrumen & Sumber Data", "Metode Analisis", "Target Luaran"
]

TABLE_3_3_DATA = [
    [
        "RM-1: Perancangan 4 domain arsitektur enterprise.",
        "TK-1: Cetak biru arsitektur enterprise komprehensif.",
        "DSRM-3 / TOGAF ADM Fase A, B, C, D",
        "Pedoman Observasi (Lamp. 1), Wawancara (Lamp. 2), Rubrik EA (Lamp. 3)",
        "Architecture Gap Analysis & Content Validity (Aiken's V >= 0.75)",
        "Dokumen Cetak Biru (Blueprint) Arsitektur Enterprise 4 Domain."
    ],
    [
        "RM-2: Pemodelan proses bisnis To-Be terstandarisasi.",
        "TK-2: Model proses BPMN To-Be presensi, kasus, persuratan.",
        "DSRM-3 / TOGAF ADM Fase B (Business Arch)",
        "SOP Sekolah, Wawancara Staf & Guru, Dokumen Alur Kerja",
        "Business Process Modeling (BPMN 2.0) & Cross-functional Validation",
        "Diagram BPMN 2.0 To-Be Presensi, Kesiswaan/BK, dan Persuratan."
    ],
    [
        "RM-3: Pengembangan artefak sistem enterprise web modular.",
        "TK-3: Artefak sistem Django Ninja & React SPA terintegrasi.",
        "DSRM-3 / TOGAF ADM Fase C & D (App & Tech)",
        "OpenAPI Contract, Schema PostgreSQL 17, Redis Config, Source Code",
        "Modular Monolith Architecture, Pydantic Validation, JWT Security",
        "Artefak Sistem Informasi Enterprise Fungsional (49 Endpoint & 18 Screen Groups)."
    ],
    [
        "RM-4: Tingkat kelayakan fungsional, UAT, dan usability SUS.",
        "TK-4: Evaluasi Black Box 100%, UAT >= 80%, SUS >= 70.",
        "DSRM-5 / TOGAF ADM Fase G (Governance)",
        "Black Box Matrix (Lamp. 6), Kuesioner UAT (Lamp. 4), Kuesioner SUS (Lamp. 5)",
        "Functionality Pass Rate, Persentase UAT Likert, Formula Skor SUS Brooke",
        "Laporan Verifikasi Fungsional, Skor Akseptansi UAT, dan Skor Usability SUS."
    ],
    [
        "RM-5: Pengaruh sistem terhadap efisiensi waktu & konsistensi data.",
        "TK-5: Reduksi durasi tugas > 50% & data 100% konsisten.",
        "DSRM-5 / TOGAF ADM Fase G (Governance)",
        "Form Waktu Siklus (Lamp. 7), Form Konsistensi Data (Lamp. 8)",
        "Paired Samples t-test / Wilcoxon (alpha=0.05), Zero Disparity Audit",
        "Bukti Empiris Signifikansi Efisiensi Waktu dan Verifikasi Konsistensi Data."
    ]
]
