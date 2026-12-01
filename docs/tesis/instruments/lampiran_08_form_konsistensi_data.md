# LAMPIRAN 8 — FORM PENGUJIAN INTEGRITAS DAN KONSISTENSI DATA LINTAS MODUL

Form ini digunakan untuk memvalidasi bahwa setiap mutasi data pada modul sumber terpropagasi secara konsisten ke modul tujuan tanpa anomali (Zero Disparity). Kolom 'Nilai Aktual' dan 'Hasil Uji' dikosongkan untuk eksekusi lapangan.

### Tabel L8.1 Matriks Validasi Konsistensi Data Lintas Modul

| No. | Skenario Mutasi Entitas | Modul Sumber | Modul Tujuan | Nilai yang Diharapkan (Expected) | Nilai Aktual | Hasil Uji |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Perubahan Nama/NISN Siswa | Master Data Siswa | Roster Presensi Rombel | Nama baru langsung tampil di daftar presensi | [ ... ] | [ KONSISTEN / DISPARITAS ] |
| 2 | Perubahan Status Siswa (Pindah/Keluar) | Master Data Siswa | Kalkulasi Presensi Kelas | Siswa tidak aktif otomatis dikecualikan dari rekap | [ ... ] | [ KONSISTEN / DISPARITAS ] |
| 3 | Pencatatan Presensi Massal (H/S/I/A) | Modul Presensi | Dashboard Eksekutif Kepsek | Total persentase kehadiran terupdate real-time | [ ... ] | [ KONSISTEN / DISPARITAS ] |
| 4 | Penambahan Poin Pelanggaran Siswa | Modul Kesiswaan | Kartu Riwayat Siswa di BK | Akumulasi poin bertambah sesuai bobot jenis | [ ... ] | [ KONSISTEN / DISPARITAS ] |
| 5 | Pemicuan Threshold Poin >= 30 | Modul Kesiswaan | Kotak Masuk Notifikasi BK | Notifikasi kasus kritis terbit tanpa delay | [ ... ] | [ KONSISTEN / DISPARITAS ] |
| 6 | Persetujuan Surat Keterangan Siswa | Dashboard Kepsek | Status Permohonan di TU | Status berubah 'APPROVED' & nomor terbit | [ ... ] | [ KONSISTEN / DISPARITAS ] |
| 7 | Ekspor Laporan PDF Bulanan | Modul Pelaporan | Rekap Nilai Data Riil DB | Angka rekapitulasi identik dengan kueri agregat ORM | [ ... ] | [ KONSISTEN / DISPARITAS ] |

