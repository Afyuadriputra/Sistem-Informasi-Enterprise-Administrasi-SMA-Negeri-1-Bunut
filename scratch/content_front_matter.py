# Content for Front Matter: Cover, Approval Sheet, Abstracts, Preface, Abbreviations

COVER_DATA = {
    "title": "PENGEMBANGAN DAN EVALUASI SISTEM INFORMASI ENTERPRISE UNTUK EFISIENSI ADMINISTRASI SEKOLAH MENENGAH ATAS NEGERI 1 BUNUT",
    "level": "PROPOSAL TESIS",
    "student_name": "[NAMA MAHASISWA]",
    "student_nim": "[NIM MAHASISWA]",
    "program": "PROGRAM STUDI MAGISTER ILMU KOMPUTER",
    "concentration": "Konsentrasi: Data Sains dan Sistem Informasi Enterprise",
    "institution": "SEKOLAH PASCASARJANA\nUNIVERSITAS LANCANG KUNING\nPEKANBARU",
    "year": "2026"
}

APPROVAL_DATA = {
    "title": "PENGEMBANGAN DAN EVALUASI SISTEM INFORMASI ENTERPRISE UNTUK EFISIENSI ADMINISTRASI SEKOLAH MENENGAH ATAS NEGERI 1 BUNUT",
    "student_name": "[NAMA MAHASISWA]",
    "student_nim": "[NIM MAHASISWA]",
    "program": "Magister Ilmu Komputer",
    "concentration": "Data Sains dan Sistem Informasi Enterprise",
    "supervisor_1": "[NAMA PEMBIMBING I, GELAR]",
    "supervisor_1_nip": "NIP. [NIP PEMBIMBING I]",
    "supervisor_2": "[NAMA PEMBIMBING II, GELAR]",
    "supervisor_2_nip": "NIP. [NIP PEMBIMBING II]",
    "head_of_program": "[NAMA KETUA PROGRAM STUDI, GELAR]",
    "head_of_program_nip": "NIP. [NIP KETUA PROGRAM STUDI]",
    "approval_date": "Pekanbaru, [Tanggal Persetujuan Seminar Proposal] 2026"
}

ABSTRAK_ID = (
    "SMA Negeri 1 Bunut menghadapi tantangan fragmentasi data dan inefisiensi tata kelola "
    "akibat pengelolaan administrasi yang masih terfragmentasi ke dalam buku-buku catatan manual "
    "dan berkas spreadsheet terpisah pada unit kurikulum, kesiswaan, tata usaha, dan bimbingan "
    "konseling. Kondisi tersebut memicu duplikasi pencatatan pada lebih dari 11.000 rekaman presensi "
    "siswa per semester, inkonsistensi pelaporan poin pelanggaran dan prestasi siswa, serta lambatnya "
    "proses disposisi pelayanan persuratan. Penelitian ini bertujuan untuk merancang, mengembangkan, "
    "dan mengevaluasi Sistem Informasi Enterprise (SIE) terintegrasi guna meningkatkan efisiensi dan "
    "akuntabilitas tata kelola administrasi di SMA Negeri 1 Bunut. Pendekatan metodologis memadukan "
    "Design Science Research Methodology (DSRM) enam tahapan dengan kerangka kerja The Open Group "
    "Architecture Framework (TOGAF 9.2) Architecture Development Method (ADM) yang mencakup perancangan "
    "arsitektur bisnis (BPMN 2.0 To-Be), arsitektur data (model relasional 18 tabel 3NF), arsitektur "
    "aplikasi (modular monolith REST API dan Single Page Application React TypeScript), serta arsitektur "
    "teknologi (Granian ASGI, PostgreSQL 17, dan Redis 7). Evaluasi artefak dirancang komprehensif "
    "meliputi verifikasi fungsionalitas melalui Black Box Testing pada 49 endpoint dan 18 screen groups, "
    "pengujian penerimaan pengguna melalui User Acceptance Testing (UAT) enam peran pemangku kepentingan, "
    "evaluasi usability menggunakan System Usability Scale (SUS), uji komparasi efisiensi waktu kerja "
    "sebelum dan sesudah implementasi sistem melalui Paired Samples t-test atau Wilcoxon Signed-Rank Test, "
    "serta validasi integritas konsistensi data lintas modul. Luaran penelitian ini menghasilkan cetak "
    "biru arsitektur enterprise, artefak perangkat lunak fungsional yang terverifikasi, instrumen evaluasi "
    "terstandarisasi, dan bukti empiris efisiensi tata kelola administrasi pendidikan menengah atas."
)

KEYWORDS_ID = "Arsitektur enterprise, DSRM, efisiensi administrasi, sistem informasi enterprise, TOGAF ADM"

ABSTRACT_EN = (
    "SMA Negeri 1 Bunut faces operational challenges characterized by administrative data fragmentation "
    "and procedural inefficiencies caused by manual record-keeping and isolated spreadsheets across the "
    "curriculum, student affairs, administrative affairs, and counseling units. This condition leads to "
    "redundant data recording exceeding 11,000 attendance records per semester, discrepancy in student "
    "infraction and achievement points, and protracted turnaround times in school correspondence services. "
    "This study aims to design, develop, and evaluate an integrated Enterprise Information System (EIS) "
    "to enhance administrative efficiency and institutional governance at SMA Negeri 1 Bunut. The methodological "
    "approach synthesizes the six-phase Design Science Research Methodology (DSRM) with The Open Group "
    "Architecture Framework (TOGAF 9.2) Architecture Development Method (ADM), encompassing business architecture "
    "(BPMN 2.0 To-Be models), data architecture (18 relational domain tables in 3NF), application architecture "
    "(modular monolith REST API and React TypeScript Single Page Application), and technology architecture "
    "(Granian ASGI, PostgreSQL 17, and Redis 7). Artifact evaluation is systematically structured through Black Box "
    "testing across 49 business endpoints and 18 screen groups, User Acceptance Testing (UAT) involving six distinct "
    "stakeholder roles, usability measurement via the System Usability Scale (SUS), paired comparative analysis of "
    "operational cycle times (using Paired Samples t-test or Wilcoxon Signed-Rank Test), and cross-module data "
    "consistency verification. The expected deliverables include an enterprise architecture blueprint, a verified "
    "functional software artifact, standardized evaluation instruments, and empirical evidence of operational "
    "administrative efficiency in secondary education governance."
)

KEYWORDS_EN = "Administrative efficiency, DSRM, enterprise architecture, enterprise information system, TOGAF ADM"

KATA_PENGANTAR_TEXT = [
    "Puji dan syukur ke hadirat Allah Subhanahu Wa Ta'ala, Tuhan Yang Maha Esa, atas segala rahmat, "
    "taufik, dan hidayah-Nya, sehingga penulis dapat menyelesaikan penyusunan proposal tesis yang berjudul "
    "\"PENGEMBANGAN DAN EVALUASI SISTEM INFORMASI ENTERPRISE UNTUK EFISIENSI ADMINISTRASI SEKOLAH MENENGAH "
    "ATAS NEGERI 1 BUNUT\". Proposal tesis ini disusun sebagai salah satu syarat akademis guna menyelesaikan "
    "studi pada Program Studi Magister Ilmu Komputer, Konsentrasi Data Sains dan Sistem Informasi Enterprise, "
    "Sekolah Pascasarjana Universitas Lancang Kuning Pekanbaru.",
    
    "Penelitian ini dilatarbelakangi oleh kebutuhan nyata akan integrasi tata kelola administrasi pendidikan "
    "pada SMA Negeri 1 Bunut yang selama ini masih menghadapi kendala fragmentasi data, redundansi pencatatan, "
    "dan keterlambatan sirkulasi pelaporan antar unit kerja. Melalui perpaduan metodologi Design Science Research "
    "Methodology (DSRM) dan kerangka arsitektur enterprise TOGAF 9.2 ADM, penelitian ini merancang dan membangun "
    "solusi terpadu yang memadukan arsitektur bisnis, data, aplikasi, dan teknologi serta merancang pengujian "
    "empiris terhadap efisiensi waktu kerja dan integritas data sekolah.",

    "Penyusunan proposal tesis ini tidak lepas dari bimbingan, arahan, saran, serta dukungan moral dan material "
    "dari berbagai pihak. Pada kesempatan ini, penulis menyampaikan penghargaan dan ucapan terima kasih yang tulus kepada:",
    
    "1. Bapak Rektor Universitas Lancang Kuning, atas kesempatan dan fasilitas yang diberikan selama menempuh studi pascasarjana.\n"
    "2. Bapak Direktur Sekolah Pascasarjana Universitas Lancang Kuning, atas kepemimpinan akademis dan fasilitas pembelajaran yang kondusif.\n"
    "3. Bapak Ketua Program Studi Magister Ilmu Komputer Universitas Lancang Kuning, atas dorongan motivasi, arahan kurikulum, dan kemudahan administrasi akademik.\n"
    "4. Bapak [Nama Pembimbing I, Gelar], selaku Pembimbing I, yang telah meluangkan waktu dengan penuh kesabaran memberikan bimbingan, koreksi mendalam, wawasan metodologis, dan arahan berharga sejak perumusan gagasan hingga selesainya proposal ini.\n"
    "5. Bapak/Ibu [Nama Pembimbing II, Gelar], selaku Pembimbing II, atas telaah kritis, saran perbaikan teknis arsitektur, dan motivasi yang senantiasa diberikan kepada penulis.\n"
    "6. Seluruh Dosen Pengajar pada Program Studi Magister Ilmu Komputer Universitas Lancang Kuning, yang telah membekali penulis dengan fondasi ilmu pengetahuan, teori komputasi, dan riset enterprise yang kokoh.\n"
    "7. Bapak Kepala Sekolah SMA Negeri 1 Bunut, beserta para Wakil Kepala Sekolah, dewan guru, staf tata usaha, dan seluruh keluarga besar sekolah, atas keterbukaan informasi, izin penelitian pendahuluan, dan kerja sama yang sangat baik.\n"
    "8. Orang tua, suami/istri, anak-anak, dan seluruh keluarga besar tercinta, atas doa yang tulus, pengertian yang tiada henti, serta pengorbanan yang tak ternilai selama penulis menempuh pendidikan magister ini.\n"
    "9. Rekan-rekan mahasiswa Program Studi Magister Ilmu Komputer angkatan 2024/2025, atas diskusi ilmiah, kebersamaan, dan dukungan semangat dalam menyelesaikan penulisan ini.",

    "Penulis menyadari bahwa proposal tesis ini masih memiliki keterbatasan dan memerlukan masukan penyempurnaan. "
    "Oleh karena itu, penulis sangat mengharapkan kritik dan saran yang membangun dari para dewan penguji dan "
    "pembaca guna perbaikan penelitian ke depan. Semoga proposal tesis ini dapat memberikan kontribusi nyata bagi "
    "pengembangan ilmu sistem informasi enterprise dan kemajuan tata kelola pendidikan di Indonesia.",

    "Pekanbaru, Februari 2026\n\n\nPenulis"
]

ABBREVIATIONS = [
    ("ACID", "Atomicity, Consistency, Isolation, Durability"),
    ("ADM", "Architecture Development Method (pada TOGAF)"),
    ("API", "Application Programming Interface"),
    ("ASGI", "Asynchronous Server Gateway Interface"),
    ("BK", "Bimbingan dan Konseling"),
    ("BPMN", "Business Process Model and Notation"),
    ("CORS", "Cross-Origin Resource Sharing"),
    ("DSRM", "Design Science Research Methodology"),
    ("EA", "Enterprise Architecture"),
    ("ERD", "Entity Relationship Diagram"),
    ("FK", "Foreign Key (Kunci Tamu pada Basis Data)"),
    ("GTK", "Guru dan Tenaga Kependidikan"),
    ("HTTP", "Hypertext Transfer Protocol"),
    ("JWT", "JSON Web Token"),
    ("LAN", "Local Area Network"),
    ("NIP", "Nomor Induk Pegawai"),
    ("NISN", "Nomor Induk Siswa Nasional"),
    ("OMG", "Object Management Group"),
    ("ORM", "Object-Relational Mapping"),
    ("PK", "Primary Key (Kunci Utama pada Basis Data)"),
    ("RBAC", "Role-Based Access Control"),
    ("REST", "Representational State Transfer"),
    ("SIE", "Sistem Informasi Enterprise"),
    ("SMA", "Sekolah Menengah Atas"),
    ("SMAN", "Sekolah Menengah Atas Negeri"),
    ("SOP", "Standar Operasional Prosedur"),
    ("SPA", "Single Page Application"),
    ("SUS", "System Usability Scale"),
    ("TOGAF", "The Open Group Architecture Framework"),
    ("TU", "Tata Usaha"),
    ("UAT", "User Acceptance Testing"),
    ("UI/UX", "User Interface / User Experience"),
    ("WCAG", "Web Content Accessibility Guidelines"),
    ("3NF", "Third Normal Form (Bentuk Normal Ketiga)")
]
