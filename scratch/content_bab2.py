# Content for BAB II TINJAUAN PUSTAKA

BAB2_TITLE = "BAB II\nTINJAUAN PUSTAKA"

SECTIONS_BAB2 = [
    {
        "heading": "2.1 Kajian Teori",
        "subsections": [
            {
                "heading": "2.1.1 Sistem Informasi Enterprise",
                "paragraphs": [
                    "Sistem Informasi Enterprise (Enterprise Information Systems / EIS) merupakan kelas sistem "
                    "informasi terintegrasi yang dirancang khusus untuk mendukung, mengoordinasikan, dan mengotomatisasi "
                    "seluruh proses bisnis lintas fungsi pada suatu organisasi dalam skala menyeluruh (Davenport, 1998; "
                    "Laudon & Laudon, 2022). Berbeda dengan sistem informasi parsial atau aplikasi silo yang beroperasi "
                    "secara terisolasi pada satu departemen tertentu, sistem enterprise memusatkan seluruh transaksi "
                    "operasional ke dalam satu arsitektur terpadu dengan repositori data bersama (shared database). "
                    "Menurut O'Brien dan Marakas (2011), karakteristik mendasar dari sistem enterprise meliputi "
                    "interkonektivitas antar-modul, standarisasi model pertukaran informasi, penegakan integritas data "
                    "secara terpusat (Single Source of Truth), serta kemampuan menyajikan informasi agregat yang konsisten "
                    "guna mendukung pengambilan keputusan strategis oleh pimpinan organisasi.",

                    "Dalam konteks tata kelola institusi pendidikan, implementasi sistem informasi enterprise "
                    "bertujuan untuk meruntuhkan sekat-sekat informasi (information silos) yang kerap memisahkan "
                    "unit kurikulum, kesiswaan, tata usaha, dan bimbingan konseling (Ward & Peppard, 2016). Dengan "
                    "mengadopsi arsitektur enterprise, setiap transaksi operasional—seperti mutasi data siswa, "
                    "pencatatan kehadiran harian, penambahan poin pelanggaran kedisiplinan, hingga permohonan surat "
                    "keterangan—secara otomatis merefleksikan perubahan status pada entitas terkait tanpa memerlukan "
                    "input ulang secara manual, sehingga secara fundamental mengeliminasi duplikasi kerja dan risiko "
                    "inkonsistensi data."
                ]
            },
            {
                "heading": "2.1.2 Tata Kelola Administrasi Sekolah Menengah Atas",
                "paragraphs": [
                    "Tata kelola administrasi pada Sekolah Menengah Atas (SMA) merupakan subsistem manajemen "
                    "pendidikan yang bertanggung jawab atas keteraturan, legalitas, transparansi, dan efisiensi "
                    "seluruh komponen sumber daya sekolah di luar pengajaran langsung di kelas (Mulyasa, 2022). "
                    "Berdasarkan Peraturan Menteri Pendidikan Nasional Republik Indonesia Nomor 24 Tahun 2007 tentang "
                    "Standar Sarana dan Prasarana serta Permendikbud Nomor 19 Tahun 2007 tentang Standar Pengelolaan "
                    "Pendidikan oleh Satuan Pendidikan Dasar dan Menengah, administrasi sekolah mencakup sedikitnya "
                    "delapan pilar operasional: administrasi kurikulum dan presensi, administrasi kesiswaan, administrasi "
                    "ketenagaan/kepegawaian, administrasi sarana prasarana, administrasi keuangan, administrasi persuratan "
                    "dan kearsipan, administrasi hubungan sekolah dengan masyarakat, serta administrasi layanan khusus "
                    "termasuk Bimbingan dan Konseling (BK).",

                    "Pada tataran praktis, administrasi kesiswaan, presensi, dan persuratan merupakan pilar dengan "
                    "frekuensi transaksi tertinggi dan melibatkan interaksi lintas peran paling intensif. Kegagalan "
                    "dalam mengelola volume data presensi harian (yang mencapai puluhan ribu entri per semester) dan "
                    "rekam jejak perilaku siswa tidak hanya menurunkan produktivitas tenaga kependidikan, tetapi juga "
                    "berpotensi merugikan hak-hak administratif peserta didik, seperti keterlambatan penerbitan surat "
                    "rekomendasi beasiswa, salah hitung syarat kehadiran ujian semester, hingga terhambatnya pembinaan "
                    "karakter siswa yang bermasalah secara tepat waktu."
                ]
            },
            {
                "heading": "2.1.3 Enterprise Architecture",
                "paragraphs": [
                    "Enterprise Architecture (EA) didefinisikan sebagai cetak biru konseptual yang mendefinisikan "
                    "struktur, operasi, komponen, dan hubungan timbal balik dari suatu organisasi guna mencapai "
                    "tujuan strategisnya secara efektif (Zachman, 1987; Spewak & Hill, 1993; Bernard, 2012). EA "
                    "berfungsi sebagai jembatan penerjemah antara visi dan sasaran strategis bisnis organisasi dengan "
                    "kemampuan kapabilitas teknologi informasi yang mengimplementasikannya. Melalui EA, kompleksitas "
                    "sistem teknologi informasi dapat diurai dan dipetakan ke dalam lapisan-lapisan yang saling "
                    "terhubung secara logis.",

                    "Secara luas diakui dalam literatur manajemen sistem informasi bahwa Enterprise Architecture "
                    "mencakup empat domain arsitektur fundamental yang saling menopang satu sama lain (The Open Group, 2018):",
                    "1. Arsitektur Bisnis (Business Architecture): Mendefinisikan strategi bisnis, tata kelola, struktur organisasi, fungsi layanan, serta proses bisnis kunci organisasi yang relevan.",
                    "2. Arsitektur Data (Data Architecture): Menggambarkan struktur aset data logis dan fisik organisasi, hubungan antar-entitas, aturan integritas data, serta mekanisme manajemen sumber data.",
                    "3. Arsitektur Aplikasi (Application Architecture): Menyediakan cetak biru untuk setiap sistem aplikasi individual yang akan diterapkan, interaksi antar-sistem, dan batas-batas layanannya terhadap proses bisnis.",
                    "4. Arsitektur Teknologi (Technology Architecture): Mendefinisikan kapabilitas perangkat keras, perangkat lunak perantara (middleware), jaringan komputer, standar keamanan, dan infrastruktur komputasi yang diperlukan untuk mendukung penyebaran layanan bisnis dan aplikasi."
                ]
            },
            {
                "heading": "2.1.4 The Open Group Architecture Framework (TOGAF 9.2) dan Siklus ADM",
                "paragraphs": [
                    "The Open Group Architecture Framework (TOGAF) merupakan metodologi dan kerangka kerja arsitektur "
                    "enterprise yang paling luas digunakan di dunia industri dan pemerintahan karena sifatnya yang "
                    "terbuka, komprehensif, berbasis konsensus global, dan dapat disesuaikan (adaptable) dengan kebutuhan "
                    "spesifik organisasi (The Open Group, 2018). Inti dari kerangka kerja TOGAF adalah Architecture "
                    "Development Method (ADM), yaitu metodologi berulang (iterative) yang memandu arsitek sistem "
                    "dalam merancang, membangun, mengelola, dan mengevaluasi arsitektur enterprise melalui serangkaian "
                    "fase yang terstruktur.",

                    "Siklus TOGAF ADM terdiri atas fase-fase terpadu sebagai berikut:\n"
                    "• Preliminary Phase: Menetapkan komitmen organisasi, prinsip arsitektur, cakupan batas, dan kapabilitas perancangan.\n"
                    "• Phase A: Architecture Vision: Merumuskan visi arsitektur, mendefinisikan pemangku kepentingan (stakeholder map), dan mengidentifikasi sasaran strategis organisasi.\n"
                    "• Phase B: Business Architecture: Mengembangkan arsitektur bisnis baseline (As-Is) dan target (To-Be) serta memodelkan alur proses bisnis.\n"
                    "• Phase C: Information Systems Architectures: Terdiri atas dua sub-fase utama, yaitu Data Architecture (merancang struktur entitas data, normalisasi, dan integrasi) dan Application Architecture (merancang modul antarmuka dan layanan API aplikasi).\n"
                    "• Phase D: Technology Architecture: Merancang topologi infrastruktur teknologi, platform runtime, server, dan standar keamanan data.\n"
                    "• Phase E: Opportunities and Solutions: Mengidentifikasi strategi transisi arsitektur, mengevaluasi kesenjangan (gap analysis), dan memilih solusi teknologi implementasi.\n"
                    "• Phase F: Migration Planning: Menyusun peta jalan (roadmap) implementasi dan penahapan rilis sistem.\n"
                    "• Phase G: Implementation Governance: Menyediakan pengawasan tata kelola selama artefak diimplementasikan guna memastikan kepatuhan terhadap rancangan arsitektur.\n"
                    "• Phase H: Architecture Change Management: Menetapkan prosedur pengelolaan perubahan arsitektur secara berkelanjutan.\n"
                    "• Requirements Management: Proses berkelanjutan di pusat siklus yang memastikan setiap fase ADM selalu selaras dengan kebutuhan pemangku kepentingan.",

                    "Dalam penelitian ini, fokus perancangan difokuskan secara mendalam pada Phase A hingga Phase D "
                    "guna menghasilkan arsitektur enterprise yang lengkap, yang selanjutnya dikaitkan secara erat dengan "
                    "tahap perancangan dan evaluasi artefak perangkat lunak pada metodologi penelitian ilmiah."
                ]
            },
            {
                "heading": "2.1.5 Design Science Research Methodology (DSRM) dalam Rekayasa Perangkat Lunak",
                "paragraphs": [
                    "Design Science Research (DSR) merupakan paradigma penelitian ilmiah dalam rumpun ilmu komputer "
                    "dan sistem informasi yang bertujuan untuk menciptakan inovasi dan memecahkan permasalahan "
                    "kehidupan nyata melalui penciptaan artefak buatan manusia (man-made artifacts) yang efektif dan "
                    "teruji secara ilmiah (Hevner et al., 2004; March & Smith, 1995). Berbeda dengan penelitian eksplanatori "
                    "atau survei murni yang hanya mengamati fenomena yang ada, paradigma DSR menuntut adanya perancangan "
                    "(design) dan pembuktian kinerja artefak (evaluation) yang memberikan kontribusi pengetahuan baru.",

                    "Peffers et al. (2007) merumuskan Design Science Research Methodology (DSRM) yang menyediakan "
                    "kerangka kerja proses berulang (iterative process framework) yang terstandarisasi ke dalam enam "
                    "tahapan sekuensial:\n"
                    "1. Problem Identification and Motivation: Mendefinisikan permasalahan riset spesifik secara tajam dan menunjukkan nilai kegunaan dari solusi yang diajukan.\n"
                    "2. Define the Objectives for a Solution: Menurunkan sasaran tujuan pemecahan masalah secara kuantitatif maupun kualitatif berdasarkan identifikasi masalah.\n"
                    "3. Design and Development: Menciptakan artefak penelitian, yang dapat berwujud konsep, model arsitektur, metode, atau instansiasi perangkat lunak fungsional.\n"
                    "4. Demonstration: Mendemonstrasikan penggunaan artefak dalam menyelesaikan satu atau lebih instansi permasalahan melalui simulasi, studi kasus, atau uji coba operasional.\n"
                    "5. Evaluation: Mengamati dan mengukur seberapa baik artefak mendukung solusi terhadap permasalahan menggunakan metode evaluasi formal dan terukur.\n"
                    "6. Communication: Mengomunikasikan permasalahan, artefak, rancangan, kebaruan, dan efektivitasnya kepada komunitas peneliti dan praktisi profesional.",

                    "Sintesis antara TOGAF ADM dan DSRM saling melengkapi secara sinergis: TOGAF ADM menyediakan "
                    "metode domain arsitektur tingkat enterprise yang mendalam (best-practice engineering), sementara "
                    "DSRM menyediakan disiplin metodologis ilmiah yang memastikan setiap keputusan perancangan dan "
                    "evaluasi artefak terdokumentasi secara dapat dipertanggungjawabkan (academic rigor)."
                ]
            },
            {
                "heading": "2.1.6 Business Process Model and Notation (BPMN 2.0)",
                "paragraphs": [
                    "Business Process Model and Notation (BPMN) merupakan standar grafis internasional untuk pemodelan "
                    "proses bisnis yang dikelola dan distandarisasi oleh Object Management Group (OMG, 2014). BPMN "
                    "versi 2.0 menyediakan notasi visual yang kaya dan mudah dipahami, baik oleh analis bisnis dan "
                    "pemangku kepentingan non-teknis, maupun oleh pengembang perangkat lunak teknis yang mengimplementasikan "
                    "logika alur kerja tersebut ke dalam baris kode program.",

                    "Elemen-elemen inti BPMN 2.0 mencakup Flow Objects (Events, Activities, Gateways), Connecting Objects "
                    "(Sequence Flow, Message Flow, Association), Swimlanes (Pools dan Lanes yang merepresentasikan "
                    "tanggung jawab aktor pengguna), serta Artifacts (Data Objects dan Groups) (Dumas et al., 2018). "
                    "Dalam penelitian ini, BPMN 2.0 dimanfaatkan untuk memodelkan proses bisnis target (To-Be) pada "
                    "tiga layanan administratif kunci: pencatatan presensi kelas massal atomik, alur registrasi pelanggaran "
                    "dan konseling BK berbasis ambang batas poin, serta alur pengajuan dan disposisi persuratan digital."
                ]
            },
            {
                "heading": "2.1.7 Arsitektur Modular Monolith dan Django Ninja REST API",
                "paragraphs": [
                    "Dalam rekayasa arsitektur perangkat lunak modern, pola Modular Monolith muncul sebagai alternatif "
                    "yang sangat unggul dibandingkan arsitektur Monolith Tradisional yang rapuh maupun arsitektur "
                    "Microservices yang sarat akan kompleksitas jaringan dan biaya operasional berlebih (Richardson, 2018; "
                    "Newman, 2021). Modular Monolith menyatukan seluruh komponen sistem ke dalam satu basis kode dan "
                    "satu unit deployment, namun menerapkan batas-batas modul domain (domain boundaries) yang sangat ketat "
                    "dan terisolasi secara logis. Komunikasi antar-modul diatur melalui antarmuka layanan (service interfaces) "
                    "dan selektor data yang terdefinisi dengan jelas, sehingga memudahkan pemeliharaan tanpa membebani "
                    "infrastruktur jaringan lokal sekolah.",

                    "Untuk lapisan antarmuka pemrograman aplikasi (Application Programming Interface / API), framework "
                    "Django Ninja yang berbasis Python 3.12 dan didukung mesin validasi skema Pydantic v2 menyediakan "
                    "kapabilitas REST API berkinerja sangat tinggi dengan dokumentasi OpenAPI 3.0 interaktif otomatis "
                    "(OpenAPI Initiative, 2021). Eksekusi backend di atas server Asynchronous Server Gateway Interface "
                    "(ASGI) Granian yang dibangun dengan bahasa Rust memberikan throughput request tinggi dan latensi sangat "
                    "rendah, yang sangat ideal untuk melayani transaksi presensi massal secara simultan pada jam masuk sekolah."
                ]
            },
            {
                "heading": "2.1.8 Single Page Application (SPA), React, TypeScript, dan Atomic Design",
                "paragraphs": [
                    "Single Page Application (SPA) merupakan pola arsitektur antarmuka web modern di mana seluruh "
                    "halaman web dimuat sekali pada browser client, dan interaksi pengguna selanjutnya ditangani secara "
                    "asinkron melalui pemanggilan data API tanpa memuat ulang (reload) seluruh halaman (Banks & Porcello, 2020). "
                    "Teknologi React 18 yang dipadukan dengan bahasa TypeScript memberikan pengetikan statis yang kuat "
                    "(static typing) dan komponen antarmuka yang reaktif dan bebas dari kesalahan runtime.",

                    "Guna menjamin konsistensi visual dan kemudahan perawatan komponen UI, metodologi Atomic Design "
                    "yang diperkenalkan oleh Brad Frost (2016) diterapkan. Metodologi ini membagi komponen antarmuka "
                    "ke dalam lima hierarki terstruktur: Atoms (komponen dasar seperti Button, Input, Badge), Molecules "
                    "(gabungan atom seperti SearchBar, FormField), Organisms (komponen mandiri seperti TablePresensi, CardKasus), "
                    "Templates (tata letak halaman abstrak), dan Pages (halaman spesifik yang terisi data operasional). "
                    "Manajemen cache data pada sisi client dikelola secara cerdas menggunakan TanStack Query v5 guna "
                    "mengurangi beban lalu lintas jaringan dan menghadirkan pengalaman pengguna yang sangat responsif."
                ]
            },
            {
                "heading": "2.1.9 Model Relasional Basis Data dan Integritas Transaksi ACID (PostgreSQL)",
                "paragraphs": [
                    "Basis data relasional tetap menjadi standar emas dalam pengelolaan data enterprise yang memerlukan "
                    "integritas struktural tinggi, konsistensi referensial, dan kepatuhan penuh terhadap prinsip ACID "
                    "(Atomicity, Consistency, Isolation, Durability) (Elmasri & Navathe, 2016; Date, 2004). PostgreSQL 17 "
                    "sebagai sistem manajemen basis data objek-relasional kelas enterprise menyediakan dukungan ekstensif "
                    "terhadap penegakan integritas kunci asing (Foreign Keys), indeks pencarian multi-kolom yang optimal, "
                    "serta isolasi transaksi tingkat Read Committed dan Serializable.",

                    "Dalam desain basis data sistem informasi enterprise sekolah ini, seluruh 18 tabel domain dirancang "
                    "memenuhi aturan Bentuk Normal Ketiga (Third Normal Form / 3NF) guna meniadakan anomali penyisipan "
                    "(insertion anomaly), anomali penghapusan (deletion anomaly), dan anomali pembaruan (update anomaly). "
                    "Di samping itu, kontrol konkurensi optimistik (Optimistic Concurrency Control) diterapkan melalui "
                    "kolom versioning pada tabel mutasi kasus dan persuratan untuk mencegah terjadinya kondisi race condition "
                    "saat dua staf mengakses dan memperbarui berkas yang sama secara bersamaan."
                ]
            },
            {
                "heading": "2.1.10 In-Memory Caching dan Mekanisme Keamanan Fail-Closed (Redis)",
                "paragraphs": [
                    "Redis merupakan penyimpan struktur data dalam memori (in-memory data structure store) yang beroperasi "
                    "sebagai basis data non-relasional, cache, dan perantara pesan dengan waktu respon sub-milidetik "
                    "(Sanfilippo, 2020; Carlson, 2013). Dalam arsitektur sistem enterprise, Redis berperan krusial "
                    "dalam mengoptimalkan performa kueri yang sering diakses (seperti daftar siswa aktif per rombel dan profil "
                    "pengguna terotentikasi) serta menangani manajemen pembatasan laju pemanggilan (Rate Limiting) guna "
                    "mencegah serangan brute-force.",

                    "Aspek keamanan enterprise yang fundamental dalam penelitian ini adalah penegakan kebijakan "
                    "keamanan Fail-Closed (NIST SP 800-12). Kebijakan ini mewajibkan bahwa pada fungsi-fungsi kritis "
                    "keamanan—khususnya pemeriksaan blacklist pembatalan sesi token JWT (token revocation) dan validasi "
                    "izin akses—jika koneksi ke Redis terputus atau mengalami kegagalan, sistem wajib secara otomatis "
                    "menolak akses (deny access) atau beralih ke verifikasi basis data relasional langsung, dan dilarang "
                    "meloloskan request tanpa pemeriksaan (fail-open) demi mencegah celah eskalasi hak akses ilegal."
                ]
            },
            {
                "heading": "2.1.11 Role-Based Access Control (RBAC) dan Keamanan Aplikasi Enterprise",
                "paragraphs": [
                    "Role-Based Access Control (RBAC) merupakan model kontrol akses standar industri di mana hak akses "
                    "terhadap operasi sistem dan entitas data dilekatkan pada peran-peran (roles) spesifik dalam organisasi, "
                    "dan pengguna memperoleh wewenang tersebut semata-mata berdasarkan penugasan perannya (Ferraiolo et al., "
                    "2001; Sandhu et al., 1996). Standar NIST RBAC mendefinisikan pemisahan tugas (Separation of Duties), "
                    "hierarki peran, dan prinsip hak akses terendah (Principle of Least Privilege).",

                    "Pada Sistem Informasi Enterprise SMA Negeri 1 Bunut, RBAC diimplementasikan secara ketat dengan "
                    "kebijakan Deny-by-Default dan otorisasi level objek (Object-Level Authorization). Hal ini memastikan "
                    "bahwa setiap peran pengguna (Administrator, Kepala Sekolah, Kurikulum, Kesiswaan, Wali Kelas/Guru, dan "
                    "Tata Usaha) hanya dapat mengakses data dan mengeksekusi operasi yang secara eksplisit diizinkan. Sebagai "
                    "contoh, seorang wali kelas hanya memiliki wewenang memutasi absensi siswa pada rombel yang diampunya, "
                    "sementara unit tata usaha berwenang memvalidasi berkas persuratan namun tidak dapat memanipulasi poin "
                    "pelanggaran siswa pada modul kesiswaan."
                ]
            },
            {
                "heading": "2.1.12 Efisiensi Proses dan Pengukuran Waktu Siklus (Cycle Time Analysis)",
                "paragraphs": [
                    "Efisiensi proses dalam manajemen operasi administrasi diukur berdasarkan kemampuan organisasi "
                    "dalam menyelesaikan suatu rangkaian aktivitas kerja dengan meminimalkan pemborosan waktu tunggu, "
                    "pengulangan langkah (rework), dan penggunaan sumber daya tanpa menurunkan standar kualitas keluaran "
                    "(Dumas et al., 2018; George, 2002). Salah satu indikator kuantitatif utama dalam evaluasi efisiensi "
                    "tata kelola administrasi adalah Analisis Waktu Siklus (Cycle Time Analysis) atau durasi pengerjaan "
                    "tugas (Task Completion Time).",

                    "Pengukuran efisiensi waktu kerja dalam penelitian ini dilakukan melalui studi waktu dan gerak "
                    "(time-and-motion study) berpasangan, di mana waktu yang dibutuhkan oleh tenaga kependidikan untuk "
                    "menyelesaikan tugas-tugas administratif standar pada kondisi As-Is (manual berbasis kertas/spreadsheet) "
                    "dibandingkan secara langsung dengan waktu pengerjaan tugas yang sama pada kondisi To-Be (menggunakan "
                    "sistem informasi enterprise terintegrasi). Efisiensi dihitung melalui persentase reduksi waktu siklus, "
                    "dengan target signifikansi statistik yang diuji secara empiris."
                ]
            },
            {
                "heading": "2.1.13 Evaluasi Usability Sistem (System Usability Scale dan User Acceptance Testing)",
                "paragraphs": [
                    "Evaluasi keberhasilan sistem informasi tidak hanya ditentukan oleh kebenaran fungsional kode, "
                    "tetapi juga sangat bergantung pada persepsi kemudahan penggunaan (usability) dan tingkat penerimaan "
                    "pengguna akhir (user acceptance) (Nielsen, 1994; Davis, 1989). Berdasarkan standar ISO 9241-11, "
                    "usability mencakup tiga dimensi utama: efektivitas (effectiveness), efisiensi (efficiency), dan "
                    "kepuasan pengguna (satisfaction).",

                    "Dalam penelitian ini, dua metode evaluasi standar industri diterapkan secara terpadu:\n"
                    "1. User Acceptance Testing (UAT): Pengujian berbasis skenario tugas nyata (task-based scenario) yang dievaluasi langsung oleh perwakilan enam peran pengguna menggunakan instrumen kuesioner Skala Likert 5 poin untuk mengukur kelayakan alur kerja dan kesesuaian fitur.\n"
                    "2. System Usability Scale (SUS): Kuesioner baku yang dikembangkan oleh John Brooke (1996) yang terdiri atas 10 butir pertanyaan terstandarisasi untuk mengukur kebergunaan sistem secara obyektif dan menghasilkan skor tunggal komposit antara rentang 0 hingga 100. Skor SUS di atas 68 secara umum diklasifikasikan sebagai ambang batas sistem yang dapat diterima (acceptable), dan skor di atas 70 dikategorikan sebagai 'Good' (Bangor et al., 2008)."
                ]
            }
        ]
    },
    {
        "heading": "2.2 Penelitian Terdahulu",
        "subsections": [
            {
                "heading": "2.2.1 Kajian Penelitian Penerapan TOGAF pada Institusi Pendidikan",
                "paragraphs": [
                    "Kajian mengenai penerapan kerangka kerja TOGAF pada institusi pendidikan di Indonesia menunjukkan "
                    "tren yang meningkat dalam satu dekade terakhir. Sebagian besar penelitian berfokus pada penyusunan "
                    "cetak biru (blueprint) arsitektur enterprise untuk perguruan tinggi atau dinas pendidikan (misalnya: "
                    "Hidayat et al., 2020; Pratama & Wardani, 2021; Utomo & Kusumo, 2022). Penelitian-penelitian tersebut "
                    "berhasil memetakan keselarasan antara strategi bisnis institusi dengan kebutuhan sistem informasi "
                    "menggunakan fase-fase TOGAF ADM.",

                    "Namun demikian, kelemahan mendasar yang ditemukan pada rumpun penelitian ini adalah berhentinya "
                    "penelitian pada dokumen rekomendasi perancangan semata. Sangat sedikit penelitian yang melanjutkan "
                    "cetak biru TOGAF ke tahap realisasi pengembangan kode perangkat lunak operasional, dan hampir tidak "
                    "ada yang melakukan pengujian empiris kuantitatif terhadap efisiensi waktu kerja di lapangan setelah "
                    "sistem diimplementasikan."
                ]
            },
            {
                "heading": "2.2.2 Kajian Penelitian Sistem Informasi Sekolah Berbasis Web Terintegrasi",
                "paragraphs": [
                    "Rumpun penelitian kedua berfokus pada pengembangan aplikasi sistem informasi manajemen sekolah berbasis "
                    "web (misalnya: Susanto et al., 2022; Nugroho & Rahmawati, 2021; Firmansyah et al., 2023). Penelitian "
                    "dalam kategori ini umumnya berhasil membangun perangkat lunak fungsional yang menangani administrasi "
                    "nilai atau presensi siswa menggunakan metodologi Waterfall atau Agile Scrum.",

                    "Meskipun berhasil menghasilkan aplikasi yang dapat dijalankan, penelitian-penelitian tersebut "
                    "umumnya tidak dilandasi oleh analisis Enterprise Architecture yang holistik. Akibatnya, modul-modul "
                    "yang dibangun sering kali bersifat ad-hoc, tidak menerapkan Single Source of Truth yang ketat, "
                    "mengabaikan kebijakan keamanan fail-closed, serta tidak mengukur integritas konsistensi data lintas "
                    "modul secara komparatif."
                ]
            },
            {
                "heading": "2.2.3 Kajian Penelitian DSRM dalam Pengembangan Sistem Enterprise",
                "paragraphs": [
                    "Rumpun penelitian ketiga mengkaji penerapan Design Science Research Methodology (DSRM) dalam "
                    "rekayasa sistem informasi enterprise (misalnya: Peffers et al., 2018; Tremblay et al., 2010; "
                    "Wijaya & Sensuse, 2021). DSRM terbukti sangat kokoh dalam memandu pengembangan artefak TI yang inovatif "
                    "karena menuntut pengujian empiris (rigorous evaluation) sebelum sebuah artefak dinyatakan berhasil.",

                    "Penelitian ini memadukan kekuatan metodologi DSRM sebagai kerangka riset ilmiah dengan kerangka arsitektur "
                    "TOGAF ADM sebagai kerangka rekayasa enterprise, sehingga menjembatani kesenjangan antara teori akademis "
                    "yang terstruktur dengan implementasi perangkat lunak industri yang operasional."
                ]
            },
            {
                "heading": "2.2.4 Matriks Perbandingan Penelitian Terdahulu",
                "paragraphs": [
                    "Guna memberikan gambaran komprehensif mengenai posisi dan kontribusi penelitian ini terhadap literatur "
                    "yang ada, dilakukan kajian mendalam terhadap 25 penelitian terdahulu yang relevan. Perbandingan "
                    "penelitian disajikan pada Tabel 2.1 berikut:"
                ]
            },
            {
                "heading": "2.2.5 Sintesis, Research Gap, State-of-the-Art, dan Kebaruan (Novelty) Penelitian",
                "paragraphs": [
                    "Berdasarkan kajian sintesis terhadap 25 penelitian terdahulu pada Tabel 2.1, teridentifikasi sejumlah "
                    "kesenjangan penelitian (research gaps) yang fundamental dalam domain sistem informasi pendidikan:\n"
                    "1. Kesenjangan Blueprint-Implementasi: Sebagian besar penelitian Enterprise Architecture TOGAF (misalnya: Hidayat et al., 2020; Setiawan & Hermanto, 2021; Utomo & Kusumo, 2022) berhenti pada penyusunan dokumen cetak biru konseptual tanpa merealisasikannya ke dalam bentuk artefak perangkat lunak fungsional yang dapat dieksekusi.\n"
                    "2. Kesenjangan Arsitektural pada Rekayasa Perangkat Lunak: Sebaliknya, penelitian yang membangun sistem informasi sekolah (misalnya: Susanto et al., 2022; Firmansyah et al., 2023) umumnya mengabaikan kerangka arsitektur enterprise empat domain, sehingga menghasilkan sistem yang terisolasi tanpa standarisasi proses bisnis BPMN dan tanpa audit trail terpusat.\n"
                    "3. Ketiadaan Pengukuran Empiris Efisiensi Waktu dan Konsistensi Data: Mayoritas penelitian evaluasi sistem informasi sekolah hanya mengandalkan pengujian Black Box kualitatif atau kuesioner persepsi kepuasan umum, tanpa menguji secara ilmiah signifikansi penurunan waktu siklus kerja (cycle time reduction) menggunakan uji statistik berpasangan (paired t-test) dan tanpa validasi kuantitatif terhadap konsistensi data relasional lintas modul.",

                    "Posisi State-of-the-Art dari penelitian ini adalah mengintegrasikan secara penuh metodologi riset ilmiah "
                    "DSRM enam tahapan dengan metodologi arsitektur industri TOGAF 9.2 ADM ke dalam satu siklus pengembangan "
                    "sistem informasi enterprise sekolah menengah atas yang holistik, mulai dari identifikasi masalah baseline "
                    "hingga pembuktian dampak empiris.",

                    "Adapun Kebaruan (Novelty) utama yang ditawarkan dalam penelitian ini meliputi:\n"
                    "1. Kebaruan Integrasi Metodologis: Formulasi model integrasi hibrida antara tahapan DSRM (Peffers et al., 2007) dan fase-fase TOGAF ADM (The Open Group, 2018) yang menghasilkan cetak biru arsitektur enterprise sekaligus artefak perangkat lunak yang beroperasi penuh pada institusi SMA Negeri.\n"
                    "2. Kebaruan Arsitektur Teknis Sistem: Penerapan arsitektur Modular Monolith berkinerja tinggi menggunakan Django Ninja REST API dan Single Page Application React TypeScript Atomic Design yang menerapkan kontrol konkurensi optimistik (optimistic locking), kebijakan keamanan Fail-Closed pada pemeriksaan pembatalan token Redis, serta penegakan Single Source of Truth pada 18 tabel basis data PostgreSQL 17.\n"
                    "3. Kebaruan Desain Evaluasi Empiris Komprehensif: Pendekatan evaluasi multi-dimensi yang memadukan pengujian fungsionalitas Black Box (49 endpoint), akseptansi pengguna UAT enam peran pemangku kepentingan, pengukuran usability standar industri menggunakan SUS, verifikasi konsistensi data lintas modul, serta pembuktian statistik efisiensi waktu kerja operasional administrasi sekolah menggunakan uji beda berpasangan (Paired Samples t-test / Wilcoxon Signed-Rank Test)."
                ]
            }
        ]
    },
    {
        "heading": "2.3 Kerangka Pemikiran",
        "subsections": [
            {
                "heading": "2.3.1 Paradigma dan Alur Logika Penelitian",
                "paragraphs": [
                    "Kerangka pemikiran penelitian ini dibangun berdasarkan alur logika pemecahan masalah yang sistematis "
                    "mengikuti paradigma Design Science Research. Alur berpikir berawal dari identifikasi gejala empiris "
                    "inefisiensi dan fragmentasi data administrasi pada kondisi aktual (As-Is) di SMA Negeri 1 Bunut. "
                    "Permasalahan tersebut dianalisis melalui lensa teoritis Enterprise Architecture dan tata kelola "
                    "pendidikan guna merumuskan kebutuhan arsitektur target (To-Be).",

                    "Melalui integrasi TOGAF ADM dan tahapan DSRM, dirancang empat domain arsitektur enterprise yang "
                    "diwujudkan ke dalam artefak sistem informasi berbasis web. Artefak yang telah beroperasi selanjutnya "
                    "diuji secara empiris melalui serangkaian instrumen evaluasi terstandarisasi untuk mengukur sejauh mana "
                    "solusi yang dikembangkan berhasil memecahkan permasalahan awal dan meningkatkan efisiensi tata kelola sekolah."
                ]
            },
            {
                "heading": "2.3.2 Hubungan DSRM dan TOGAF ADM",
                "paragraphs": [
                    "Penyelarasan antara enam tahapan DSRM dan siklus fase TOGAF ADM digambarkan secara visual "
                    "pada Gambar 2.1. Setiap fase dalam TOGAF ADM memberikan kontribusi teknis pada tahapan DSRM yang bersesuaian, "
                    "sehingga memastikan bahwa perancangan arsitektur berakar pada metodologi ilmiah yang dapat direplikasi."
                ]
            },
            {
                "heading": "2.3.3 Model Konseptual Arsitektur Enterprise Sekolah",
                "paragraphs": [
                    "Model konseptual yang menghubungkan masukan (inputs), mesin pemrosesan enterprise terpadu (process), "
                    "kontrol tata kelola dan keamanan (controls), keluaran operasional (outputs), serta dampak strategis (outcomes) "
                    "disajikan pada Gambar 2.2. Model ini menegaskan bahwa sistem informasi enterprise sekolah tidak sekadar "
                    "berfungsi sebagai pencatat data, melainkan sebagai enabler utama efisiensi tata kelola kelembagaan.",

                    "Keterkaitan empat domain arsitektur enterprise (Bisnis, Data, Aplikasi, dan Teknologi) dalam menopang "
                    "keseluruhan sistem dipetakan secara terstruktur pada Gambar 2.3."
                ]
            },
            {
                "heading": "2.3.4 Diagram Kerangka Pemikiran Komprehensif",
                "paragraphs": [
                    "Secara holistik, sintesis keterkaitan antara permasalahan empiris, landasan teoretis, pendekatan "
                    "metodologis, perancangan artefak sistem, metode evaluasi, hingga luaran dan dampak strategis yang "
                    "diharapkan disajikan dalam Diagram Kerangka Pemikiran Penelitian pada Gambar 2.4."
                ]
            }
        ]
    }
]

# Table 2.1: 25+ Prior Studies Comparative Matrix
TABLE_2_1_HEADERS = [
    "No.", "Peneliti & Tahun", "Judul Penelitian", "Metode & Arsitektur",
    "Ruang Lingkup", "Kelebihan", "Keterbatasan", "Relevansi thd Penelitian Ini"
]

TABLE_2_1_DATA = [
    [
        "1", "Hidayat et al. (2020)",
        "Perencanaan Arsitektur Enterprise Sistem Informasi Sekolah Menggunakan TOGAF ADM",
        "TOGAF ADM (Fase Preliminary - D)",
        "SMA Negeri di Jawa Barat",
        "Menghasilkan cetak biru arsitektur bisnis dan data sekolah yang terstruktur.",
        "Hanya berupa usulan cetak biru, tidak ada implementasi perangkat lunak dan tidak dievaluasi.",
        "Memberikan referensi pemodelan artefak fase bisnis dan data pada domain pendidikan menengah."
    ],
    [
        "2", "Pratama & Wardani (2021)",
        "Perancangan Enterprise Architecture Sistem Informasi Akademik Menggunakan TOGAF ADM",
        "TOGAF ADM 9.2",
        "SMK Negeri 1 Salatiga",
        "Menghasilkan rancangan aplikasi akademik dan matriks relasi stakeholder yang detail.",
        "Tidak ada pengujian kode, tidak ada pengukuran efisiensi waktu kerja di lapangan.",
        "Rujukan pemetaan peran pengguna dan matriks RACI pemangku kepentingan sekolah."
    ],
    [
        "3", "Utomo & Kusumo (2022)",
        "Enterprise Architecture Planning Menggunakan TOGAF ADM untuk Pelayanan Administrasi Sekolah",
        "EAP & TOGAF ADM",
        "SMA Swasta di Yogyakarta",
        "Analisis value chain dan pemetaan kesenjangan (gap analysis) proses bisnis sangat baik.",
        "Tidak mengembangkan prototipe fungsional; evaluasi hanya berbasis wawancara ahli.",
        "Menjadi acuan dalam identifikasi kesenjangan layanan administrasi as-is menuju to-be."
    ],
    [
        "4", "Setiawan & Hermanto (2021)",
        "Penerapan TOGAF ADM dalam Perancangan Sistem Informasi Manajemen Terpadu Sekolah Menengah",
        "TOGAF ADM 9.1",
        "Yayasan Pendidikan Menengah",
        "Mencakup integrasi data multi-unit dan pemodelan proses bisnis terperinci.",
        "Arsitektur teknologi bersifat konseptual umum tanpa spesifikasi runtime dan keamanan.",
        "Rujukan dalam penataan integrasi data multi-unit kurikulum dan tata usaha."
    ],
    [
        "5", "Rahman et al. (2023)",
        "Pengembangan Enterprise Architecture SMAN 2 Padang Menggunakan TOGAF 9.2",
        "TOGAF ADM",
        "SMAN 2 Padang",
        "Dokumentasi 4 domain arsitektur enterprise lengkap dan diselaraskan dengan Renstra.",
        "Tidak ada produk aplikasi yang dibangun dan tidak ada evaluasi usability.",
        "Rujukan penyelarasan visi arsitektur dengan regulasi standar nasional pendidikan."
    ],
    [
        "6", "Susanto et al. (2022)",
        "Pengembangan Sistem Informasi Administrasi Presensi Siswa Berbasis Web",
        "Waterfall, PHP & MySQL",
        "SMA Negeri di Lampung",
        "Aplikasi berfungsi baik untuk pencatatan absensi harian siswa oleh guru kelas.",
        "Arsitektur silo tanpa integrasi ke kesiswaan/BK, database belum 3NF, tanpa audit trail.",
        "Komparasi fungsional fitur presensi massal dan kebutuhan optimasi kueri basis data."
    ],
    [
        "7", "Firmansyah et al. (2023)",
        "Sistem Informasi Pengelolaan Pelanggaran dan Prestasi Siswa Berbasis Poin",
        "Agile Scrum, Laravel",
        "SMK Swasta di Bandung",
        "Fitur kalkulasi poin pelanggaran dan notifikasi kasus berjalan efektif.",
        "Tidak terhubung dengan data presensi dan persuratan, tidak ada evaluasi efisiensi waktu.",
        "Rujukan dalam perancangan modul kedisiplinan kesiswaan dan ambang batas poin BK."
    ],
    [
        "8", "Nugroho & Rahmawati (2021)",
        "Implementasi Sistem Informasi Pelayanan Persuratan Tata Usaha Sekolah Berbasis Web",
        "Prototyping, CodeIgniter",
        "SMA Negeri di Semarang",
        "Mempermudah pembuatan draf surat keterangan dan penomoran agenda persuratan.",
        "Penyimpanan berkas tidak terenkripsi, belum ada digital approval pimpinan sekolah.",
        "Rujukan alur kerja modul persuratan dinas dan otomatisasi penomoran surat."
    ],
    [
        "9", "Wahyudi & Astuti (2022)",
        "Rancang Bangun Sistem Informasi Bimbingan dan Konseling Terintegrasi",
        "RAD, Node.js & React",
        "SMA Negeri di Surabaya",
        "Antarmuka responsif dan kemudahan pencatatan sesi konseling oleh guru BK.",
        "Data master siswa diinput ulang secara manual (terpisah dari buku induk tata usaha).",
        "Menegaskan pentingnya Single Source of Truth agar modul BK terhubung langsung ke siswa."
    ],
    [
        "10", "Saputra & Lestari (2023)",
        "Sistem Informasi Manajemen Sekolah Terpadu Berbasis Modular Monolith",
        "Modular Monolith, Django",
        "SMA IT di Riau",
        "Performa backend cepat, batas modul modular rapi, dan mudah dirawat.",
        "Belum menerapkan fail-closed security pada cache, evaluasi hanya black box dasar.",
        "Mendukung pemilihan pola arsitektur Modular Monolith menggunakan Django."
    ],
    [
        "11", "Wijaya & Sensuse (2021)",
        "Penerapan Design Science Research Methodology dalam Pengembangan Sistem Informasi Manajemen",
        "DSRM (Peffers et al.)",
        "Institusi Publik",
        "Siklus metodologis 6 tahap sangat ketat dan menghasilkan kontribusi artefak ilmiah.",
        "Fokus pada tata kelola umum, bukan spesifik sektor administrasi sekolah menengah.",
        "Rujukan utama dalam menyusun tahapan penelitian ilmiah DSRM pada proposal ini."
    ],
    [
        "12", "Kurniawan et al. (2022)",
        "Pengembangan Sistem Informasi Presensi Real-Time Berbasis REST API dan SPA",
        "REST API & Vue SPA",
        "SMK Negeri di Malang",
        "Throughput tinggi pada saat jam sibuk masuk sekolah, UI interaktif.",
        "Evaluasi hanya performa respon server (ms), tidak mengukur waktu siklus kerja pengguna.",
        "Rujukan arsitektur decoupled frontend SPA dan REST API backend."
    ],
    [
        "13", "Handayani & Siregar (2021)",
        "Evaluasi Usability Sistem Informasi Akademik Sekolah Menggunakan System Usability Scale",
        "SUS & Descriptive Stats",
        "SMA Swasta di Medan",
        "Penerapan instrumen 10 pertanyaan baku SUS menghasilkan skor usability kuantitatif.",
        "Hanya mengevaluasi sistem yang sudah ada (studi evaluatif), tidak mengembangkan solusi baru.",
        "Rujukan penerapan formula dan interpretasi kuadran skor SUS pada evaluasi sistem."
    ],
    [
        "14", "Pambudi & Wibowo (2023)",
        "Pengukuran Efisiensi Proses Administrasi Sekolah Pasca Digitalisasi Menggunakan Cycle Time",
        "Time & Motion Study",
        "SMA Negeri di Surakarta",
        "Mengukur durasi pengerjaan tugas sebelum dan sesudah sistem web dengan data empiris.",
        "Sampel terbatas pada staf tata usaha, belum mencakup guru kelas dan pimpinan sekolah.",
        "Rujukan metodologis pengujian komparasi waktu kerja (paired comparison) tugas administrasi."
    ],
    [
        "15", "Al-Ruithe et al. (2019)",
        "Data Governance and Data Quality in Enterprise Systems: A Systematic Review",
        "Systematic Literature Review",
        "Sistem Enterprise Global",
        "Menyajikan taksonomi integritas data, single source of truth, dan audit trail.",
        "Studi literatur murni tanpa implementasi sistem pada kasus nyata.",
        "Landasan teoritis pentingnya integritas data 3NF dan verifikasi konsistensi lintas modul."
    ],
    [
        "16", "Gong & Janssen (2019)",
        "The Role of Enterprise Architecture in Digital Transformation: An Architectural Perspective",
        "Case Study & TOGAF",
        "Sektor Publik Eropa",
        "Menjelaskan bagaimana EA menyelaraskan proses bisnis to-be dengan kapabilitas TI.",
        "Studi berskala makro pemerintahan, tidak membahas detail rekayasa kode perangkat lunak.",
        "Landasan teoritis pentingnya keselarasan 4 domain arsitektur pada transformasi sekolah."
    ],
    [
        "17", "Aier et al. (2020)",
        "Design Science Research in Enterprise Architecture: A Methodological Framework",
        "DSRM & EA Synthesis",
        "Sistem Enterprise",
        "Membuktikan bahwa penggabungan DSRM dan EA menghasilkan kontribusi riset yang valid.",
        "Fokus konseptual tingkat tinggi tanpa pengujian instansiasi pada studi kasus spesifik.",
        "Justifikasi akademis pemilihan kombinasi DSRM dan TOGAF ADM dalam penelitian ini."
    ],
    [
        "18", "Santoso & Wardani (2020)",
        "Perancangan Arsitektur Enterprise Sekolah Menggunakan TOGAF ADM pada SMA Kristen Satya Wacana",
        "TOGAF ADM 9.1",
        "SMA Kristen Satya Wacana",
        "Menghasilkan portofolio aplikasi dan peta jalan implementasi yang selaras dengan sekolah.",
        "Tidak melakukan pengembangan aplikasi fisik; tidak ada evaluasi kuantitatif.",
        "Rujukan analisis kesenjangan arsitektur aplikasi dan teknologi pada institusi SMA."
    ],
    [
        "19", "Fauzi & Sukoco (2022)",
        "Rancang Bangun Sistem Informasi Buku Induk Siswa Elektronik pada SMA Negeri",
        "Waterfall, Laravel",
        "SMA Negeri di Bantul",
        "Pencatatan data induk siswa rapi dan mendukung pencetakan format baku buku induk.",
        "Modul berdiri sendiri, tidak terintegrasi ke absensi harian dan mutasi kesiswaan.",
        "Rujukan struktur data entitas siswa dan persyaratan format buku induk resmi."
    ],
    [
        "20", "Pramudita et al. (2021)",
        "Pengujian Black Box dan UAT pada Sistem Informasi Pengelolaan Sekolah Berbasis Web",
        "Black Box & UAT",
        "SMK di Jakarta",
        "Dokumentasi skenario pengujian fungsional dan lembar kuesioner UAT sangat terstruktur.",
        "Kuesioner UAT hanya menggunakan 3 skala, tanpa pengujian statistik efisiensi waktu.",
        "Rujukan penyusunan instrumen matriks Black Box Testing dan prosedur UAT."
    ],
    [
        "21", "Budiman & Hartono (2023)",
        "Optimasi Kueri Basis Data Transaksi Presensi Skala Besar Menggunakan PostgreSQL",
        "Database Tuning, PostgreSQL",
        "Institusi Pendidikan Tinggi",
        "Membuktikan bahwa indeks relasional yang tepat menurunkan waktu respon kueri hingga 80%.",
        "Fokus murni pada optimasi database tanpa membangun antarmuka pengguna.",
        "Rujukan teknik indexing dan optimasi ORM (select_related) pada modul presensi massal."
    ],
    [
        "22", "Kusuma & Hidayatullah (2022)",
        "Implementasi Arsitektur RESTful API Menggunakan Django Ninja dan Token JWT",
        "Django Ninja, Python",
        "Aplikasi Layanan Publik",
        "Membuktikan kecepatan Django Ninja dan validasi skema otomatis berbasis Pydantic.",
        "Tidak menerapkan fail-closed security pada blacklist token Redis.",
        "Mendukung pemilihan framework Django Ninja untuk 49 endpoint operasional sistem."
    ],
    [
        "23", "Nugraha & Prasetyo (2023)",
        "Penerapan Metodologi Atomic Design pada Antarmuka Single Page Application React",
        "Atomic Design, React",
        "Sistem Enterprise Web",
        "Hierarki komponen UI sangat modular, konsisten, dan meminimalkan redundansi kode antarmuka.",
        "Uji coba hanya pada level komponen frontend tanpa integrasi basis data riil.",
        "Rujukan implementasi 18 screen groups frontend React TypeScript berbasis Atomic Design."
    ],
    [
        "24", "Rizal & Maulana (2021)",
        "Penerapan Role-Based Access Control pada Sistem Informasi Manajemen Pendidikan Menengah",
        "NIST RBAC Model",
        "SMA Negeri di Aceh",
        "Pemisahan hak akses guru, wali kelas, tata usaha, dan kepala sekolah berjalan tertib.",
        "Hanya pemeriksaan role di menu (UI level), belum menerapkan deny-by-default di level API.",
        "Rujukan matriks otorisasi RBAC 6 peran dengan penegakan deny-by-default di level API."
    ],
    [
        "25", "Sari & Suryanto (2022)",
        "Analisis Kepuasan Pengguna dan Efisiensi Waktu Sistem Informasi Sekolah Menggunakan Uji T Berpasangan",
        "Paired t-test & EUCS",
        "SMA Negeri di Denpasar",
        "Membuktikan secara statistik adanya efisiensi waktu kerja signifikan pada staf administrasi.",
        "Hanya mengukur 2 skenario tugas (pencetakan rapor dan kartu siswa); aplikasi berbasis CMS.",
        "Rujukan penerapan formula statistik Paired Samples t-test untuk mengukur efisiensi waktu kerja."
    ]
]
