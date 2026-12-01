# Content for BAB I PENDAHULUAN

BAB1_TITLE = "BAB I\nPENDAHULUAN"

SECTIONS_BAB1 = [
    {
        "heading": "1.1 Latar Belakang Masalah",
        "paragraphs": [
            "Pendidikan menengah atas memegang peranan krusial dalam mencetak sumber daya manusia "
            "yang kompeten dan berkarakter guna menyongsong era transformasi digital nasional. Sejalan "
            "dengan amanat Undang-Undang Republik Indonesia Nomor 20 Tahun 2003 tentang Sistem Pendidikan "
            "Nasional dan Peraturan Pemerintah Nomor 57 Tahun 2021 tentang Standar Nasional Pendidikan, "
            "pengelolaan satuan pendidikan dituntut untuk menerapkan prinsip tata kelola yang transparan, "
            "akuntabel, efisien, dan berorientasi pada peningkatan mutu layanan secara berkelanjutan. "
            "Efektivitas tata kelola kelembagaan sekolah tidak hanya ditentukan oleh kualitas proses belajar "
            "mengajar di kelas, tetapi juga sangat ditopang oleh keandalan tata kelola administrasi operasional "
            "yang mencakup pengelolaan data induk peserta didik, pendataan kehadiran harian, pemantauan "
            "kedisiplinan dan rekam jejak bimbingan konseling, manajemen kepegawaian guru dan tenaga kependidikan, "
            "hingga pelayanan persuratan dinas.",

            "Sekolah Menengah Atas Negeri (SMAN) 1 Bunut yang berlokasi di Kecamatan Bunut, Kabupaten "
            "Pelalawan, Provinsi Riau, merupakan institusi pendidikan negeri rujukan yang saat ini mengelola "
            "533 peserta didik aktif, 50 orang guru dan tenaga kependidikan (GTK), serta 51 rombongan belajar. "
            "Skala operasional yang terus berkembang ini menuntut ketersediaan dukungan sistem administrasi yang "
            "cepat, akurat, dan terintegrasi lintas unit kerja. Namun, berdasarkan observasi pendahuluan dan telaah "
            "dokumentasi internal sekolah, praktik tata kelola administrasi operasional di SMAN 1 Bunut hingga saat "
            "ini masih mengandalkan pencatatan berbasis kertas (paper-based) yang tersebar ke dalam sedikitnya "
            "tujuh buku administrasi fisik mandiri, serta didampingi berkas spreadsheet elektronik personal yang "
            "dikelola secara terisolasi oleh masing-masing unit kerja.",

            "Praktik administrasi yang terfragmentasi (silo data) tersebut menimbulkan berbagai gejala masalah empiris "
            "yang nyata pada tataran operasional harian. Pada unit kurikulum dan pembelajaran, pencatatan presensi "
            "kehadiran siswa dilakukan secara manual pada buku absen kelas oleh guru piket dan guru mata pelajaran. "
            "Dalam satu semester, tercatat volume transaksi presensi mencapai lebih dari 11.000 rekaman presensi "
            "individual siswa. Karena ketiadaan repositori terpusat, rekapitulasi tingkat kehadiran siswa harus "
            "dilakukan secara manual pada akhir bulan atau akhir semester oleh wali kelas dengan membuka kembali "
            "lembaran fisik buku absensi satu per satu. Proses rekapitulasi konvensional ini membutuhkan waktu kerja "
            "antara 3 hingga 5 hari kerja bagi seorang wali kelas, dengan risiko kesalahan hitung (human error) dan "
            "disparitas angka absensi yang sangat tinggi.",

            "Permasalahan serupa terjadi pada koordinasi antara unit kesiswaan dan layanan Bimbingan Konseling (BK). "
            "Buku pelanggaran kedisiplinan siswa dicatat secara terpisah oleh guru piket di meja piket, sementara catatan "
            "tindak lanjut konseling disimpan pada buku konseling tertutup di ruang BK. Berdasarkan data historis sekolah, "
            "terdapat sekitar 74 kasus pelanggaran kedisiplinan dan pembinaan siswa dalam setahun yang penanganannya "
            "sering kali terlambat karena wali kelas dan guru BK tidak memperoleh informasi secara real-time saat "
            "akumulasi poin pelanggaran siswa telah melampaui batas toleransi pembinaan. Tidak jarang, siswa yang "
            "memerlukan intervensi konseling intensif baru teridentifikasi menjelang rapat dewan guru penentuan kenaikan "
            "kelas atau kelulusan, sehingga menghilangkan momentum pembinaan preventif.",

            "Pada unit tata usaha (TU), pengelolaan pelayanan persuratan—seperti surat keterangan aktif sekolah, surat "
            "rekomendasi beasiswa, surat dispensasi, dan disposisi surat dinas masuk—masih bergantung pada pengetikan ulang "
            "biodata siswa dan pencatatan manual pada buku agenda registrasi nomor surat. Dalam setahun, staf tata usaha "
            "memproses lebih dari 170 permohonan persuratan administratif dan mengelola sedikitnya 130 berkas arsip privat. "
            "Pengulangan input data identitas siswa (seperti NISN, tempat tanggal lahir, nama orang tua, dan rombel) dari "
            "buku induk manual ke dalam draf template dokumen sering kali memakan waktu 20 hingga 45 menit per surat "
            "dan rentan terjadi salah ketik (typo). Di samping itu, ketiadaan sistem penomoran otomatis kerap memicu "
            "duplikasi nomor surat keluar dan menyulitkan pelacakan status persetujuan dari pimpinan sekolah.",

            "Kondisi As-Is tersebut menunjukkan adanya kesenjangan yang lebar terhadap kondisi ideal (To-Be) yang "
            "diinginkan. Secara ideal, sebuah institusi pendidikan menengah memerlukan arsitektur data tunggal (Single "
            "Source of Truth) di mana data master peserta didik dan tenaga kependidikan hanya diinput satu kali dan "
            "dapat diakses secara konsisten oleh seluruh modul layanan bisnis. Guru kelas seharusnya dapat mencatat "
            "presensi harian secara massal dalam hitungan menit melalui antarmuka web yang terhubung langsung dengan "
            "kalkulasi kehadiran otomatis; unit kesiswaan dan BK menerima notifikasi instan ketika seorang siswa mencapai "
            "ambang batas poin pelanggaran; pemohon surat dapat memantau status pengajuan secara transparan dengan nomor "
            "surat otomatis; dan Kepala Sekolah dapat memantau indikator kinerja operasional secara menyeluruh melalui "
            "sebuah dashboard eksekutif terpadu tanpa harus menunggu rekapitulasi fisik berkala.",

            "Untuk mengatasi kesenjangan struktural tersebut, pendekatan parsial berupa pembuatan aplikasi pencatatan "
            "kecil yang terpisah-pisah terbukti tidak efektif karena hanya memindahkan masalah silo data dari kertas ke "
            "aplikasi terisolasi lainnya. Oleh karena itu, diperlukan perancangan arsitektur tingkat enterprise yang "
            "mampu memetakan keselarasan antara strategi tata kelola sekolah, proses bisnis terstandarisasi, struktur "
            "data terpadu, aplikasi modular, serta infrastruktur teknologi informasi yang adaptif. Kerangka kerja The Open "
            "Group Architecture Framework (TOGAF 9.2) dengan metode Architecture Development Method (ADM) menyediakan "
            "panduan metodologis komprehensif dalam memodelkan empat domain arsitektur enterprise: Arsitektur Bisnis, "
            "Arsitektur Data, Arsitektur Aplikasi, dan Arsitektur Teknologi, sehingga menjamin konsistensi integrasi "
            "lintas fungsi organisasi sekolah.",

            "Di sisi metodologi penelitian ilmiah rekayasa sistem informasi, penerapan Design Science Research "
            "Methodology (DSRM) yang dirumuskan oleh Peffers et al. (2007) menjadi landasan yang sangat tepat. DSRM "
            "menawarkan siklus penelitian berorientasi artefak (artifact-oriented) yang sistematis melalui enam tahapan "
            "kerja: identifikasi masalah dan motivasi, perumusan tujuan solusi, perancangan dan pengembangan artefak, "
            "demonstrasi operasional, evaluasi artefak secara ilmiah dan empiris, serta komunikasi hasil penelitian. "
            "Melalui perpaduan DSRM dan TOGAF ADM, penelitian ini tidak hanya menghasilkan cetak biru (blueprint) di atas "
            "kertas, melainkan merealisasikannya ke dalam bentuk artefak perangkat lunak fungsional yang dapat diuji coba "
            "dan diukur efektivitasnya secara nyata di lingkungan operasional SMA Negeri 1 Bunut.",

            "Kajian terhadap penelitian-penelitian terdahulu menunjukkan bahwa sebagian besar penelitian enterprise "
            "architecture pada sektor pendidikan menengah di Indonesia hanya berhenti pada tahap usulan cetak biru (blueprint) "
            "konseptual tanpa melanjutkan ke tahap implementasi artefak perangkat lunak fungsional (misalnya: Hidayat et al., "
            "2020; Pratama & Wardani, 2021). Sebaliknya, penelitian perangkat lunak sistem informasi sekolah yang ada "
            "umumnya berfokus pada pembangunan prototipe fungsional tanpa landasan arsitektur enterprise yang matang, serta "
            "tidak melakukan evaluasi kuantitatif terhadap efisiensi waktu kerja dan integritas data lintas modul (misalnya: "
            "Susanto et al., 2022). Dengan demikian, terdapat research gap yang nyata dalam literatur mengenai perancangan "
            "dan evaluasi empiris sistem informasi enterprise sekolah yang menyeluruh mulai dari arsitektur konseptual "
            "hingga pengujian dampak operasional.",

            "Berdasarkan latar belakang, urgensi penyelesaian masalah, serta kesenjangan penelitian tersebut, maka "
            "penelitian tesis ini mengusulkan sebuah penelitian yang komprehensif dengan judul: \"PENGEMBANGAN DAN "
            "EVALUASI SISTEM INFORMASI ENTERPRISE UNTUK EFISIENSI ADMINISTRASI SEKOLAH MENENGAH ATAS NEGERI 1 BUNUT\". "
            "Penelitian ini diharapkan mampu memberikan kontribusi keilmuan yang signifikan dalam bidang rekayasa sistem "
            "informasi enterprise institusi pendidikan, sekaligus memberikan kontribusi praktis yang terukur dalam "
            "mengoptimalkan efisiensi, akurasi, dan kualitas tata kelola administrasi pada SMA Negeri 1 Bunut."
        ]
    },
    {
        "heading": "1.2 Perumusan Masalah",
        "paragraphs": [
            "Berdasarkan uraian latar belakang masalah yang telah dipaparkan, permasalahan pokok yang menjadi "
            "fokus penyelidikan dalam penelitian ini dirumuskan ke dalam pertanyaan-pertanyaan penelitian sebagai berikut:",
            
            "1. Bagaimana merancang arsitektur enterprise empat domain (bisnis, data, aplikasi, dan teknologi) yang selaras dengan kebutuhan tata kelola administrasi operasional pada SMA Negeri 1 Bunut menggunakan kerangka kerja TOGAF 9.2 ADM?",
            "2. Bagaimana pemodelan proses bisnis To-Be yang terstandarisasi untuk mengeliminasi duplikasi kerja, redundansi pencatatan, dan keterlambatan alur informasi pada layanan presensi, kesiswaan, dan persuratan sekolah?",
            "3. Bagaimana mengembangkan artefak sistem informasi enterprise berbasis web modular monolith dengan arsitektur REST API dan Single Page Application yang aman, responsif, dan terintegrasi lintas modul?",
            "4. Bagaimana tingkat kelayakan fungsional, akseptansi pengguna (user acceptance), dan kebergunaan (usability) dari artefak sistem informasi enterprise yang dikembangkan berdasarkan evaluasi dari enam peran pemangku kepentingan sekolah?",
            "5. Bagaimana pengaruh penerapan sistem informasi enterprise terhadap peningkatan efisiensi waktu kerja operasional administrasi dan konsistensi data lintas unit kerja di SMA Negeri 1 Bunut?"
        ]
    },
    {
        "heading": "1.3 Tujuan Penelitian",
        "subsections": [
            {
                "heading": "1.3.1 Tujuan Umum",
                "paragraphs": [
                    "Tujuan umum dari penelitian ini adalah untuk merancang, mengembangkan, dan mengevaluasi "
                    "Sistem Informasi Enterprise (SIE) terintegrasi berbasis kerangka kerja TOGAF ADM dan metodologi "
                    "DSRM guna meningkatkan efisiensi, akuntabilitas, dan integritas tata kelola administrasi pada "
                    "Sekolah Menengah Atas Negeri 1 Bunut."
                ]
            },
            {
                "heading": "1.3.2 Tujuan Khusus",
                "paragraphs": [
                    "Secara khusus, penelitian ini diarahkan untuk mencapai sasaran-sasaran operasional sebagai berikut:",
                    "1. Menghasilkan cetak biru (blueprint) arsitektur enterprise empat domain (Arsitektur Bisnis, Arsitektur Data, Arsitektur Aplikasi, dan Arsitektur Teknologi) yang komprehensif bagi tata kelola administrasi SMAN 1 Bunut.",
                    "2. Menghasilkan pemodelan proses bisnis To-Be terstandarisasi menggunakan notasi Business Process Model and Notation (BPMN 2.0) yang mengoptimalkan alur presensi massal, kedisiplinan kesiswaan/BK, dan pelayanan persuratan.",
                    "3. Mengembangkan artefak sistem informasi enterprise berbasis web modular monolith yang mengintegrasikan 49 endpoint REST API Django Ninja, antarmuka Single Page Application React TypeScript Atomic Design, basis data relasional PostgreSQL 17 (18 tabel domain 3NF), dan Redis 7 in-memory cache/token blacklist.",
                    "4. Mengevaluasi kelayakan artefak sistem informasi enterprise melalui Black Box Testing (100% fungsionalitas valid), User Acceptance Testing (UAT) enam peran pengguna dengan target pencapaian >= 80% (kategori Sangat Layak), serta pengukuran System Usability Scale (SUS) dengan target skor >= 70 (kategori Good/Acceptable).",
                    "5. Mengukur secara empiris pengaruh penerapan artefak sistem informasi enterprise terhadap efisiensi waktu kerja operasional administrasi sekolah melalui uji beda berpasangan (Paired Samples t-test atau Wilcoxon Signed-Rank Test) dengan target reduksi waktu > 50%, serta memverifikasi ketiadaan disparitas data (100% data konsisten) lintas modul."
                ]
            },
            {
                "heading": "1.3.3 Manfaat Penelitian",
                "paragraphs": [
                    "Penelitian ini diharapkan mampu memberikan manfaat yang nyata dan bernilai strategis, baik dari perspektif teoretis maupun praktis:",
                    
                    "a. Manfaat Teoretis / Akademis:",
                    "1) Memberikan kontribusi metodologis mengenai integrasi praktis antara Design Science Research Methodology (DSRM) dan The Open Group Architecture Framework (TOGAF 9.2) ADM dalam pengembangan sistem informasi enterprise pada institusi pendidikan menengah tingkat atas.",
                    "2) Memperkaya literatur ilmiah di bidang Sistem Informasi Enterprise (SIE) dengan menyajikan bukti empiris kuantitatif terkait pengukuran dampak integrasi arsitektur terhadap efisiensi waktu siklus kerja (cycle time efficiency) dan konsistensi data relasional.",
                    "3) Menyediakan artefak cetak biru arsitektur, instrumen evaluasi (UAT, SUS, form efisiensi berpasangan), dan dokumentasi perancangan teknis yang dapat dijadikan rujukan komparatif bagi peneliti lain dalam rumpun ilmu komputer dan sistem informasi.",

                    "b. Manfaat Praktis:",
                    "1) Bagi SMA Negeri 1 Bunut: Menyediakan artefak sistem informasi enterprise yang operasional dan teruji guna mentransformasikan administrasi manual menjadi digital terintegrasi, menghemat waktu kerja staf dan guru, menghilangkan pencatatan ganda, serta menyajikan dashboard eksekutif real-time bagi Kepala Sekolah dalam pengambilan keputusan berbasis data.",
                    "2) Bagi Pengembang Sistem dan Praktisi TI: Menyajikan panduan perancangan arsitektur perangkat lunak modular monolith berkinerja tinggi berbasis Django Ninja, ASGI Granian, React SPA Atomic Design, dan PostgreSQL yang menerapkan fail-closed security policy dan optimistic concurrency control.",
                    "3) Bagi Dinas Pendidikan Provinsi Riau dan Pembuat Kebijakan: Menyajikan model acuan percontohan (best practice prototype) modernisasi tata kelola administrasi sekolah menengah negeri di wilayah Kabupaten Pelalawan dan Provinsi Riau yang dapat diadopsi pada satuan pendidikan sejenis."
                ]
            }
        ]
    },
    {
        "heading": "1.4 Ruang Lingkup Penelitian",
        "paragraphs": [
            "Agar pelaksanaan penelitian tetap terarah, fokus, dan mendalam sesuai dengan batasan sumber daya serta "
            "tujuan yang telah ditetapkan, maka ruang lingkup penelitian ini dibatasi pada aspek-aspek berikut:",

            "1. Ruang Lingkup Lokasi dan Organisasi: Penelitian dilaksanakan secara terpusat pada lingkungan administrasi SMA Negeri 1 Bunut, yang berkedudukan di Kecamatan Bunut, Kabupaten Pelalawan, Provinsi Riau.",

            "2. Ruang Lingkup Pengguna (Role-Based Access Control): Sistem dirancang dan dievaluasi untuk melayani enam peran aktor pengguna utama dengan matriks wewenang berbasis Role-Based Access Control (RBAC):",
            "   a. Administrator Sistem: Memiliki wewenang konfigurasi teknis sistem, manajemen akun pengguna, penetapan peran dan izin, pengelolaan cadangan data (backup), dan pemantauan jejak audit (audit log).",
            "   b. Kepala Sekolah: Memiliki akses monitoring menyeluruh melalui dashboard eksekutif, rekapitulasi data strategis, telaah laporan terpadu, serta persetujuan digital (approval) permohonan surat resmi.",
            "   c. Wakil Kepala Sekolah (Kurikulum dan Kesiswaan): Mengelola kalender akademik, master rombel/kelas, pembagian tugas mengajar guru, kebijakan tata tertib, serta monitoring kedisiplinan dan prestasi siswa lintas angkatan.",
            "   d. Wali Kelas dan Guru Mata Pelajaran: Mengelola pencatatan presensi kehadiran siswa secara harian dan per jam pelajaran, mencatat kejadian pelanggaran tata tertib dan prestasi siswa di kelasnya, serta mencetak rekap presensi rombel.",
            "   e. Guru Bimbingan Konseling (BK): Memantau akumulasi poin pelanggaran siswa, menerima notifikasi ambang batas kasus, mencatat rekam jejak bimbingan konseling, dan memberikan rekomendasi pembinaan siswa.",
            "   f. Tenaga Administrasi Sekolah (Tata Usaha): Mengelola buku induk siswa, administrasi kepegawaian GTK, verifikasi berkas permohonan persuratan, registrasi penomoran surat otomatis, dan pengarsipan dokumen privat.",

            "3. Ruang Lingkup Fungsional dan Modul Layanan: Sistem mencakup perancangan dan implementasi tujuh modul layanan operasional bisnis terpadu:",
            "   a. Modul Otentikasi dan Profil Pengguna (JWT Bearer Token dengan Blacklist Revocation pada Redis).",
            "   b. Modul Manajemen Master Data Akademik dan Kepegawaian (Siswa, GTK, Rombongan Belajar, Tahun Ajaran).",
            "   c. Modul Presensi Terpadu Siswa dan Guru (Pencatatan massal transaksi atomik dan kalkulasi agregat kehadiran).",
            "   d. Modul Kesiswaan, Tata Tertib, Prestasi, dan Bimbingan Konseling (Poin kumulatif dan peringatan threshold).",
            "   e. Modul Pelayanan Persuratan dan Disposisi Digital (Pengajuan online, verifikasi berkas, persetujuan digital, dan penomoran otomatis).",
            "   f. Modul Pelaporan Eksekutif dan Cetak Rekapitulasi (Generasi rekap format PDF resmi dan XLSX).",
            "   g. Modul Log Audit dan Penjaminan Integritas Keamanan (Pencatatan historis mutasi data otomatis).",

            "4. Batasan Sistem (Out of Scope):",
            "   a. Penelitian ini berfokus pada administrasi operasional tata kelola sekolah dan TIDAK mencakup Learning Management System (LMS) untuk pembelajaran daring, penugasan materi belajar, kuis online, atau ujian berbasis komputer (CBT).",
            "   b. Penelitian ini TIDAK mencakup modul akuntansi dan pengelolaan anggaran keuangan operasional sekolah (seperti Bantuan Operasional Sekolah / BOS atau komite sekolah), melainkan hanya mencatat transaksi berkas administrasi non-keuangan.",
            "   c. Integrasi data difokuskan pada basis data internal sekolah dengan skema 18 tabel relasional berorientasi Single Source of Truth, dan belum mencakup pertukaran data API langsung secara real-time ke sistem DAPODIK Kemendikbudristek."
        ]
    }
]
