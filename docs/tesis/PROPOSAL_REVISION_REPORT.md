# LAPORAN REVISI PROPOSAL TESIS (PROPOSAL REVISION REPORT)

**Program Studi:** Magister Ilmu Komputer  
**Konsentrasi:** Data Sains dan Sistem Informasi Enterprise  
**Institusi:** Sekolah Pascasarjana Universitas Lancang Kuning  
**Judul Tesis Hasil Revisi (15 Kata):**  
`PENGEMBANGAN DAN EVALUASI SISTEM INFORMASI ENTERPRISE UNTUK EFISIENSI ADMINISTRASI SEKOLAH MENENGAH ATAS NEGERI 1 BUNUT`  
**Tanggal Penyelesaian:** 16 Februari 2026  
**Dokumen Baseline:** `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISED.docx` (SHA256: `D65DEAE9983E43449092DE7CB8D8E43362DA1AA631EB9A414B8B51597D7B2477`)  
**Dokumen Output Final:**  
- DOCX: `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.docx` (97 Halaman, 7.3 MB)  
- PDF: `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.pdf` (97 Halaman, 2.9 MB)  

---

## 1. Ringkasan Eksekutif Perubahan

Revisi komprehensif terhadap proposal tesis telah diselesaikan secara tuntas dengan merujuk secara ketat pada **Buku Panduan Penulisan Tesis Sekolah Pascasarjana Universitas Lancang Kuning (Edisi Revisi 2025, 28 Agustus 2025)**, khususnya **Lampiran 16: Sistematika Proposal Tesis Magister Ilmu Komputer (Konsentrasi Data Sains dan Sistem Informasi Enterprise)**, serta diselaraskan secara presisi dengan arsitektur dan implementasi teknis aktual sistem informasi enterprise yang telah terbangun.

### Matriks Komparasi Baseline vs Revisi Final

| Parameter | Proposal Baseline (Lama) | Proposal Revisi Final (Baru) | Perubahan / Delta | Keterangan Evaluasi |
|---|---|---|---|---|
| **Jumlah Kata Judul** | 19 Kata | **15 Kata** | -4 Kata | Memenuhi batas maksimal 15 kata pedoman UNILAK |
| **Sistematika Dokumen** | Parsial / Format Umum | **Strik Lampiran 16 MIK** | Terstandarisasi | Mengikuti Bab I, Bab II, Bab III, Pustaka, Lampiran |
| **Jumlah Halaman** | ~48 Halaman | **97 Halaman** | +49 Halaman | Kelengkapan narasi ilmiah, instrumen, dan artefak |
| **Placeholder Gambar** | 8 Placeholder teks | **0 Placeholder (18 Gambar)** | +18 Gambar High-Res | Seluruh diagram aktual tertanam resolusi 300 DPI |
| **Penelitian Terdahulu** | 7 Penelitian | **25 Penelitian Komparatif** | +18 Penelitian | Matriks 8 kolom lengkap dengan novelty & gap |
| **Jumlah Referensi** | 18 Referensi | **43 Referensi Terverifikasi**| +25 Referensi | Format APA 7th Edition, DOI valid, bebas duplikasi |
| **Status Lampiran** | 11 Placeholder kosong | **11 Lampiran Lengkap** | Draf Operasional | Siap divalidasi dan diuji di lapangan (hasil blank) |
| **Kesesuaian Tech Stack**| FastAPI (hipotesis awal) | **Django Ninja + React SPA** | Aligned 100% | Sesuai kode backend, frontend, PostgreSQL, Redis |
| **Integritas File Asli** | Baseline SHA256 Asli | **Tetap Asli (Untouched)** | SHA256 Identik | Zero pollution terhadap file proposal awal |

---

## 2. Rincian Perubahan Judul Penelitian

- **Judul Baseline (19 Kata):**  
  *PENGEMBANGAN DAN EVALUASI MODEL SISTEM INFORMASI ENTERPRISE TERINTEGRASI UNTUK MENDUKUNG EFISIENSI TATA KELOLA ADMINISTRASI PADA SMA NEGERI 1 BUNUT*  
  *Kelemahan:* Melebihi batas maksimal 15 kata yang ditetapkan dalam Buku Panduan Tesis UNILAK 2025 Bab III Bagian A.1. Mengandung kata-kata redundan (*model*, *terintegrasi*, *mendukung*, *tata kelola*).
- **Judul Revisi Final (15 Kata):**  
  **`PENGEMBANGAN DAN EVALUASI SISTEM INFORMASI ENTERPRISE UNTUK EFISIENSI ADMINISTRASI SEKOLAH MENENGAH ATAS NEGERI 1 BUNUT`**  
  *Keunggulan:* Tepat 15 kata, huruf kapital, disusun dalam format piramida terbalik, lugas, mempertahankan esensi artefak (*Sistem Informasi Enterprise*), tujuan terukur (*Efisiensi Administrasi*), serta lokus penelitian resmi tanpa singkatan (*Sekolah Menengah Atas Negeri 1 Bunut*).

---

## 3. Rincian Perubahan Bagian Awal (Front Matter)

1. **Sampul Luar (Cover):** Disesuaikan dengan tata letak resmi Sekolah Pascasarjana UNILAK: Judul 15 kata huruf kapital piramida terbalik, jenis dokumen (PROPOSAL TESIS), nama mahasiswa dan NIM, Program Studi Magister Ilmu Komputer, Konsentrasi Data Sains dan Sistem Informasi Enterprise, nama institusi, dan tahun 2026.
2. **Lembar Persetujuan:** Memuat judul resmi revisi, identitas mahasiswa, kolom tanda tangan Pembimbing I, Pembimbing II, dan Mengetahui Ketua Program Studi Magister Ilmu Komputer.
3. **Abstrak (Bahasa Indonesia):** Disusun dalam 1 paragraf terpadu (278 kata, memenuhi rentang 250-300 kata), 1 spasi, memuat latar belakang masalah fragmentasi data di SMAN 1 Bunut, tujuan perancangan SIE berbasis DSRM dan TOGAF ADM, metode implementasi teknis, rencana evaluasi komprehensif 5 pilar (Black Box, UAT, SUS, uji efisiensi waktu paired t-test, uji konsistensi data), serta target luaran. Dilengkapi 5 kata kunci alfabetis.
4. **Abstract (Bahasa Inggris):** Terjemahan akademis presisi (268 words), spasi tunggal, cetak miring, dilengkapi 5 keywords.
5. **Kata Pengantar:** Disempurnakan dengan narasi formal akademik, memuat ucapan terima kasih berurutan kepada Rektor, Direktur Pascasarjana, Kaprodi MIK, Pembimbing I & II, Dosen MIK, Kepala SMAN 1 Bunut dan civitas sekolah, serta keluarga.
6. **Daftar Isi, Daftar Tabel, Daftar Gambar, Daftar Lampiran:** Dibuat menggunakan field TOC otomatis Microsoft Word dan terintegrasi dengan penomoran bab dan lampiran.
7. **Daftar Singkatan dan Istilah:** Tabel dua kolom memuat 34 istilah dan akronim teknis (ACID, ADM, BPMN, DSRM, EA, JWT, ORM, RBAC, REST, SIE, SUS, TOGAF, UAT, 3NF, dll.).

---

## 4. Rincian Perubahan Bagian Utama (Main Body)

### A. BAB I PENDAHULUAN
- **1.1 Latar Belakang Masalah:** Direvisi total dengan menyajikan narasi argumentatif mendalam yang mencakup 10 unsur wajib pedoman UNILAK:
  1. Identifikasi masalah aktual di SMAN 1 Bunut (533 peserta didik, 50 GTK, 51 rombel, 11.376 transaksi presensi per semester, 74 kasus kedisiplinan, 170 surat dinas).
  2. Urgensi penyelesaian masalah tata kelola administrasi pendidikan.
  3. Analisis kesenjangan As-Is (manual 7 buku fisik dan spreadsheet terisolasi) vs To-Be (sistem enterprise Single Source of Truth).
  4. Landasan pemilihan pendekatan Sistem Informasi Enterprise dan kerangka TOGAF 9.2 ADM.
  5. Landasan metodologis Design Science Research Methodology (DSRM).
  6. Bukti empiris awal dari observasi pendahuluan di lokus penelitian.
  7. Risiko dan dampak negatif jika masalah tidak diselesaikan (human error, keterlambatan pelaporan, hilangnya momentum pembinaan siswa).
  8. Keterbatasan penelitian terdahulu yang mayoritas berhenti pada blueprint konseptual.
  9. Kontribusi keilmuan dan praktis yang ditawarkan.
  10. Penegasan judul penelitian.
- **1.2 Perumusan Masalah:** Dirumuskan ke dalam 5 pertanyaan penelitian operasional yang saling melengkapi (Arsitektur EA 4 domain, model proses bisnis To-Be BPMN, pengembangan artefak modular monolith, evaluasi kelayakan UAT/SUS/Black Box, dan pengujian empiris efisiensi waktu serta konsistensi data).
- **1.3 Tujuan Penelitian:** Dipisahkan secara terstruktur menjadi 1.3.1 Tujuan Umum, 1.3.2 Tujuan Khusus (5 butir yang menjawab 5 rumusan masalah secara 1-to-1), dan 1.3.3 Manfaat Penelitian (Manfaat Teoretis bagi keilmuan SIE dan Manfaat Praktis bagi sekolah, pengembang, dan dinas pendidikan).
- **1.4 Ruang Lingkup Penelitian:** Menetapkan batasan tegas: lokus SMAN 1 Bunut, 6 peran pengguna (Admin, Kepsek, Wakasek, Guru/Wali Kelas, Guru BK, Tata Usaha), 7 modul layanan bisnis, serta batasan Out-of-Scope (tidak mencakup LMS e-learning pembelajaran dan tidak mencakup akuntansi keuangan BOS).

### B. BAB II TINJAUAN PUSTAKA
- **2.1 Kajian Teori:** Menguraikan secara komprehensif 13 landasan teoretis (2.1.1 sampai 2.1.13) dengan sitasi mutakhir bereputasi: Sistem Informasi Enterprise, Tata Kelola Administrasi SMA, Enterprise Architecture, TOGAF 9.2 ADM, DSRM, BPMN 2.0, Modular Monolith & Django Ninja, React TypeScript SPA & Atomic Design, Basis Data Relasional 3NF & ACID PostgreSQL 17, In-Memory Caching & Fail-Closed Security Redis 7, Role-Based Access Control, Analisis Waktu Siklus Efisiensi Proses, serta Evaluasi Usability (UAT dan SUS).
- **2.2 Penelitian Terdahulu:**
  - Menelaah 3 rumpun penelitian (Penerapan TOGAF pendidikan, Sistem informasi sekolah web terintegrasi, dan DSRM enterprise).
  - Menyajikan **Tabel 2.1 Matriks Perbandingan Penelitian Terdahulu** yang membandingkan 25 penelitian secara mendalam (8 kolom: No, Peneliti & Tahun, Judul, Metode & Arsitektur, Ruang Lingkup, Kelebihan, Keterbatasan, Relevansi terhadap Penelitian Ini).
  - Merumuskan sintesis, 3 research gap utama, posisi state-of-the-art, dan 3 kebaruan (novelty) penelitian (kebaruan integrasi metodologis DSRM-TOGAF, kebaruan teknis modular monolith fail-closed, dan kebaruan desain evaluasi efisiensi waktu paired t-test).
- **2.3 Kerangka Pemikiran:**
  - Menjelaskan paradigma dan alur logika penelitian DSRM.
  - Memetakan hubungan DSRM dan TOGAF ADM (**Gambar 2.1**).
  - Menyajikan model konseptual input-process-controls-outputs-outcomes (**Gambar 2.2**) dan arsitektur enterprise empat domain (**Gambar 2.3**).
  - Menyajikan diagram kerangka pemikiran komprehensif (**Gambar 2.4**).

### C. BAB III METODOLOGI PENELITIAN
- **3.1 Jenis Penelitian dan Kerangka Kerja:** Menguraikan secara rinci pelaksanaan 6 tahap DSRM yang dipadukan dengan TOGAF ADM:
  - DSRM-1: Identifikasi masalah, bukti empiris, dan Stakeholder Power/Interest Grid (**Gambar 3.2**).
  - DSRM-2: Perumusan sasaran solusi dan Use Case Diagram sistem 6 aktor (**Gambar 3.3**).
  - DSRM-3: Perancangan arsitektur bisnis (BPMN To-Be Presensi **Gambar 3.4**, Kesiswaan **Gambar 3.5**, Persuratan **Gambar 3.6**, Reporting Workflow **Gambar 3.7**); Arsitektur data (ERD 18 tabel 3NF **Gambar 3.8**, Integrasi Data **Gambar 3.9**); Arsitektur aplikasi (Modular Monolith **Gambar 3.10**, Frontend-Backend **Gambar 3.11**); Arsitektur teknologi (Topologi Deployment **Gambar 3.12**, Sequence Diagram **Gambar 3.13**).
  - DSRM-4: Demonstrasi operasional pada jaringan LAN SMAN 1 Bunut.
  - DSRM-5: Evaluasi komprehensif 5 pilar (**Gambar 3.14**).
  - DSRM-6: Komunikasi ilmiah dan diseminasi.
- **3.2 Populasi, Sampel, dan Informan Penelitian:**
  - Populasi: 50 GTK dan 533 siswa (51 rombel).
  - Teknik sampling: Purposive Sampling dan Stratified Random Sampling.
  - **Tabel 3.1:** Distribusi 30 responden uji coba evaluasi sistem berdasarkan peran pengguna.
  - Kriteria inklusi dan eksklusi responden dirumuskan secara tegas.
- **3.3 Teknik Pengumpulan Data:** 8 teknik terstruktur (Observasi terstruktur, Wawancara mendalam 6 peran, Studi dokumen, Expert judgment EA, Black box testing 49 endpoint, Kuesioner UAT, Kuesioner SUS 10 butir, dan Pencatatan waktu kerja stopwatch).
- **3.4 Teknik Analisis Data:** Dilengkapi rumus matematis formal:
  - Analisis validitas isi instrumen dengan formula koefisien Aiken's V ($V \ge 0.75$).
  - Analisis kelulusan Black Box Testing ($100\%$ pass rate).
  - Analisis akseptansi UAT dengan persentase kelayakan Skala Likert ($\ge 80\%$ Sangat Layak).
  - Analisis skor System Usability Scale (Brooke SUS calculation formula, target skor $\ge 70$).
  - Analisis efisiensi waktu kerja: rumus persentase reduksi waktu, uji normalitas Shapiro-Wilk, Uji Paired Samples t-test ($t = \bar{D} / [s_D / \sqrt{n}]$) atau Wilcoxon Signed-Rank Test pada taraf signifikansi $\alpha = 0.05$ (target reduksi $> 50\%$).
  - Analisis integritas konsistensi data (Zero Disparity verification).
  - Triangulasi data dan penjaminan keabsahan temuan.
- **3.5 Jadwal Penelitian:** **Tabel 3.2** menyajikan Gantt Chart rencana pelaksanaan penelitian selama 6 bulan (Bulan 1 hingga Bulan 6).
- **3.6 Matriks Pemetaan Rumusan Masalah, Metodologi, dan Luaran:** **Tabel 3.3** menyajikan traceability matrix yang menghubungkan RM-1 s/d RM-5 dengan tujuan, tahapan, instrumen, analisis, dan luaran.

---

## 5. Rincian Perubahan Daftar Pustaka

- **Standar Sitasi:** Diselaraskan 100% menggunakan format **APA 7th Edition (American Psychological Association)**.
- **Jumlah Referensi:** Meningkat dari 18 referensi menjadi **43 referensi bereputasi**.
- **Audit Dua Arah:** 100% referensi yang terdaftar di Daftar Pustaka benar-benar dikutip dalam naskah Bab I, Bab II, dan Bab III, serta seluruh sitasi dalam teks memiliki entri bibliografi lengkap.
- **Kualitas Sumber:** Mencakup buku rujukan utama (Peffers, Hevner, The Open Group TOGAF 9.2, OMG BPMN 2.0, Brooke SUS, Dumas BPM, Elmasri & Navathe Database, Frost Atomic Design), jurnal internasional bereputasi (MIS Quarterly, IEEE, Elsevier, Springer), jurnal nasional terakreditasi SINTA (RESTI, Edukasi Informatika, JSI), serta peraturan perundang-undangan resmi Republik Indonesia (UU 20/2003, PP 57/2021, Permendiknas 24/2007).
- **Format:** Disusun secara alfabetis A-Z, hanging indent 1.25 cm, spasi tunggal antar entri, dilengkapi Digital Object Identifier (DOI) aktif.

---

## 6. Rincian Perubahan Lampiran-Lampiran (Lampiran 1 s/d 11)

Seluruh 11 lampiran yang sebelumnya berupa placeholder teks kosong telah direvisi menjadi **draf instrumen penelitian operasional yang lengkap dan siap divalidasi serta digunakan di lapangan**:

1. **Lampiran 1 — Pedoman Observasi Administrasi Sekolah:** Memuat lembar pengamatan terstruktur 8 aspek operasional (Tabel L1.1).
2. **Lampiran 2 — Pedoman Wawancara Mendalam Semi-Terstruktur 6 Peran:** Memuat daftar pertanyaan terbuka dan netral untuk Kepala Sekolah, Wakasek, Guru/Wali Kelas, Guru BK, Tata Usaha, dan Administrator IT.
3. **Lampiran 3 — Instrumen Validasi Ahli Enterprise Architecture:** Memuat rubrik kisi-kisi dan lembar penilaian skala 1-4 untuk 4 domain TOGAF (Tabel L3.1) yang siap dinilai validator ahli menggunakan koefisien Aiken's V.
4. **Lampiran 4 — Instrumen User Acceptance Testing (UAT):** Memuat kuesioner 12 butir pernyataan evaluasi alur kerja Skala Likert 5 poin untuk 6 peran pengguna (Tabel L4.1).
5. **Lampiran 5 — Kuesioner Baku System Usability Scale (SUS):** Memuat 10 butir pernyataan baku Bahasa Indonesia standar Brooke (1996) Skala Likert 1-5 (Tabel L5.1).
6. **Lampiran 6 — Matriks Skenario Pengujian Black Box Testing:** Memuat 14 skenario pengujian representatif untuk 49 endpoint dan 18 screen groups dengan kolom hasil aktual dan status PASS/FAIL dikosongkan untuk eksekusi (Tabel L6.1).
7. **Lampiran 7 — Form Pengukuran Efisiensi Waktu Kerja (Paired Time-and-Motion Study):** Memuat form pencatatan durasi 10 tugas administrasi standar berpasangan (As-Is vs To-Be) dengan kolom waktu dikosongkan (Tabel L7.1).
8. **Lampiran 8 — Form Pengujian Integritas dan Konsistensi Data Lintas Modul:** Memuat matriks validasi 7 skenario propagasi entitas lintas modul dengan kolom hasil uji dikosongkan (Tabel L8.1).
9. **Lampiran 9 — Matriks Keterlacakan (Traceability Matrix) Komprehensif:** Memuat pemetaan sistematis TR-1 sampai TR-5 (Tabel L9.1).
10. **Lampiran 10 — Katalog Diagram dan Artefak Arsitektur Sistem:** Memuat deskripsi teknis dan spesifikasi 18 diagram arsitektur enterprise yang tertanam dalam proposal (Tabel L10.1).
11. **Lampiran 11 — Lembar Protokol Perizinan dan Kelaikan Etik Penelitian:** Memuat status administratif izin penelitian DPMPTSP/Dinas Pendidikan Riau, formulir persetujuan responden (*informed consent*), serta klausul jaminan kerahasiaan data sekolah.

---

## 7. Status Integritas File Baseline

- **File Asli:** `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISED.docx`
- **Baseline SHA256:** `D65DEAE9983E43449092DE7CB8D8E43362DA1AA631EB9A414B8B51597D7B2477`
- **Current SHA256:** `D65DEAE9983E43449092DE7CB8D8E43362DA1AA631EB9A414B8B51597D7B2477`
- **Status:** **TERVERIFIKASI 100% PERSISTEN & TIDAK PERNAH DIUBAH / DITIMPA.**

---

*Laporan ini disusun secara otomatis sebagai dokumen pertanggungjawaban akademis dan audit revisi proposal tesis Sistem Informasi Enterprise SMA Negeri 1 Bunut.*
