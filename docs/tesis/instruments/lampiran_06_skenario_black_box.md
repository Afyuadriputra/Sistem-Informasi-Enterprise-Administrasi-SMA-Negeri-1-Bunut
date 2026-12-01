# LAMPIRAN 6 — MATRIKS SKENARIO PENGUJIAN BLACK BOX TESTING

Matriks ini mendokumentasikan skenario pengujian fungsionalitas terhadap 49 endpoint API dan 18 screen groups sistem berdasarkan spesifikasi kontrak. Kolom 'Hasil Aktual' dan 'Status' dikosongkan untuk diisi pada saat eksekusi pengujian di lapangan.

### Tabel L6.1 Matriks Pengujian Fungsional Black Box Testing

| ID Tes | Modul / Endpoint | Skenario Pengujian | Masukan Data (Input) | Hasil yang Diharapkan (Expected) | Hasil Aktual | Status |
| --- | --- | --- | --- | --- | --- | --- |
| BB-01 | POST /api/v1/auth/login | Login kredensial valid admin | Username & password benar | HTTP 200, JWT token & profil diterima | [ ] | [ PASS / FAIL ] |
| BB-02 | POST /api/v1/auth/login | Login password salah | Password salah | HTTP 401 Unauthorized, pesan error | [ ] | [ PASS / FAIL ] |
| BB-03 | POST /api/v1/auth/logout | Pembatalan sesi token JWT | Valid Bearer Token | HTTP 200, Token terdaftar di blacklist Redis | [ ] | [ PASS / FAIL ] |
| BB-04 | GET /api/v1/academic/students | Ambil daftar siswa aktif | Filter rombel=X-1 | HTTP 200, array siswa rombel X-1 | [ ] | [ PASS / FAIL ] |
| BB-05 | POST /api/v1/attendance/bulk | Simpan absensi kelas massal | 36 data presensi siswa | HTTP 201 Created, transaksi atomik tersimpan | [ ] | [ PASS / FAIL ] |
| BB-06 | POST /api/v1/attendance/bulk | Simpan absensi duplikat tgl sama | Data tgl & rombel sama | HTTP 409 Conflict, pesan duplikasi | [ ] | [ PASS / FAIL ] |
| BB-07 | POST /api/v1/student-affairs/violations | Registrasi pelanggaran siswa | Student ID, type ID, tgl | HTTP 201, kalkulasi poin kumulatif bertambah | [ ] | [ PASS / FAIL ] |
| BB-08 | POST /api/v1/student-affairs/violations | Pelanggaran lampaui threshold | Poin akumulasi >= 30 | HTTP 201, event trigger notifikasi ke BK aktif | [ ] | [ PASS / FAIL ] |
| BB-09 | POST /api/v1/student-affairs/counseling | Pencatatan sesi konseling BK | Student ID, catatan, tgl | HTTP 201, rekam jejak konseling tersimpan | [ ] | [ PASS / FAIL ] |
| BB-10 | POST /api/v1/letters/requests | Pengajuan surat keterangan aktif | Template ID, biodata siswa | HTTP 201, status 'SUBMITTED', lampiran tersimpan | [ ] | [ PASS / FAIL ] |
| BB-11 | PATCH /api/v1/letters/{id}/approve | Persetujuan surat oleh Kepsek | Letter ID, approval=true | HTTP 200, status 'APPROVED', nomor surat terbit | [ ] | [ PASS / FAIL ] |
| BB-12 | GET /api/v1/letters/{id}/download | Unduh PDF surat resmi | Valid Auth Token | HTTP 200, binary stream PDF surat ber-QR code | [ ] | [ PASS / FAIL ] |
| BB-13 | GET /api/v1/reports/attendance/export | Ekspor rekap absensi sekolah | Semester=1, format=xlsx | HTTP 200, file Excel rekapitulasi terunduh | [ ] | [ PASS / FAIL ] |
| BB-14 | GET /api/v1/audit/logs | Akses log audit sistem | Token akun non-admin | HTTP 403 Forbidden (RBAC Guard aktif) | [ ] | [ PASS / FAIL ] |

