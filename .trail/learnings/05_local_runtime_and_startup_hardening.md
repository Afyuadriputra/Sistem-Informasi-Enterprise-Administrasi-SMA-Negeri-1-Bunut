# Learning: Local Runtime Orchestration, Healthcheck & Data Preservation

## Context & Decision
Pada pengoperasian server lokal di Windows, server rentan meninggalkan proses zombie Granian atau Vite saat dihentikan, atau gagal menyala akibat ketergantungan Redis.
Selain itu, basis data lokal telah terisi dataset realistis (533 siswa, 50 pegawai, 45 akun, 11.376 presensi, 74 kasus, 170 permohonan surat). Dataset ini wajib dipreservasi 100% dan tidak boleh di-reset saat startup.

## Verified Implementation
- Skrip `scripts/start-local.ps1` telah diperkuat:
  1. Default runner: Granian ASGI 2.8.8 (`-Runner granian`) dengan opsi fallback `runserver`.
  2. **Loopback Binding Guard:** Menolak binding ke `0.0.0.0` atau IP publik non-loopback untuk mencegah eksposur kredensial pengujian lokal ke jaringan luar.
  3. **Deteksi Instance Eksis & Port Conflict:** Memeriksa port 8000 dan 3000 via socket .NET. Jika service sudah sehat, melaporkan URL aktif tanpa membuat proses duplikat.
  4. **Bounded Healthcheck Polling:** Memvalidasi kesiapan `/api/health` dan root Vite dalam batas waktu 20 detik dengan indikator visual.
  5. **Tree Termination:** Menangkap sinyal `Ctrl+C` dan menghentikan seluruh pohon proses secara rekursif via `taskkill.exe /PID <pid> /T /F`.
- **Data Preservation:** Skrip tidak menjalankan seeder otomatis atau migrasi otomatis tanpa flag eksplisit.
- **Credential Isolation:** Kata sandi pengujian lokal terisolasi di `docs/guide/ACCOUNTS.local.md` yang terdaftar pada `.gitignore` dan tidak ter-commit ke git.

## What to Watch Out For
- Jangan pernah menjalankan `python manage.py flush` atau `Attendance.objects.all().delete()`.
- Jangan menyimpan kredensial aktif pada dokumen publik atau berkas log.

## References
- Script: `scripts/start-local.ps1`
- Test: `backend/tests/test_real_redis_integration.py` (PASS), `integration/run_all_integration_tests.py` (PASS)
- Documentation: `docs/system-knowledge/24_DEVELOPER_ONBOARDING_GUIDE.md`, `docs/guide/TECHNICAL_GUIDE.md`
