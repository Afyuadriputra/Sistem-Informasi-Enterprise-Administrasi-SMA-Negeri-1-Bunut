# RENCANA PENYELESAIAN DATA PENELITIAN LAPANGAN (RESEARCH DATA REQUIREMENTS)

**Program Studi:** Magister Ilmu Komputer  
**Konsentrasi:** Data Sains dan Sistem Informasi Enterprise  
**Institusi:** Sekolah Pascasarjana Universitas Lancang Kuning  
**Judul Tesis:** `PENGEMBANGAN DAN EVALUASI SISTEM INFORMASI ENTERPRISE UNTUK EFISIENSI ADMINISTRASI SEKOLAH MENENGAH ATAS NEGERI 1 BUNUT`  
**Tanggal Dokumen:** 16 Februari 2026  

---

## 1. Pendahuluan

Dokumen ini disusun untuk mengidentifikasi dan mendokumentasikan secara transparan seluruh informasi administratif, identitas formal, perizinan institusi, dan data empiris lapangan yang **memerlukan tindakan nyata dari mahasiswa peneliti, dosen pembimbing, atau pihak sekolah** pasca disetujuinya proposal tesis ini dalam Seminar Proposal.

Sesuai dengan etika akademik dan aturan ketat Buku Panduan Penulisan Tesis UNILAK 2025, proposal penelitian ini **tidak memalsukan atau mengarang data empiris** (seperti skor hasil survei atau tanda tangan fiktif). Seluruh kolom hasil penelitian pada Lampiran 1 s/d 11 dibiarkan kosong sebagai bukti kesiapan instrumen untuk dilaksanakan di lapangan.

---

## 2. Inventarisasi Kebutuhan Tindakan Manusia dan Data Lapangan

### A. Data Administratif Mahasiswa dan Pembimbing

| No | Parameter Data | Status Saat Ini pada Dokumen | Tindakan yang Harus Dilakukan | Penanggung Jawab |
|---|---|---|---|---|
| 1 | **Nama Lengkap Mahasiswa** | Ditulis `[NAMA MAHASISWA]` pada cover & persetujuan | Mengganti placeholder dengan nama lengkap asli mahasiswa | Mahasiswa Peneliti |
| 2 | **NIM Mahasiswa** | Ditulis `[NIM MAHASISWA]` pada cover & persetujuan | Mengisi Nomor Induk Mahasiswa Magister Ilmu Komputer resmi | Mahasiswa Peneliti |
| 3 | **Identitas Pembimbing I** | Ditulis `[NAMA PEMBIMBING I, GELAR]` & NIP | Mengisi nama lengkap, gelar akademik, dan NIP Pembimbing I sesuai SK Direktur Pascasarjana | Mahasiswa / Pembimbing I |
| 4 | **Identitas Pembimbing II** | Ditulis `[NAMA PEMBIMBING II, GELAR]` & NIP | Mengisi nama lengkap, gelar akademik, dan NIP Pembimbing II sesuai SK Direktur Pascasarjana | Mahasiswa / Pembimbing II |
| 5 | **Identitas Ketua Program Studi** | Ditulis `[NAMA KETUA PROGRAM STUDI, GELAR]` & NIP | Mengisi nama lengkap, gelar, dan NIP Kaprodi Magister Ilmu Komputer saat ini | Mahasiswa / Kaprodi |
| 6 | **Tanggal Seminar Proposal** | Ditulis `[Tanggal Persetujuan Seminar Proposal] 2026` | Mengisi tanggal aktual persetujuan pelaksanaan seminar | Mahasiswa / Pembimbing |

---

### B. Perizinan dan Kelaikan Etik Penelitian

| No | Dokumen Perizinan | Instansi Penerbit | Prosedur Penyelesaian | Target Waktu |
|---|---|---|---|---|
| 1 | **Surat Pengantar Riset Pascasarjana** | Sekolah Pascasarjana Universitas Lancang Kuning | Diajukan melalui bagian tata usaha akademik pascasarjana setelah lulus seminar proposal | Bulan ke-2 (Maret 2026) |
| 2 | **Surat Izin Penelitian DPMPTSP** | Dinas Penanaman Modal dan Pelayanan Terpadu Satu Pintu Provinsi Riau | Mengajukan permohonan izin penelitian online/offline dengan melampirkan surat pengantar dan proposal | Bulan ke-2 (Maret 2026) |
| 3 | **Surat Rekomendasi Dinas Pendidikan** | Dinas Pendidikan Provinsi Riau | Tembusan izin riset untuk satuan pendidikan tingkat SMA Negeri di Kabupaten Pelalawan | Bulan ke-2 (Maret 2026) |
| 4 | **Surat Keterangan Selesai Penelitian** | Kepala SMA Negeri 1 Bunut | Diterbitkan oleh Kepala SMAN 1 Bunut setelah seluruh rangkaian evaluasi lapangan selesai | Bulan ke-6 (Agustus 2026) |
| 5 | **Lembar Informed Consent Responden** | 30 Responden Guru dan Staf SMAN 1 Bunut | Membagikan formulir persetujuan pada Lampiran 11 Bagian B sebelum sesi pengujian sistem dimulai | Bulan ke-5 (Juli 2026) |

---

### C. Data Empiris dan Eksekusi Instrumen Penelitian Lapangan

| No | Instrumen Penelitian | Responden / Partisipan | Prosedur Pengambilan Data Lapangan | Output Data Riil yang Dihasilkan |
|---|---|---|---|---|
| 1 | **Validasi Ahli Enterprise Architecture (Lampiran 3)** | 2 Orang Dosen Ahli / Praktisi Senior EA | Memberikan draf cetak biru arsitektur enterprise kepada validator ahli untuk mengisi skor 1-4 pada Tabel L3.1 | Nilai koefisien validitas Aiken's V ($V \ge 0.75$) dan catatan kualitatif ahli |
| 2 | **Pengujian Fungsional Black Box (Lampiran 6)** | Pengembang Sistem & Administrator IT | Menjalankan 14 skenario uji pada 49 endpoint dan 18 screen groups; mencatat hasil aktual pada Tabel L6.1 | Persentase Functionality Pass Rate ($100\%$ PASS) dan tangkapan layar pengujian |
| 3 | **Pengukuran Waktu Kerja Berpasangan (Lampiran 7)** | Guru Kelas, Staf TU, Guru BK, Kepsek | Menggunakan stopwatch untuk mengukur durasi pengerjaan 10 tugas administrasi kondisi As-Is (manual) vs To-Be (sistem) | Data durasi pengerjaan (menit), selisih waktu $D$, dan persentase reduksi waktu |
| 4 | **Evaluasi User Acceptance Testing (Lampiran 4)** | 30 Responden Pengguna (Tabel 3.1) | Membagikan kuesioner Skala Likert 5 poin pasca demonstrasi dan tugas terstruktur pada Tabel L4.1 | Persentase akseptansi rata-rata per peran ($\ge 80\%$ kategori Sangat Layak) |
| 5 | **Evaluasi Kebergunaan SUS (Lampiran 5)** | 30 Responden Pengguna (Tabel 3.1) | Responden mengisi 10 butir kuesioner baku SUS terstandarisasi pada Tabel L5.1 | Skor SUS komposit individu dan rata-rata sistem (target $\ge 70$, kategori Good) |
| 6 | **Audit Konsistensi Data Lintas Modul (Lampiran 8)** | Tim Peneliti dan Operator Sekolah | Melakukan mutasi entitas pada modul sumber dan memeriksa nilai aktual pada modul tujuan (Tabel L8.1) | Status verifikasi Zero Disparity ($100\%$ Konsisten) |

---

## 3. Panduan Langkah Demi Langkah bagi Mahasiswa Peneliti

Guna memastikan kelancaran transisi dari proposal yang disetujui menuju pelaksanaan penelitian lapangan dan penulisan tesis final, mahasiswa peneliti disarankan mengikuti tahapan berikut:

```mermaid
flowchart TD
    A["1. Seminar Proposal Disetujui"] --> B["2. Finalisasi Administratif (Nama, NIM, Pembimbing)"]
    B --> C["3. Pengurusan Izin Riset (Pascasarjana, DPMPTSP, Disdik Riau)"]
    C --> D["4. Validasi Ahli Enterprise Architecture (Aiken's V)"]
    D --> E["5. Deployment Sistem pada LAN SMAN 1 Bunut"]
    E --> F["6. Sosialisasi & Pelatihan Singkat 6 Peran Pengguna"]
    F --> G["7. Pengujian Stopwatch Waktu Kerja (As-Is vs To-Be)"]
    G --> H["8. Pelaksanaan Skenario Tugas & Pengisian Kuesioner (UAT & SUS)"]
    H --> I["9. Pengujian Integritas Konsistensi Data Lintas Modul"]
    I --> J["10. Analisis Statistik Data (SPSS / Python: Paired t-test, UAT, SUS)"]
    J --> K["11. Penulisan BAB IV (Hasil dan Pembahasan) & BAB V (Kesimpulan)"]
    K --> L["12. Ujian Tesis (Tesis Defense)"]
```

1. **Langkah 1 — Penyempurnaan Administratif Pasca Seminar:** Perbarui placeholder nama mahasiswa, NIM, nama pembimbing, dan tanggal persetujuan pada file Word proposal.
2. **Langkah 2 — Pengurusan Surat Izin:** Ajukan izin riset resmi ke DPMPTSP Provinsi Riau dan tembusan ke Dinas Pendidikan Provinsi Riau serta Kepala SMAN 1 Bunut.
3. **Langkah 3 — Validasi Ahli EA:** Serahkan lembar instrumen Lampiran 3 kepada dua validator ahli untuk memperoleh skor validitas isi Aiken's V sebelum sistem disosialisasikan secara massal.
4. **Langkah 4 — Deployment dan Sosialisasi:** Jalankan sistem pada server lokal sekolah (menggunakan skrip teruji `scripts/start-local.ps1`), pastikan jaringan LAN stabil, dan adakan sesi pengenalan singkat 30 menit untuk masing-masing peran pengguna.
5. **Langkah 5 — Eksekusi Uji Waktu dan Kuesioner:** Dampingi 30 responden dalam mengerjakan tugas standar, catat waktu stopwatch secara objektif pada Lampiran 7, lalu mintakan pengisian kuesioner UAT (Lampiran 4) dan SUS (Lampiran 5).
6. **Langkah 6 — Analisis Statistik:** Masukkan data waktu kerja dan skor kuesioner ke dalam software statistik (SPSS atau skrip Python). Jalankan uji normalitas Shapiro-Wilk, lalu eksekusi Paired Samples t-test (atau Wilcoxon jika tidak normal).
7. **Langkah 7 — Penyusunan Naskah Tesis Akhir:** Pindahkan seluruh data hasil evaluasi riil, grafik statistik, dan pembahasan komparatif ke dalam naskah tesis final pada **BAB IV (HASIL DAN PEMBAHASAN)** dan **BAB V (KESIMPULAN DAN SARAN)**.

---

*Rencana ini disusun sebagai jaminan integritas riset dan pedoman operasional lapangan bagi mahasiswa dalam menyelesaikan studi Magister Ilmu Komputer di Universitas Lancang Kuning.*
