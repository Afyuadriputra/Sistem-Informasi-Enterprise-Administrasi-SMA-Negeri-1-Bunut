# 18. Pemetaan Data Dasbor & Formula Agregasi (Dashboard Mapping)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Endpoint Pemasok | `GET /api/reports/dashboard` (`apps.reports.api.get_dashboard`) |
| Lapisan Logika | [backend/apps/reports/selectors.py](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/backend/apps/reports/selectors.py) (`get_dashboard_metrics`) |
| Mekanisme Cache | **Redis 7 (TTL: 300 Detik / 5 Menit, Kebijakan Fail-Open)** |

---

## 1. Ikhtisar Arsitektur Dasbor Berbasis Peran

Antarmuka dasbor utama [frontend/src/pages/dashboard/DashboardPage.tsx](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/pages/dashboard/DashboardPage.tsx) menyajikan widget metrik indikator kinerja (*KPI*) yang disaring secara dinamis berdasarkan peran aktif pengguna:

```mermaid
graph TD
    CLIENT["DashboardPage (React)"] -->|GET /api/reports/dashboard| ROUTER["apps.reports.api"]
    ROUTER --> SELECTOR["apps.reports.selectors.get_dashboard_metrics"]
    
    SELECTOR --> CACHE_CHECK{"Periksa Cache Redis<br/>dashboard:metrics:{actor}:{scope}"}
    CACHE_CHECK -- Hit (Ada Data) --> RETURN_CACHE["Kembalikan Data Cache Langsung"]
    
    CACHE_CHECK -- Miss / Redis Offline --> ORM_QUERY["Eksekusi Agregasi Django ORM"]
    ORM_QUERY --> SET_CACHE["Simpan ke Redis (TTL: 300s)"]
    SET_CACHE --> RETURN_RESP["Kembalikan DashboardMetricsResponse"]
    RETURN_CACHE --> RETURN_RESP
    RETURN_RESP --> CLIENT
```

---

## 2. Matriks Pemetaan Metrik & Formula Agregasi per Peran

| Peran Aktif | Widget Antarmuka | Nama Metrik | Formula Perhitungan Aktual | Sumber Data ORM / SQL | Referensi Berkas |
|---|---|---|---|---|---|
| **Administrator** | Kartu Siswa Aktif | `active_students_count` | `COUNT(id) WHERE status = 'AKTIF'` | `Student.objects.filter(status='AKTIF')` | `selectors.py:67` |
| **Administrator** | Kartu Kasus Berjalan | `pending_cases_count` | `COUNT(id) WHERE status IN ('BARU', 'DIPROSES')` | `StudentCase.objects.filter(status__in=[...])` | `selectors.py:68` |
| **Administrator** | Antrean Permohonan | `pending_requests_count`| `COUNT(id) WHERE status IN ('DIAJUKAN', 'DIPROSES', 'MENUNGGU_PERSETUJUAN')` | `ServiceRequest.objects.filter(...)` | `selectors.py:75` |
| **Administrator** | Ringkasan Presensi | `attendance_rate_pct` | `(SUM(HADIR) / COUNT(total_record)) * 100` | `Attendance.objects.filter(date=today)` | `selectors.py:83-89`|
| **Pimpinan (Kepsek)** | Antrean Disposisi | `pending_requests_count`| `COUNT(id) WHERE status = 'MENUNGGU_PERSETUJUAN'` | `ServiceRequest.objects.filter(status='MENUNGGU_PERSETUJUAN')` | `selectors.py:71` |
| **Pimpinan (Kepsek)** | Tingkat Hadir Sekolah | `attendance_rate_pct` | `(SUM(HADIR) / COUNT(total_record)) * 100` | `Attendance.objects.filter(date=today)` | `selectors.py:83-89`|
| **Pimpinan (Kepsek)** | Kasus Aktif Sekolah | `pending_cases_count` | `COUNT(id) WHERE status IN ('BARU', 'DIPROSES')` | `StudentCase.objects.filter(...)` | `selectors.py:68` |
| **Guru Mata Pelajaran**| Rombel Ditugaskan | `assigned_classes_count`| `COUNT(DISTINCT school_class_id)` | `ClassAssignment.objects.filter(employee__user=actor)` | `selectors.py:140`|
| **Guru Mata Pelajaran**| Siswa Dalam Cakupan | `active_students_count` | `COUNT(DISTINCT student_id) WHERE class IN assigned_classes` | `Student.objects.filter(enrollments__school_class_id__in=...)` | `selectors.py:143`|
| **Guru Mata Pelajaran**| Kehadiran Rombel | `attendance_rate_pct` | `(SUM(HADIR) / COUNT(record)) * 100` kelas tugas hari ini | `Attendance.objects.filter(school_class_id__in=..., date=today)` | `selectors.py:170-176`|
| **Wali Kelas** | Kehadiran Rombel Binaan| `attendance_rate_pct` | `(SUM(HADIR) / COUNT(record)) * 100` kelas binaan hari ini | `Attendance.objects.filter(school_class_id__in=homeroom_ids, date=today)` | `selectors.py:170-176`|
| **Wali Kelas** | Kasus Siswa Binaan | `pending_cases_count` | `COUNT(cases) siswa kelas binaan yang aktif` | `StudentCase.objects.filter(student__enrollments__school_class_id__in=homeroom_ids)` | `selectors.py:161-168`|
| **Kesiswaan** | Kasus Aktif Kesiswaan | `pending_cases_count` | `COUNT(id) WHERE status IN ('BARU', 'DIPROSES')` | `StudentCase.objects.filter(status__in=[BARU, DIPROSES])` | `selectors.py:103`|
| **Kesiswaan** | Tingkat Kehadiran | `attendance_rate_pct` | `(SUM(HADIR) / COUNT(total_record)) * 100` seluruh rombel | `Attendance.objects.filter(date=today)` | `selectors.py:104-110`|
| **Tata Usaha** | Permohonan Butuh Proses| `pending_requests_count`| `COUNT(id) status DIAJUKAN/DIPROSES/MENUNGGU` | `ServiceRequest.objects.filter(status__in=[...])` | `selectors.py:124-130`|
| **Tata Usaha** | Total Siswa Terdaftar | `active_students_count` | `COUNT(id) WHERE status = 'AKTIF'` | `Student.objects.filter(status='AKTIF')` | `selectors.py:123`|

---

## 3. Strategi Caching & Penskalaan Dasbor

1. **Format Kunci Cache Redis:**
   ```text
   dashboard:metrics:{actor_id}:{role_scope}:{start_date}:{end_date}
   ```
2. **Durasi Masa Berlaku (*Time-to-Live*):** 300 detik (5 menit).
3. **Pembersihan Cache Otomatis (*Cache Invalidation*):**
   - Setiap kali terjadi mutasi presensi (`save_attendance_bulk`), mutasi kasus kesiswaan (`transition_case`), atau mutasi permohonan surat (`transition_service_request`), sistem memanggil fungsi:
     ```python
     apps.reports.services.invalidate_dashboard_cache()
     ```
   - Fungsi ini secara otomatis menghapus kunci cache metrik di Redis, memastikan pimpinan atau staf langsung melihat data termutakhir pada pembacaan berikutnya.
4. **Kebijakan Fail-Open (Ketahanan Gangguan):** Jika service Redis mati atau koneksi jaringan ke WSL2 terputus, selector menangkap error koneksi secara transparan, melewati cache, dan langsung mengeksekusi kueri agregasi SQL ke basis data tanpa melempar HTTP 500 ke antarmuka pengguna.
