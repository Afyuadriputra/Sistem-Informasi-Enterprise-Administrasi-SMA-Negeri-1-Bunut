# -*- coding: utf-8 -*-
"""
Konten Akademik Revisi Proposal Tesis (M6, M7, M8, M10, M11)
Seluruh sitasi menggunakan tag [[CITE:Tag]] atau [[NCITE:Tag]] yang 100% cocok
dengan Citation_Tag pada LITERATURE_EVIDENCE_MATRIX.csv dan Word_Sources.xml.
"""

TITLE_UPPER = (
    "PENGEMBANGAN DAN EVALUASI MODEL SISTEM INFORMASI ENTERPRISE\n"
    "TERINTEGRASI UNTUK MENDUKUNG EFISIENSI TATA KELOLA\n"
    "ADMINISTRASI PADA SMA NEGERI 1 BUNUT"
)

ABSTRAK_ID = (
    "Tata kelola administrasi pada satuan pendidikan menengah atas menuntut keterpaduan data dan proses lintas unit kerja "
    "agar layanan akademik, presensi, pembinaan kesiswaan, persuratan, dan pelaporan eksekutif dapat berlangsung akurat serta efisien. "
    "Penelitian ini bertujuan merancang arsitektur enterprise, mengembangkan dan menyempurnakan model sistem informasi enterprise terintegrasi, "
    "serta mengevaluasi kelayakan fungsional, penerimaan pengguna, usability, efisiensi waktu proses, dan konsistensi data pada SMA Negeri 1 Bunut. "
    "Metodologi penelitian yang digunakan adalah Design Science Research Methodology (DSRM) yang terdiri atas enam tahapan iteratif, "
    "dengan kerangka kerja TOGAF Architecture Development Method (ADM) pada fase perancangan arsitektur bisnis, data, aplikasi, dan teknologi. "
    "Artefak sistem yang dikembangkan dan disempurnakan menggunakan arsitektur Modular Monolith berbasis Django Ninja (49 operasi API), "
    "skema basis data relasional 18 tabel terintegrasi, pengendalian akses Role-Based Access Control (RBAC) dengan prinsip deny-by-default "
    "untuk enam peran pengguna, serta antarmuka Single Page Application berbasis React dan TypeScript. "
    "Evaluasi rancangan meliputi validasi pakar menggunakan koefisien Aiken's V, pengujian fungsional Black Box Testing, "
    "User Acceptance Testing (UAT), System Usability Scale (SUS), pengukuran efisiensi waktu tugas berpasangan, serta pengujian konsistensi data lintas modul. "
    "Proposal ini menetapkan protokol pengembangan, demonstrasi, dan evaluasi empiris yang akan dilaksanakan pada objek penelitian "
    "tanpa mengklaim capaian hasil pengukuran lapangan sebelum pengumpulan data resmi selesai dilakukan."
)

KEYWORDS_ID = "arsitektur enterprise, DSRM, efisiensi administrasi, sistem informasi terintegrasi, TOGAF ADM"

ABSTRACT_EN = (
    "Administrative governance in senior high schools requires integrated data and cross-unit business processes so that academic services, "
    "attendance recording, student affairs counseling, correspondence administration, and executive reporting operate accurately and efficiently. "
    "This study aims to design an enterprise architecture blueprint, develop and refine an integrated enterprise information system model, "
    "and empirically evaluate functional suitability, user acceptance, usability, process time efficiency, and cross-module data consistency at SMA Negeri 1 Bunut. "
    "The research applies the Design Science Research Methodology (DSRM) across six iterative phases, integrating the TOGAF Architecture Development Method (ADM) "
    "during the design and development phase across business, data, application, and technology domains. "
    "The system artifact is structured as a Modular Monolith architecture built with Django Ninja (49 API operations), an 18-table relational database schema, "
    "deny-by-default Role-Based Access Control (RBAC) across six institutional roles, and a React TypeScript Single Page Application. "
    "The evaluation protocol encompasses expert validation using Aiken's V coefficient, Black Box functional testing, User Acceptance Testing (UAT), "
    "System Usability Scale (SUS), paired task completion time comparison, and cross-module data consistency verification. "
    "This proposal establishes the methodological design and instrumentation to be executed in the field study prior to reporting empirical outcomes."
)

KEYWORDS_EN = "administrative efficiency, DSRM, enterprise architecture, integrated information system, TOGAF ADM"

KATA_PENGANTAR = [
    "Puji syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa atas limpahan rahmat dan karunia-Nya sehingga penulis dapat menyelesaikan penyusunan proposal tesis yang berjudul \"Pengembangan dan Evaluasi Model Sistem Informasi Enterprise Terintegrasi untuk Mendukung Efisiensi Tata Kelola Administrasi pada SMA Negeri 1 Bunut\".",
    "Proposal tesis ini disusun sebagai salah satu syarat akademik pada Program Studi Magister Ilmu Komputer, Konsentrasi Sistem Informasi Enterprise, Sekolah Pascasarjana Universitas Lancang Kuning. Penulis menyampaikan ucapan terima kasih dan penghargaan yang sebesar-besarnya kepada:",
    "1. Bapak Assoc. Prof. Dr. Susandri, S.Kom., M.Kom., selaku Pembimbing I yang telah memberikan arahan metodologis, ketajaman konseptual, dan bimbingan akademik dalam penyusunan proposal tesis ini.",
    "2. Bapak Dr. EDDISSYAH PUTRA PANE, M.Kom., MTA, selaku Pembimbing II yang telah memberikan masukan konstruktif terkait perancangan arsitektur sistem informasi enterprise dan standar penulisan ilmiah.",
    "3. Pimpinan Sekolah Pascasarjana Universitas Lancang Kuning beserta Ketua Program Studi Magister Ilmu Komputer dan seluruh dosen pengampu yang telah membekali penulis dengan landasan keilmuan.",
    "4. Kepala SMA Negeri 1 Bunut beserta seluruh dewan guru, staf tata usaha, dan tenaga kependidikan atas dukungan dan kesediaan menjadi objek penelitian.",
    "5. Keluarga tercinta serta rekan-rekan mahasiswa Magister Ilmu Komputer atas doa, dukungan moral, dan motivasi yang diberikan selama masa studi.",
    "Penulis menyadari bahwa proposal tesis ini masih memerlukan masukan konstruktif pada forum seminar proposal. Oleh karena itu, kritik dan saran yang membangun sangat penulis harapkan demi penyempurnaan penelitian ini."
]

SINGKATAN = [
    ("ADM", "Architecture Development Method"),
    ("API", "Application Programming Interface"),
    ("ASGI", "Asynchronous Server Gateway Interface"),
    ("BK", "Bimbingan Konseling"),
    ("BPMN", "Business Process Model and Notation"),
    ("CRUD", "Create, Read, Update, and Delete"),
    ("DSRM", "Design Science Research Methodology"),
    ("EA", "Enterprise Architecture"),
    ("ERD", "Entity Relationship Diagram"),
    ("JWT", "JSON Web Token"),
    ("KPI", "Key Performance Indicator"),
    ("OCC", "Optimistic Concurrency Control"),
    ("OMML", "Office Math Markup Language"),
    ("ORM", "Object-Relational Mapping"),
    ("RBAC", "Role-Based Access Control"),
    ("REST", "Representational State Transfer"),
    ("SIE", "Sistem Informasi Enterprise"),
    ("SPA", "Single Page Application"),
    ("SUS", "System Usability Scale"),
    ("TOGAF", "The Open Group Architecture Framework"),
    ("TU", "Tata Usaha"),
    ("UAT", "User Acceptance Testing"),
    ("WAL", "Write-Ahead Logging"),
]

# ---------------------------------------------------------------------------
# BAB I PENDAHULUAN (Lampiran 16 MIK: 1.1, 1.2, 1.3, 1.4)
# ---------------------------------------------------------------------------
BAB_I = [
    ("H2", "1.1 Latar Belakang"),
    ("P", "Penyelenggaraan pendidikan menengah atas yang akuntabel menuntut dukungan tata kelola administrasi yang tertib, transparan, dan terintegrasi sebagaimana diamanatkan dalam Undang-Undang Nomor 20 Tahun 2003 tentang Sistem Pendidikan Nasional [[CITE:UUSisdiknas2003]] serta Peraturan Pemerintah Nomor 57 Tahun 2021 tentang Standar Nasional Pendidikan [[CITE:PP57SNP2021]]. Dalam operasional sekolah, sistem informasi manajemen sekolah berperan penting dalam mendukung pengambilan keputusan manajerial dan efisiensi layanan pendidikan [[CITE:Forrester2019R001]]. Namun demikian, pengelolaan administrasi pada banyak satuan pendidikan masih menghadapi fragmentasi aplikasi antarunit kerja sehingga data induk siswa, presensi harian, pembinaan kesiswaan, serta layanan persuratan tidak saling terhubung dalam satu alur kerja terpadu [[CITE:Hanum2024R014]]."),
    ("P", "Penerapan Sistem Informasi Enterprise (SIE) terintegrasi melalui pendekatan Enterprise Architecture (EA) menjadi solusi strategis untuk menyelaraskan proses bisnis, struktur data, aplikasi, dan infrastruktur teknologi organisasi [[CITE:TheOpenGroup2018TOGAF]]. Kerangka kerja TOGAF Architecture Development Method (ADM) menyediakan siklus perancangan terstruktur pada domain Business, Data, Application, dan Technology Architecture untuk menjamin keselarasan strategi organisasi dengan implementasi teknologi informasi [[CITE:Prawira2023R002]]. Berbagai penelitian sebelumnya menunjukkan bahwa pemodelan EA berbasis TOGAF ADM mampu menghasilkan blueprint integrasi sistem informasi pada institusi pendidikan dan organisasi layanan publik [[CITE:Kurniawan2019R003]][[CITE:Rahmanto2023R004]][[CITE:Syaddam2023R021]]."),
    ("P", "Meskipun demikian, kajian literatur menunjukkan adanya kesenjangan penelitian (research gap) yang nyata. Sejumlah studi perancangan EA pada lingkungan sekolah dan organisasi di Indonesia berhenti pada tahap penyusunan blueprint konseptual tanpa diturunkan menjadi artefak sistem informasi yang dapat dioperasikan secara nyata lintas unit [[CITE:Prawira2023R002]][[CITE:Sastradipraja2021R022]][[CITE:Firdaus2024R009]]. Di sisi lain, studi pengembangan sistem presensi atau persuratan sekolah berbasis web sering kali berfokus pada satu modul tunggal seperti presensi siswa atau pengelolaan surat saja tanpa kerangka arsitektur enterprise dan tanpa mekanisme konsistensi data lintas modul [[CITE:Kurniawati2021R012]][[CITE:Manurung2024R010]][[CITE:Sintiyawati2026R025]]. Selain itu, evaluasi artefak sistem masih banyak yang hanya melaporkan pengujian Black Box atau persepsi usability secara terpisah [[CITE:Mahendra2022R017]][[CITE:Umam2023R015]], belum mengombinasikan evaluasi fungsionalitas, usability, efisiensi waktu penyelesaian tugas, dan konsistensi data secara terpadu."),
    ("P", "SMA Negeri 1 Bunut di Kabupaten Pelalawan, Provinsi Riau, merupakan satuan pendidikan menengah atas negeri yang mengelola layanan akademik, presensi siswa, pembinaan kesiswaan dan bimbingan konseling (BK), serta administrasi persuratan Tata Usaha di bawah koordinasi Kepala Sekolah. Secara operasional, keterpaduan antarunit kerja—khususnya antara Guru Mata Pelajaran, Wali Kelas, staf Kesiswaan/BK, staf Tata Usaha, Pimpinan, dan Administrator sistem—memerlukan dukungan model sistem informasi enterprise yang menjaga integritas data tunggal (single source of truth), keamanan akses berbasis peran, serta perlindungan privasi catatan konseling siswa."),
    ("P", "Untuk menjawab kebutuhan tersebut secara ilmiah dan terstruktur, penelitian ini menggunakan Design Science Research Methodology (DSRM) yang dikembangkan oleh [[NCITE:Peffers2007DSRM]] (2007) sebagai metodologi utama karena berorientasi pada penciptaan, demonstrasi, dan evaluasi artefak teknologi informasi yang memecahkan masalah organisasi nyata [[CITE:Hevner2004DSR]][[CITE:Peffers2020R005]]. Tahapan perancangan dan pengembangan dalam DSRM dipadukan dengan kerangka kerja TOGAF ADM untuk memetakan empat domain arsitektur enterprise ke dalam artefak sistem Modular Monolith berbasis Django Ninja, basis data relasional 18 tabel, pengendalian akses Role-Based Access Control (RBAC) dengan prinsip deny-by-default [[CITE:Ferraiolo2001RBAC]], serta antarmuka React TypeScript."),
    ("P", "Secara metodologis, penelitian ini mencatat secara jujur bahwa artefak awal (initial prototype) sistem telah dibangun dalam repositori proyek sebagai wujud rancangan teknis awal. Dalam kerangka DSRM, prototype awal tersebut tidak diklaim sebagai hasil penelitian yang telah selesai, melainkan didudukkan sebagai artefak rancangan yang akan divalidasi kesesuaian arsitekturnya oleh pakar, diselaraskan dengan temuan observasi dan wawancara kondisi aktual (AS-IS) di SMA Negeri 1 Bunut, didemonstrasikan dalam skenario lintas peran, serta dievaluasi secara empiris melalui Black Box Testing, User Acceptance Testing (UAT), System Usability Scale (SUS), pengukuran efisiensi waktu tugas, dan uji konsistensi data. Oleh karena itu, peneliti mengajukan proposal tesis berjudul \"Pengembangan dan Evaluasi Model Sistem Informasi Enterprise Terintegrasi untuk Mendukung Efisiensi Tata Kelola Administrasi pada SMA Negeri 1 Bunut\"."),

    ("H2", "1.2 Perumusan Masalah"),
    ("P", "Berdasarkan uraian latar belakang dan identifikasi kesenjangan penelitian tersebut, rumusan masalah dalam penelitian ini disusun sebagai berikut:"),
    ("P", "1. Bagaimana rancangan model arsitektur enterprise empat domain (Business, Data, Application, dan Technology Architecture) menggunakan kerangka kerja TOGAF ADM yang sesuai dengan kebutuhan tata kelola administrasi pada SMA Negeri 1 Bunut?"),
    ("P", "2. Bagaimana pemodelan proses bisnis usulan (TO-BE) dan integrasi data lintas unit kerja (Master Data, Presensi, Kesiswaan/BK, Persuratan, dan Pelaporan) untuk mengurangi pencatatan berulang dan menjaga konsistensi informasi?"),
    ("P", "3. Bagaimana penyempurnaan dan implementasi model sistem informasi enterprise terintegrasi dengan arsitektur Modular Monolith, skema basis data relasional terpusat, serta pengendalian akses RBAC deny-by-default dan perlindungan privasi data konseling?"),
    ("P", "4. Bagaimana tingkat validitas arsitektur, kelayakan fungsionalitas (Black Box Testing), penerimaan pengguna (UAT), dan kebergunaan sistem (System Usability Scale) berdasarkan evaluasi empiris pada SMA Negeri 1 Bunut?"),
    ("P", "5. Bagaimana dampak penerapan model sistem informasi enterprise terintegrasi terhadap efisiensi waktu proses administrasi dan konsistensi data antarmodul dibandingkan dengan prosedur kerja sebelum integrasi?"),

    ("H2", "1.3 Tujuan Penelitian"),
    ("P", "Tujuan umum penelitian ini adalah menghasilkan dan mengevaluasi secara empiris model sistem informasi enterprise terintegrasi berbasis TOGAF ADM dan DSRM guna mendukung efisiensi tata kelola administrasi pada SMA Negeri 1 Bunut. Secara khusus, penelitian ini bertujuan untuk:"),
    ("P", "1. Menghasilkan blueprint arsitektur enterprise empat domain menggunakan TOGAF ADM yang selaras dengan kebutuhan operasional SMA Negeri 1 Bunut."),
    ("P", "2. Merancang model proses bisnis usulan (TO-BE) berbasis BPMN 2.0.2 dan skema integrasi data lintas unit kerja."),
    ("P", "3. Menyempurnakan dan memvalidasi artefak sistem informasi enterprise terintegrasi lintas enam peran pengguna dan tujuh modul utama dengan proteksi keamanan RBAC serta privasi data konseling."),
    ("P", "4. Mengukur tingkat kelayakan fungsional, penerimaan pengguna (UAT), dan skor usability (SUS) artefak sistem melalui pengujian empiris bersama pemangku kepentingan sekolah."),
    ("P", "5. Mengevaluasi efisiensi proses administrasi (waktu penyelesaian tugas dan eliminasi pencatatan berulang) serta tingkat konsistensi data antarmodul."),

    ("H2", "1.4 Ruang Lingkup Penelitian"),
    ("P", "Agar penelitian terarah dan terukur, ruang lingkup penelitian ditetapkan sebagai berikut:"),
    ("P", "1. Objek dan Lokasi Penelitian: Penelitian dilaksanakan pada SMA Negeri 1 Bunut, Kecamatan Bunut, Kabupaten Pelalawan, Provinsi Riau, dengan fokus pada tata kelola administrasi internal sekolah."),
    ("P", "2. Cakupan Peran Pengguna: Sistem mencakup enam peran fungsional yaitu Administrator, Guru, Wali Kelas, Kesiswaan (termasuk Guru BK), Tata Usaha, dan Pimpinan (Kepala Sekolah), termasuk dukungan resolusi multi-peran secara aditif."),
    ("P", "3. Cakupan Modul Sistem: Modul yang dikembangkan dan dievaluasi meliputi tujuh modul terintegrasi, yaitu Core/Keamanan, Manajemen Akun & Autentikasi, Data Master Akademik, Presensi Siswa, Kesiswaan & Bimbingan Konseling, Administrasi Persuratan & Dokumen Privat, serta Pelaporan & Audit Trail."),
    ("P", "4. Batasan di Luar Ruang Lingkup: Penelitian ini tidak mencakup pengelolaan dana Bantuan Operasional Sekolah (BOS)/akuntansi keuangan daerah, Learning Management System (LMS) pembelajaran daring, serta integrasi tulis langsung (write-back) ke basis data Dapodik pusat.")
]

# ---------------------------------------------------------------------------
# BAB II TINJAUAN PUSTAKA (Lampiran 16 MIK: 2.1, 2.2, 2.3)
# ---------------------------------------------------------------------------
BAB_II = [
    ("H2", "2.1 Kajian Teori"),
    ("H3", "2.1.1 Sistem Informasi Enterprise dan Tata Kelola Administrasi Sekolah"),
    ("P", "Sistem informasi merupakan kombinasi terstruktur dari perangkat keras, perangkat lunak, data, prosedur, dan sumber daya manusia yang mengumpulkan, memproses, menyimpan, dan mendistribusikan informasi untuk mendukung pengambilan keputusan organisasi. Pada skala yang lebih luas, Sistem Informasi Enterprise (SIE) berfungsi mengintegrasikan proses bisnis dan aliran data lintas unit fungsional ke dalam satu basis data terpadu sehingga menghilangkan silo informasi. Dalam konteks satuan pendidikan menengah atas, tata kelola administrasi mencakup pengelolaan data induk peserta didik dan pendidik, pencatatan presensi harian, pembinaan kedisiplinan siswa, serta pelayanan persuratan ketatausahaan [[CITE:UUSisdiknas2003]][[CITE:PP57SNP2021]]. Implementasi sistem informasi manajemen sekolah yang terintegrasi berkontribusi langsung terhadap ketepatan informasi manajerial kepala sekolah [[CITE:Forrester2019R001]][[CITE:Sari2026R016]]."),

    ("H3", "2.1.2 Enterprise Architecture dan Kerangka Kerja TOGAF ADM"),
    ("P", "Enterprise Architecture (EA) adalah cetak biru strategis yang mendefinisikan struktur organisasi, proses bisnis, informasi, aplikasi, dan infrastruktur teknologi guna mencapai keselarasan antara kebutuhan bisnis dan solusi TI [[CITE:TheOpenGroup2018TOGAF]]. The Open Group Architecture Framework (TOGAF) menyediakan Architecture Development Method (ADM) yang bersifat iteratif melalui fase Preliminary, Architecture Vision (Fase A), Business Architecture (Fase B), Information Systems Architectures (Fase C: Data dan Application), Technology Architecture (Fase D), Opportunities and Solutions (Fase E), Migration Planning (Fase F), Implementation Governance (Fase G), dan Architecture Change Management (Fase H) [[CITE:TheOpenGroup2018TOGAF]]. Pada sektor pendidikan dan layanan publik, TOGAF ADM terbukti efektif memetakan kebutuhan integrasi antarunit sebelum implementasi perangkat lunak [[CITE:Prawira2023R002]][[CITE:Kurniawan2019R003]][[CITE:Rahmanto2023R004]][[CITE:Hasan2026R008]][[CITE:Najafizadeh2021R020]]."),

    ("H3", "2.1.3 Design Science Research Methodology (DSRM)"),
    ("P", "Design Science Research (DSR) merupakan paradigma penelitian sistem informasi yang berfokus pada penciptaan dan evaluasi artefak inovatif—berupa konstruk, model, metode, dan instansiasi—untuk memecahkan masalah nyata organisasi [[CITE:Hevner2004DSR]]. [[NCITE:Peffers2007DSRM]] (2007) merumuskan Design Science Research Methodology (DSRM) ke dalam enam tahapan sistematis: (1) Problem Identification and Motivation, (2) Definition of the Objectives for a Solution, (3) Design and Development, (4) Demonstration, (5) Evaluation, dan (6) Communication. Pendekatan DSRM banyak diadopsi dalam perancangan sistem informasi enterprise dan pengajaran rekayasa artefak karena menyeimbangkan relevansi masalah praktis dengan ketelitian evaluasi ilmiah [[CITE:Peffers2020R005]][[CITE:Pastor2024R006]]."),

    ("H3", "2.1.4 Integrasi Sistem, Pemodelan Proses Bisnis (BPMN), dan Konsistensi Data"),
    ("P", "Integrasi sistem informasi bertujuan menyatukan subsistem yang terfragmentasi agar mampu bertukar data secara konsisten dan real-time. Untuk memodelkan alur kerja lintas unit sebelum dan sesudah integrasi, penelitian ini memanfaatkan Business Process Model and Notation (BPMN) versi 2.0.2 yang menyediakan notasi standar untuk aktivitas, gerbang keputusan, dan alur pesan antaraktor [[CITE:OMG2014BPMN]]. Konsistensi data pada arsitektur terpadu dijaga melalui normalisasi basis data relasional, penegakan foreign key constraint, transaksi atomik, serta pengendalian konkurensi optimistik (Optimistic Concurrency Control) untuk mencegah timpa-data saat dua pengguna memutakhirkan entitas secara bersamaan [[CITE:Firdaus2024R009]][[CITE:Hanum2024R014]]."),

    ("H3", "2.1.5 Arsitektur Perangkat Lunak Modular Monolith dan Keamanan RBAC"),
    ("P", "Pada tingkat implementasi aplikasi, arsitektur Modular Monolith membagi sistem ke dalam modul domain yang terisolasi batasannya secara logis namun dijalankan dalam satu unit deployment terpadu, sehingga mempertahankan konsistensi transaksional ACID tanpa kompleksitas operasional sistem terdistribusi. Keamanan akses data antarperan ditegakkan melalui model Role-Based Access Control (RBAC) yang memetakan izin ke peran organisasi dan menegakkan prinsip least privilege serta separation of duties [[CITE:Sandhu1996RBAC]][[CITE:Ferraiolo2001RBAC]]. Dalam implementasi aplikasi web modern, prinsip RBAC dan deny-by-default memastikan setiap endpoint API memvalidasi hak peran dan kepemilikan objek sebelum mengembalikan data [[CITE:Romadhan2026R019]]."),

    ("H3", "2.1.6 Evaluasi Sistem Informasi (Validitas Pakar, Black Box, UAT, SUS, dan Efisiensi)"),
    ("P", "Evaluasi artefak dalam DSRM wajib membuktikan utilitas, kualitas, dan efikasi solusi [[CITE:Hevner2004DSR]]. Validitas isi instrumen dan rancangan arsitektur diukur melalui penilaian pakar menggunakan koefisien Aiken's V [[CITE:Aiken1985Validity]]. Kebenaran fungsional perangkat lunak diuji melalui Black Box Testing berdasarkan spesifikasi kebutuhan [[CITE:Mahendra2022R017]][[CITE:Umam2023R015]]. Penerimaan pengguna berakar pada konstruksi Perceived Usefulness dan Perceived Ease of Use dari Technology Acceptance Model [[CITE:Davis1989TAM]] yang dioperasionalkan melalui User Acceptance Testing (UAT). Selanjutnya, kebergunaan sistem diukur menggunakan instrumen baku 10 butir System Usability Scale (SUS) [[CITE:Brooke1996SUS]] dengan interpretasi rentang skor empiris menurut [[NCITE:Bangor2008SUS]] (2008) serta jumlah responden yang memadai untuk mendeteksi mayoritas kendala usability [[CITE:Faulkner2003UsabilitySample]][[CITE:Putri2023R007]]."),

    ("H2", "2.2 Penelitian Terdahulu"),
    ("P", "Untuk memetakan posisi keilmuan serta menghindari duplikasi penelitian, dilakukan telaah terhadap penelitian terdahulu yang relevan dari publikasi ilmiah terverifikasi pada rentang 2019–2026 di bidang Enterprise Architecture (TOGAF ADM), sistem informasi sekolah (presensi dan persuratan), serta evaluasi usability dan fungsionalitas. Ringkasan komparasi penelitian terdahulu disajikan pada Tabel 2.1."),
    ("CAPTION_TABLE", "Tabel 2.1 Matriks Komparasi Penelitian Terdahulu"),
    ("TABLE_SOTA", None),
    ("P", "Berdasarkan pemetaan pada Tabel 2.1, terlihat tiga kesenjangan utama (research gap). Pertama, penelitian arsitektur enterprise pada institusi pendidikan dan layanan publik seperti [[NCITE:Prawira2023R002]] (2023), [[NCITE:Rahmanto2023R004]] (2023), [[NCITE:Syaddam2023R021]] (2023), dan [[NCITE:Hanum2024R014]] (2024) umumnya berhenti pada penyusunan blueprint tanpa diwujudkan menjadi sistem terintegrasi yang dievaluasi di lingkungan operasional. Kedua, penelitian pengembangan sistem presensi atau persuratan seperti [[NCITE:Kurniawati2021R012]] (2021), [[NCITE:Manurung2024R010]] (2024), [[NCITE:Ziedan2026R023]] (2026), dan [[NCITE:Sintiyawati2026R025]] (2026) berfokus pada modul tunggal sehingga tidak membahas integrasi proses dan konsistensi data lintas unit kerja sekolah. Ketiga, penelitian evaluasi seperti [[NCITE:Mahendra2022R017]] (2022) dan [[NCITE:Sari2026R016]] (2026) mengevaluasi fungsionalitas dan SUS, namun belum memadukan pengujian efisiensi waktu penyelesaian tugas berpasangan dan verifikasi konsistensi data lintas modul. Kebaruan penelitian ini terletak pada translasi utuh blueprint TOGAF ADM empat domain ke dalam arsitektur Modular Monolith lintas enam peran sekolah disertai evaluasi multi-dimensi dalam kerangka DSRM."),

    ("H2", "2.3 Kerangka Pemikiran"),
    ("P", "Kerangka pemikiran penelitian ini menghubungkan permasalahan fragmentasi administrasi sekolah, landasan teori SIE, TOGAF ADM, RBAC, dan DSRM, penyusunan blueprint EA empat domain, pengembangan serta penyempurnaan model sistem terintegrasi, hingga evaluasi empiris terhadap fungsionalitas, penerimaan pengguna, usability, efisiensi waktu proses, dan konsistensi data. Alur kerangka pemikiran dan model konseptual sistem disajikan pada Gambar 2.1 dan Gambar 2.2."),
    ("FIGURE", "diagram_01_kerangka_pemikiran.png", "Gambar 2.1 Kerangka Pemikiran Penelitian"),
    ("FIGURE", "diagram_03_model_konseptual.png", "Gambar 2.2 Model Konseptual Sistem Informasi Enterprise Sekolah")
]

# ---------------------------------------------------------------------------
# BAB III METODE PENELITIAN (Lampiran 16 MIK: 3.1, 3.2, 3.3, 3.4)
# ---------------------------------------------------------------------------
BAB_III = [
    ("H2", "3.1 Jenis Penelitian dan Kerangka Rancangan"),
    ("P", "Penelitian ini menggunakan pendekatan Design Science Research (DSR) dengan Design Science Research Methodology (DSRM) sebagai metodologi utama [[CITE:Peffers2007DSRM]][[CITE:Hevner2004DSR]]. Pemilihan DSRM didasarkan pada fokus penelitian untuk merancang, menyempurnakan, mendemonstrasikan, dan mengevaluasi artefak sistem informasi enterprise yang memecahkan persoalan tata kelola administrasi sekolah. Pada tahap ketiga DSRM (Design and Development), digunakan kerangka kerja TOGAF ADM [[CITE:TheOpenGroup2018TOGAF]] secara proporsional—yaitu Preliminary Phase, Architecture Vision (Fase A), Business Architecture (Fase B), Information Systems Architectures (Fase C), Technology Architecture (Fase D), Opportunities and Solutions (Fase E), serta Migration Planning (Fase F)—sedangkan fase implementasi penuh pascapenelitian direkomendasikan sebagai rencana tindak lanjut institusi."),
    ("P", "Lokasi penelitian adalah SMA Negeri 1 Bunut, Kecamatan Bunut, Kabupaten Pelalawan, Provinsi Riau. Secara kronologis dan transparan, prototype awal sistem informasi enterprise telah dibangun pada repositori proyek berbasis tumpukan teknologi aktual (Django 5.x, Django Ninja 1.3, PostgreSQL 17 / SQLite WAL, Redis 7, React 18, dan TypeScript). Dalam siklus DSRM, prototype awal tersebut didudukkan sebagai artefak awal yang akan divalidasi kesesuaiannya terhadap hasil observasi serta wawancara kondisi aktual (AS-IS) sekolah, disempurnakan berdasarkan masukan pakar dan pemangku kepentingan, didemonstrasikan melalui skenario lintas peran, dan dievaluasi secara empiris di sekolah. Alur integrasi DSRM–TOGAF ADM dan flowchart tahapan penelitian ditunjukkan pada Gambar 3.1 dan Gambar 3.2."),
    ("FIGURE", "diagram_02_dsrm_togaf_adm.png", "Gambar 3.1 Pemetaan Integrasi DSRM dan TOGAF ADM"),
    ("FIGURE", "diagram_05_flowchart_dsrm.png", "Gambar 3.2 Flowchart Tahapan Penelitian DSRM"),
    ("P", "Arsitektur enterprise empat domain, pemodelan proses bisnis usulan (TO-BE) menggunakan BPMN 2.0.2 [[CITE:OMG2014BPMN]], skema basis data relasional 18 tabel (3NF), arsitektur aplikasi Modular Monolith, keamanan RBAC deny-by-default, dan alur interaksi lintas modul ditunjukkan pada Gambar 3.3 hingga Gambar 3.11."),
    ("FIGURE", "diagram_04_ea_empat_domain.png", "Gambar 3.3 Blueprint Arsitektur Enterprise Empat Domain TOGAF"),
    ("FIGURE", "diagram_07_use_case_sistem.png", "Gambar 3.4 Use Case Diagram Sistem Informasi Enterprise"),
    ("FIGURE", "diagram_08_bpmn_tobe_absensi.png", "Gambar 3.5 BPMN TO-BE Proses Presensi Harian"),
    ("FIGURE", "diagram_09_bpmn_tobe_kesiswaan.png", "Gambar 3.6 BPMN TO-BE Penanganan Kasus Kesiswaan dan BK"),
    ("FIGURE", "diagram_10_bpmn_tobe_persuratan.png", "Gambar 3.7 BPMN TO-BE Pelayanan Persuratan dan Disposisi"),
    ("FIGURE", "diagram_12_erd_aktual.png", "Gambar 3.8 Entity Relationship Diagram (18 Tabel Terintegrasi)"),
    ("FIGURE", "diagram_13_arsitektur_aplikasi.png", "Gambar 3.9 Arsitektur Komponen Aplikasi Modular Monolith"),
    ("FIGURE", "diagram_14_arsitektur_fe_be.png", "Gambar 3.10 Arsitektur Keamanan Frontend-Backend (JWT dan RBAC)"),
    ("FIGURE", "diagram_16_sequence_diagram.png", "Gambar 3.11 Sequence Diagram Alur Persuratan dan Disposisi"),

    ("H2", "3.2 Populasi, Informan, dan Sampel Penelitian"),
    ("P", "Populasi penelitian meliputi seluruh pemangku kepentingan administrasi dan akademik di SMA Negeri 1 Bunut, yaitu pimpinan sekolah (Kepala Sekolah dan Wakil Kepala Sekolah), staf Tata Usaha, guru mata pelajaran, wali kelas, staf Kesiswaan/Guru BK, serta pengelola teknis sistem. Pemilihan informan wawancara dan responden evaluasi menggunakan teknik purposive sampling berdasarkan keterlibatan langsung dalam enam peran fungsional sistem. Peta pemangku kepentingan disajikan pada Gambar 3.12."),
    ("FIGURE", "diagram_06_stakeholder_map.png", "Gambar 3.12 Peta Pemangku Kepentingan Penelitian"),
    ("P", "Jumlah pasti responden dan informan lapangan akan ditetapkan sesuai surat izin penelitian dan daftar kepegawaian resmi SMA Negeri 1 Bunut saat pelaksanaan pengumpulan data, dengan target minimal 20–30 responden pengujian usability guna memenuhi kecukupan deteksi kendala penggunaan menurut [[NCITE:Faulkner2003UsabilitySample]] (2003). Validasi arsitektur enterprise dan instrumen melibatkan validator pakar di bidang sistem informasi enterprise dan manajemen pendidikan. Selain itu, seluruh data siswa dan kasus konseling dalam lingkungan demonstrasi menggunakan data sintetis atau teranonimkan untuk menjamin etika dan pelindungan data pribadi."),

    ("H2", "3.3 Teknik dan Instrumen Pengumpulan Data"),
    ("P", "Pengumpulan data dilakukan melalui enam teknik utama yang instrumen operasionalnya disajikan pada Lampiran 1 hingga Lampiran 11:"),
    ("P", "1. Observasi Lapangan (Lampiran 1): Mengamati alur kerja administrasi aktual (AS-IS) pada unit Tata Usaha, kelas/presensi, kesiswaan, dan disposisi pimpinan."),
    ("P", "2. Wawancara Terstruktur (Lampiran 2): Menggali hambatan proses, kebutuhan integrasi data, dan aturan kebijakan SOP bersama perwakilan enam peran."),
    ("P", "3. Studi Dokumentasi: Menelaah dokumen SOP, format persuratan, buku presensi, dan struktur organisasi resmi sekolah."),
    ("P", "4. Validasi Pakar (Lampiran 3): Mengukur kelayakan blueprint arsitektur enterprise dan kesesuaian instrumen penelitian."),
    ("P", "5. Pengujian Teknis, UAT, dan SUS (Lampiran 4, 5, 6): Melaksanakan skenario Black Box Testing pada tujuh modul sistem, kuesioner UAT berbasis skala Likert 1–5, dan kuesioner baku 10 butir System Usability Scale [[CITE:Brooke1996SUS]][[CITE:Davis1989TAM]]."),
    ("P", "6. Pengukuran Efisiensi Proses dan Konsistensi Data (Lampiran 7, 8): Mencatat waktu penyelesaian tugas administrasi, jumlah pencatatan berulang, serta uji keterpaduan data antarmodul pada skenario tugas yang setara."),

    ("H2", "3.4 Teknik Analisis Data dan Indikator Keberhasilan"),
    ("P", "Analisis data dilakukan secara kualitatif dan kuantitatif sesuai sifat data yang dikumpulkan. Data observasi dan wawancara dianalisis secara tematik untuk memvalidasi pemetaan proses AS-IS dan kesenjangan kebutuhan (gap analysis). Desain evaluasi multi-dimensi ditunjukkan pada Gambar 3.13."),
    ("FIGURE", "diagram_18_desain_evaluasi.png", "Gambar 3.13 Desain Evaluasi Artefak DSRM Multi-Dimensi"),
    ("P", "Untuk data kuantitatif, penelitian ini menggunakan lima rumus evaluasi formal berikut:"),
    ("P", "1. Validitas Isi Pakar (Aiken's V): Menggunakan koefisien [[NCITE:Aiken1985Validity]] (1985) dengan ambang batas kelayakan V >= 0,75."),
    ("P", "2. Persentase Keberhasilan Black Box Testing:"),
    ("EQ", "P_BB = (N_pass / N_total) * 100%"),
    ("P", "3. Persentase Penerimaan Pengguna (UAT):"),
    ("EQ", "P_UAT = (S_aktual / S_maksimal) * 100%"),
    ("P", "4. Skor System Usability Scale (SUS) [[CITE:Brooke1996SUS]][[CITE:Bangor2008SUS]]:"),
    ("EQ", "SUS = ((sum(U_ganjil - 1)) + (sum(5 - U_genap))) * 2.5"),
    ("P", "5. Persentase Pengurangan Waktu Penyelesaian Tugas dan Konsistensi Data Lintas Modul:"),
    ("EQ", "E_waktu = ((T_awal - T_sistem) / T_awal) * 100%"),
    ("EQ", "K_data = (D_konsisten / D_total) * 100%"),
    ("P", "Seluruh pengujian teknis pada repositori (114 pengujian Pytest backend, 74 pengujian Vitest frontend, dan 7 skenario Playwright E2E) merupakan hasil verifikasi teknis lingkungan pengembangan dan dipisahkan secara tegas dari hasil evaluasi empiris pengguna sekolah yang baru akan diperoleh setelah pelaksanaan penelitian lapangan. Rencana jadwal penelitian enam bulan dan matriks keterkaitan rumusan masalah disajikan pada Tabel 3.1 dan Tabel 3.2."),
    ("CAPTION_TABLE", "Tabel 3.1 Rencana Jadwal Pelaksanaan Penelitian"),
    ("TABLE_JADWAL", None),
    ("CAPTION_TABLE", "Tabel 3.2 Matriks Keterkaitan Rumusan Masalah, Metode, Instrumen, dan Luaran"),
    ("TABLE_TRACEABILITY", None),
]

SOTA_ROWS = [
    ["Forrester (2019) [[CITE:Forrester2019R001]]", "Sekolah / Manajemen Pendidikan", "Kajian Konseptual & Literatur", "Model Integrasi SMIS", "Dilaporkan (Konseptual)", "Tidak dilaporkan", "Menyoroti tantangan fragmentasi data SMIS; belum menyertakan prototype operasional."],
    ["Kurniawan et al. (2019) [[CITE:Kurniawan2019R003]]", "Sistem Informasi Akademik", "TOGAF ADM", "Blueprint Integrasi", "Dilaporkan (Blueprint)", "Evaluasi Kualitas Blueprint", "Menunjukkan blueprint EA terukur, namun belum diturunkan ke implementasi aplikasi."],
    ["Najafizadeh et al. (2021) [[CITE:Najafizadeh2021R020]]", "E-Learning Institusi", "EA Framework", "Kerangka EA E-Learning", "Dilaporkan (Arsitektur)", "Tidak dilaporkan", "Fokus pada pembelajaran daring, bukan administrasi tata usaha dan kesiswaan."],
    ["Sastradipraja (2021) [[CITE:Sastradipraja2021R022]]", "Organisasi Layanan", "TOGAF ADM", "Blueprint EA", "Dilaporkan (Konseptual)", "Tidak dilaporkan", "Berhenti pada pemodelan arsitektur tanpa uji usability atau efisiensi."],
    ["Kurniawati (2021) [[CITE:Kurniawati2021R012]]", "Instansi / Persuratan", "SDLC / Web", "Sistem Manajemen Persuratan", "Tidak dilaporkan (Single Module)", "Uji Fungsional Dasar", "Digitalisasi surat mempercepat pencarian, namun belum terhubung ke EA sekolah."],
    ["Mahendra et al. (2022) [[CITE:Mahendra2022R017]]", "Aplikasi Layanan Informasi", "Black Box & SUS", "Evaluasi Aplikasi Web", "Tidak dilaporkan", "Black Box & SUS", "Mengombinasikan Black Box & SUS dengan baik, tanpa analisis arsitektur atau efisiensi waktu."],
    ["Prawira et al. (2023) [[CITE:Prawira2023R002]]", "Organisasi Layanan", "TOGAF ADM", "Blueprint Arsitektur", "Dilaporkan (Blueprint)", "Tidak dilaporkan", "Menyusun 4 domain TOGAF ADM, namun belum ada implementasi sistem."],
    ["Rahmanto (2023) [[CITE:Rahmanto2023R004]]", "Sistem Informasi Strategis", "EA Planning", "Blueprint Strategis", "Dilaporkan (Blueprint)", "Tidak dilaporkan", "Fokus perencanaan strategis; tidak mengukur konsistensi data operasional."],
    ["Syaddam (2023) [[CITE:Syaddam2023R021]]", "Sistem Informasi Akademik", "TOGAF ADM", "Rancangan EA Akademik", "Dilaporkan (Blueprint)", "Tidak dilaporkan", "Relevan pada domain akademik sekolah, tetapi belum mencakup kesiswaan dan persuratan."],
    ["Umam et al. (2023) [[CITE:Umam2023R015]]", "Layanan Chatbot Informasi", "Black Box & SUS", "Pengujian Usability", "Tidak dilaporkan", "Black Box & SUS", "Memvalidasi teknik evaluasi Black Box + SUS pada aplikasi interaktif."],
    ["Hanum (2024) [[CITE:Hanum2024R014]]", "Institusi / Organisasi", "TOGAF ADM", "Perencanaan EA", "Dilaporkan (Blueprint)", "Tidak dilaporkan", "Menegaskan perlunya integrasi data, namun belum disertai artefak perangkat lunak."],
    ["Firdaus (2024) [[CITE:Firdaus2024R009]]", "Organisasi Publik", "TOGAF ADM", "Perancangan EA", "Dilaporkan (Blueprint)", "Tidak dilaporkan", "Pemodelan lintas unit baik, tetapi belum diuji efisiensi prosesnya."],
    ["Manurung et al. (2024) [[CITE:Manurung2024R010]]", "UPT / Layanan Persuratan", "Deskriptif / Web", "Manajemen Persuratan", "Tidak dilaporkan (Single Module)", "Uji Operasional", "Mengurangi ketergantungan kertas, namun belum memiliki alur disposisi RBAC terintegrasi."],
    ["Sari et al. (2026) [[CITE:Sari2026R016]]", "Portal Akademik", "Functional & Usability", "Evaluasi Portal Akademik", "Tidak dilaporkan", "ISO Functional & SUS", "Mengukur usability dan fungsionalitas portal, tanpa uji efisiensi waktu dan konsistensi data."],
    ["Romadhan et al. (2026) [[CITE:Romadhan2026R019]]", "Pembayaran Pendidikan", "RBAC Web System", "Sistem Informasi RBAC", "Parsial (Modul Pembayaran)", "Fungsional & RBAC", "Menerapkan RBAC pada domain pendidikan, namun terbatas pada transaksi keuangan."],
    ["Sintiyawati et al. (2026) [[CITE:Sintiyawati2026R025]]", "SMAN 1 Kragilan", "Web System", "Sistem Presensi Siswa", "Tidak dilaporkan (Single Module)", "Black Box Testing", "Fokus presensi siswa SMA, belum terintegrasi dengan EA, BK, dan persuratan."],
    ["Penelitian Ini (2026)", "SMA Negeri 1 Bunut", "DSRM + TOGAF ADM", "Blueprint EA + Prototype 7 Modul (18 Tabel, 49 API)", "Terintegrasi Lintas 6 Peran", "Aiken's V, Black Box, UAT, SUS, Efisiensi, Konsistensi", "Mengisi kesenjangan translasi EA menjadi artefak operasional beserta evaluasi empiris terpadu."]
]

JADWAL_ROWS = [
    ["1", "Observasi AS-IS, Wawancara & Studi Dokumentasi", "X", "X", "", "", "", ""],
    ["2", "Validasi Pakar Blueprint EA & Instrumen (Aiken's V)", "", "X", "X", "", "", ""],
    ["3", "Penyempurnaan Artefak Sistem & Data Sintetis Uji", "", "", "X", "X", "", ""],
    ["4", "Demonstrasi Lintas Peran & Black Box Testing", "", "", "", "X", "", ""],
    ["5", "Evaluasi Empiris (UAT, SUS, Efisiensi Waktu, Konsistensi)", "", "", "", "", "X", ""],
    ["6", "Analisis Data, Penulisan BAB IV–V & Sidang Tesis", "", "", "", "", "X", "X"],
]

TRACEABILITY_ROWS = [
    ["RM-1 (Blueprint EA 4 Domain)", "DSRM Tahap 3 + TOGAF ADM (Fase A–D)", "Lembar Validasi EA (Lampiran 3)", "Blueprint EA 4 Domain & Nilai Aiken's V >= 0,75"],
    ["RM-2 (Proses TO-BE & Integrasi)", "Pemodelan BPMN 2.0.2 & ERD 3NF", "Observasi, Wawancara, Traceability (Lamp. 1, 2, 9)", "Model BPMN TO-BE & Skema Integrasi 18 Tabel"],
    ["RM-3 (Prototype Modular Monolith & RBAC)", "Rekayasa Perangkat Lunak Modular Monolith", "Skenario Black Box & Uji RBAC (Lampiran 6)", "Sistem Berjalan 7 Modul, 49 API, 0% Kebocoran BK"],
    ["RM-4 (Kelayakan, UAT, SUS)", "Pengujian Fungsional & Survei Pengguna", "Kuesioner UAT & SUS (Lampiran 4, 5)", "Pass Rate Black Box, % UAT, Skor SUS >= 68"],
    ["RM-5 (Efisiensi & Konsistensi Data)", "Uji Komparasi Tugas Berpasangan & Audit Data", "Form Efisiensi & Konsistensi (Lampiran 7, 8)", "% Penurunan Waktu Tugas & 100% Konsistensi Data"],
]
