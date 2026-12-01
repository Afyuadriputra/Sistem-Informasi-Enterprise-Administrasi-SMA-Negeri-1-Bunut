# 20. Peta Dependensi, Keterkaitan Modul & Analisis Dampak (Blast Radius)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Alat Analisis | **CodeGraph MCP AST Analysis & Verifikasi Kode Sumber Aktual** |
| Pengelola | Principal Software Architect / Quality Assurance Lead |

---

## 1. Peta Ketergantungan Modul Pusat (Central Dependency Graph)

Analisis grafik dependensi menunjukkan struktur hirarkis yang rapi tanpa adanya ketergantungan melingkar (*no circular dependencies*):

```mermaid
graph TD
    subgraph SHARED_CONTRACTS ["Kontrak Bersama (Source of Truth)"]
        CONTRACT_API["contracts/openapi.v1.yaml"]
        CONTRACT_DB["contracts/database.dbml"]
    end

    subgraph CORE_KERNEL ["Kernel Bersama"]
        CORE["apps.core<br/>(AppException, require_roles, RequestID)"]
    end

    subgraph CENTRAL_ENTITIES ["Entitas Pusat (Paling Banyak Dirujuk)"]
        ACC_USER["apps.accounts.models.User"]
        MST_STUDENT["apps.master_data.models.Student"]
        MST_CLASS["apps.master_data.models.SchoolClass"]
        MST_EMP["apps.master_data.models.Employee"]
    end

    subgraph CONSUMING_MODULES ["Modul Transaksional Turunan"]
        ATT["apps.attendance<br/>(Attendance, Bulk Service)"]
        SA["apps.student_affairs<br/>(StudentCase, Privacy BK)"]
        ADM["apps.administration<br/>(ServiceRequest, Documents)"]
        REP["apps.reports<br/>(Dashboard Metrics, Export)"]
    end

    subgraph FRONTEND_CORE ["Fondasi Frontend"]
        TYPES["src/types/api.generated.ts"]
        API_CLIENT["src/lib/api-client.ts"]
        AUTH_STORE["src/stores/auth-store.ts"]
    end

    CONTRACT_API --> TYPES
    CONTRACT_API -.->|Pedoman Rute| ATT
    CONTRACT_API -.->|Pedoman Rute| SA
    CONTRACT_API -.->|Pedoman Rute| ADM
    CONTRACT_DB -.-> CENTRAL_ENTITIES

    CORE --> CENTRAL_ENTITIES
    CORE --> CONSUMING_MODULES

    ACC_USER --> MST_EMP
    ACC_USER --> ATT
    ACC_USER --> SA
    ACC_USER --> ADM
    ACC_USER --> REP

    MST_STUDENT --> ATT
    MST_STUDENT --> SA
    MST_STUDENT --> ADM
    MST_CLASS --> ATT
    MST_EMP --> SA

    TYPES --> API_CLIENT
    API_CLIENT --> AUTH_STORE
```

---

## 2. Berkas Kritis & Analisis Cakupan Dampak (*Blast Radius Analysis*)

Berikut adalah berkas-berkas dengan dampak perubahan tertinggi (*high-impact files*) yang wajib diperlakukan dengan kehati-hatian ekstra:

### 2.1. `backend/apps/accounts/models.py` (`User`, `Role`, `UserRole`)
- **Tingkat Risiko:** **KRITIS (CRITICAL)**
- **Jumlah Pemanggil / Dependents:** 27+ pemanggil langsung di backend, 15+ berkas pengujian.
- **Modul Terdampak:** `apps.accounts`, `apps.master_data`, `apps.attendance`, `apps.student_affairs`, `apps.administration`, `apps.reports`, `apps.core.management.commands.seed_school_data`.
- **Dampak jika Berubah:** Perubahan struktur `User` akan memengaruhi seluruh otentikasi JWT, relasi `recorded_by` pada presensi, `assigned_to` pada kesiswaan, `created_by` pada persuratan, serta seluruh pengujian otorisasi.
- **Rangkaian Pengujian Wajib:**
  ```powershell
  pytest backend/tests/test_accounts.py backend/tests/test_jwt_security.py backend/tests/test_rbac_matrix.py integration/test_int_m2_auth.py
  ```

---

### 2.2. `backend/apps/master_data/models.py` (`Student`, `SchoolClass`, `Employee`)
- **Tingkat Risiko:** **KRITIS (CRITICAL)**
- **Jumlah Pemanggil / Dependents:** 40+ pemanggil lintas 6 modul.
- **Modul Terdampak:** Presensi (`attendances`), Kasus Siswa (`student_cases`), Permohonan Surat Siswa (`service_requests`), Ekspor Excel/PDF, Dasbor Metrik.
- **Dampak jika Berubah:** Mempengaruhi integritas relasi foreign key penempatan kelas (`enrollments`) dan penugasan mengajar (`class_assignments`).
- **Rangkaian Pengujian Wajib:**
  ```powershell
  pytest backend/tests/test_master_data.py backend/tests/test_attendance.py backend/tests/test_student_affairs.py backend/tests/test_administration.py integration/test_int_m3_master_data.py
  ```

---

### 2.3. `contracts/openapi.v1.yaml` (Kontrak API Resmi)
- **Tingkat Risiko:** **KRITIS (CRITICAL)**
- **Modul Terdampak:** Seluruh router Django Ninja di backend dan seluruh halaman serta hook TanStack Query di frontend.
- **Dampak jika Berubah:** Perubahan nama endpoint, metode HTTP, atau struktur skema tanpa sinkronisasi akan menyebabkan `TypeScript typecheck` gagal atau error HTTP 422/404 pada antarmuka pengguna.
- **Rangkaian Pengujian Wajib:**
  ```powershell
  pytest backend/tests/test_contract.py
  npm --prefix frontend run test:contract
  npm --prefix frontend run typecheck
  ```

---

### 2.4. `frontend/src/lib/api-client.ts` (Klien Jaringan & Refresh Token Interceptor)
- **Tingkat Risiko:** **TINGGI (HIGH)**
- **Modul Terdampak:** Seluruh 18 halaman aplikasi frontend.
- **Dampak jika Berubah:** Kesalahan logika antrean refresh token dapat menyebabkan *infinite loop refresh*, pengguna terlempar keluar tiba-tiba (*unexpected logout*), atau kegagalan penyertaan Bearer token.
- **Rangkaian Pengujian Wajib:**
  ```powershell
  npm --prefix frontend run test tests/unit/api-client.test.ts tests/security/safe-retry.test.ts tests/security/token-storage.test.ts
  ```

---

### 2.5. `backend/apps/attendance/services.py` (`save_attendance_bulk`)
- **Tingkat Risiko:** **TINGGI (HIGH)**
- **Modul Terdampak:** Modul presensi harian, audit trail simple-history, dasbor kehadiran real-time, ekspor Excel, pengujian beban konkurensi.
- **Dampak jika Berubah:** Risiko benturan data (*lost updates*), inkonsistensi versi roster, atau perlambatan waktu transaksi basis data massal.
- **Rangkaian Pengujian Wajib:**
  ```powershell
  pytest backend/tests/test_attendance.py backend/tests/test_attendance_concurrency.py integration/test_int_m4_attendance.py
  ```

---

## 3. Matriks Risiko Perubahan Berkas & Pengujian Regresi

| Komponen / Berkas yang Dimodifikasi | Tingkat Risiko | Potensi Dampak Regresi | Pengujian Regresi Minimum yang Wajib Dijalankan |
|---|:---:|---|---|
| `backend/config/settings.py`, `env.py` | **CRITICAL** | Kerusakan koneksi DB, kegagalan Redis, salah konfigurasi CORS | `pytest backend/tests/test_environment_config.py backend/tests/test_core.py` |
| `backend/config/api.py` (Error Handlers) | **CRITICAL** | Inkonsistensi format JSON error, kegagalan 422/409 | `pytest backend/tests/test_contract.py integration/test_int_m1_foundation.py` |
| `backend/apps/core/security.py` | **HIGH** | Kebocoran hak akses, kegagalan otorisasi peran | `pytest backend/tests/test_rbac_matrix.py` |
| `backend/apps/student_affairs/selectors.py` | **HIGH** | Kebocoran catatan privasi konseling BK (DEC-TECH-18) | `pytest backend/tests/test_privacy_dec_tech_18.py backend/tests/test_student_affairs.py` |
| `backend/apps/administration/services.py` | **HIGH** | Kerusakan mesin status surat, kegagalan unggah privat | `pytest backend/tests/test_administration.py backend/tests/test_private_files.py` |
| `frontend/src/stores/auth-store.ts` | **HIGH** | Kegagalan login, kesalahan multi-role switching | `npm --prefix frontend run test tests/unit/auth-store.test.ts` |
| `frontend/src/components/ProtectedRoute.tsx` | **MEDIUM** | Pengguna berwenang ditolak akses atau sebaliknya | `npm --prefix frontend run test tests/e2e/auth-and-roles.spec.ts` |
| `frontend/src/components/organisms/DataTable.tsx`| **MEDIUM** | Kerusakan paginasi atau tampilan data tabel | `npm --prefix frontend run test tests/components/organisms.test.tsx` |
