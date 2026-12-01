# 11. Katalog Kontrak API REST (API Contract Catalog)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Acuan Kontrak | `contracts/openapi.v1.yaml` (v1.1.0) |
| Total Endpoint Backend | **55 Endpoint Terdaftar pada Django Ninja API** |
| Total Operasi Kontrak | **49 Operasi Kontrak Resmi OpenAPI + 6 Operasi Operasional** |
| Format Data | **JSON UTF-8 (Request & Response Envelope)** |

---

## 1. Konvensi Global API & Format Amplop Respon

Seluruh endpoint API berada di bawah prefiks `/api/` dan menerapkan konvensi RESTful terstandarisasi:

1. **Header Otentikasi Standar:** `Authorization: Bearer <access_token>`
2. **Pelacakan Observability:** Seluruh respon menyertakan header `X-Request-ID: req-<uuid>` untuk pelacakan jejak permintaan.
3. **Paginasi Standar:** Endpoint daftar (*list*) menerima parameter kueri `page` (default: 1) dan `page_size` (default: 20), serta mengembalikan amplop paginasi:
   ```json
   {
     "items": [...],
     "total": 533,
     "page": 1,
     "page_size": 20,
     "total_pages": 27
   }
   ```
4. **Format Amplop Kesalahan (ApiErrorEnvelope):**
   ```json
   {
     "code": "VALIDATION_ERROR | NOT_FOUND | PERMISSION_DENIED | CONCURRENCY_CONFLICT",
     "message": "Pesan deskriptif dalam Bahasa Indonesia",
     "details": [{"field": "kolom_terkait", "message": "Uraian kesalahan"}],
     "request_id": "req-9b8a7c6d5e4f3a21"
   }
   ```

---

## 2. Katalog Lengkap Endpoint API (55 Endpoint)

### 2.1. Tag: System (1 Endpoint)
| Method | Endpoint Path | Operation ID | Tujuan Bisnis | Role Berwenang | Request | Response | Status |
|---|---|---|---|---|---|---|:---:|
| `GET` | `/api/health` | `config_api_health_check` | Pemeriksaan kesehatan service backend | Publik / Infra | - | `HealthCheckResponse` | 200 |

---

### 2.2. Tag: Auth (4 Endpoint)
| Method | Endpoint Path | Operation ID | Tujuan Bisnis | Role Berwenang | Request Schema | Response Schema | Status |
|---|---|---|---|---|---|---|:---:|
| `POST` | `/api/auth/login` | `authLogin` | Masuk sistem & penerbitan token JWT | Publik | `LoginRequest` | `TokenResponse` | 200, 401, 429 |
| `POST` | `/api/auth/refresh` | `authRefresh` | Pembaruan access token sesi aktif | Terautentikasi | `RefreshRequest` | `TokenResponse` | 200, 401 |
| `POST` | `/api/auth/logout` | `authLogout` | Akhiri sesi & blacklist token di Redis | Terautentikasi | `LogoutRequest` | `MessageResponse` | 200, 401 |
| `GET` | `/api/auth/me` | `authMe` | Ambil profil pengguna & daftar peran | Terautentikasi | - | `UserProfileResponse` | 200, 401 |

---

### 2.3. Tag: Accounts (5 Endpoint)
| Method | Endpoint Path | Operation ID | Tujuan Bisnis | Role Berwenang | Request Schema | Response Schema | Status |
|---|---|---|---|---|---|---|:---:|
| `GET` | `/api/accounts/roles` | `listRoles` | Ambil daftar katalog 6 peran resmi | Administrator | - | `List[RoleResponse]` | 200, 403 |
| `GET` | `/api/accounts/users` | `listUsers` | Daftar pengguna dengan filter peran | Administrator | Query params | `UserListResponse` | 200, 403 |
| `POST` | `/api/accounts/users` | `createUser` | Pendaftaran akun staf baru | Administrator | `CreateUserRequest` | `UserDetailResponse` | 201, 422 |
| `GET` | `/api/accounts/users/{id}` | `getUserDetail` | Rincian lengkap akun staf | Administrator | - | `UserDetailResponse` | 200, 404 |
| `PATCH` | `/api/accounts/users/{id}` | `updateUser` | Ubah profil/peran/deaktivasi akun | Administrator | `UpdateUserRequest` | `UserDetailResponse` | 200, 400, 404 |

---

### 2.4. Tag: Master Data (20 Endpoint)
| Method | Endpoint Path | Operation ID | Tujuan Bisnis | Role Berwenang | Request Schema | Response Schema | Status |
|---|---|---|---|---|---|---|:---:|
| `GET` | `/api/master/academic-years` | `listAcademicYears` | Daftar tahun ajaran sekolah | Semua Staf | Query params | `AcademicYearListResponse` | 200 |
| `POST` | `/api/master/academic-years` | `createAcademicYear` | Tambah tahun ajaran baru | Administrator | `CreateAcademicYearRequest` | `AcademicYearResponse` | 201, 422 |
| `GET` | `/api/master/academic-years/{id}`| `getAcademicYearDetail`| Rincian tahun ajaran | Administrator | - | `AcademicYearResponse` | 200, 404 |
| `PATCH` | `/api/master/academic-years/{id}`| `updateAcademicYear`| Ubah status keaktifan/tanggal | Administrator | `UpdateAcademicYearRequest` | `AcademicYearResponse` | 200, 422 |
| `GET` | `/api/master/classes` | `listClasses` | Daftar rombongan belajar aktif | Semua Staf | Query params | `ClassListResponse` | 200 |
| `POST` | `/api/master/classes` | `createClass` | Tambah rombongan belajar baru | Administrator | `CreateClassRequest` | `ClassResponse` | 201, 422 |
| `GET` | `/api/master/classes/{id}` | `getClassDetail` | Rincian rombongan belajar | Semua Staf | - | `ClassResponse` | 200, 404 |
| `PATCH` | `/api/master/classes/{id}` | `updateClass` | Ubah nama atau tingkat rombel | Administrator | `UpdateClassRequest` | `ClassResponse` | 200, 422 |
| `GET` | `/api/master/employees` | `listEmployees` | Daftar pegawai dan guru | Admin, TU, Pimpinan | Query params | `EmployeeListResponse` | 200, 403 |
| `POST` | `/api/master/employees` | `createEmployee` | Tambah data pegawai baru | Administrator | `CreateEmployeeRequest` | `EmployeeResponse` | 201, 422 |
| `GET` | `/api/master/employees/{id}` | `getEmployeeDetail` | Rincian lengkap pegawai | Admin, TU, Pimpinan | - | `EmployeeResponse` | 200, 404 |
| `PATCH` | `/api/master/employees/{id}` | `updateEmployee` | Ubah biodata/status pegawai | Administrator | `UpdateEmployeeRequest` | `EmployeeResponse` | 200, 422 |
| `GET` | `/api/master/students` | `listStudents` | Daftar siswa terdaftar | Semua Staf | Query params | `StudentListResponse` | 200 |
| `POST` | `/api/master/students` | `createStudent` | Daftarkan siswa baru | Administrator | `CreateStudentRequest` | `StudentResponse` | 201, 422 |
| `GET` | `/api/master/students/{id}` | `getStudentDetail` | Rincian lengkap biodata siswa | Terotorisasi | - | `StudentResponse` | 200, 404 |
| `PATCH` | `/api/master/students/{id}` | `updateStudent` | Ubah biodata/status siswa | Administrator | `UpdateStudentRequest` | `StudentResponse` | 200, 422 |
| `GET` | `/api/master/enrollments` | `listEnrollments` | Riwayat penempatan rombel siswa | Admin, TU, Guru | Query params | `EnrollmentListResponse` | 200 |
| `POST` | `/api/master/enrollments` | `createEnrollment` | Tempatkan siswa ke rombel | Administrator, TU | `CreateEnrollmentRequest`| `EnrollmentResponse` | 201, 422 |
| `PATCH` | `/api/master/enrollments/{id}` | `updateEnrollment` | Ubah periode rombel siswa | Administrator, TU | `UpdateEnrollmentRequest`| `EnrollmentResponse` | 200, 422 |
| `DELETE`| `/api/master/enrollments/{id}` | `cancelEnrollment` | Batalkan penempatan rombel | Administrator | - | `MessageResponse` | 200, 404 |
| `GET` | `/api/master/assignments` | `listClassAssignments`| Daftar penugasan guru/wali | Admin, Guru, Wali | Query params | `AssignmentListResponse` | 200 |
| `POST` | `/api/master/assignments` | `createClassAssignment`| Tugaskan guru/wali ke rombel | Administrator | `CreateAssignmentRequest`| `AssignmentResponse` | 201, 422 |
| `PATCH` | `/api/master/assignments/{id}` | `updateClassAssignment`| Ubah periode penugasan guru | Administrator | `UpdateAssignmentRequest`| `AssignmentResponse` | 200, 422 |
| `DELETE`| `/api/master/assignments/{id}` | `cancelAssignment` | Batalkan penugasan guru | Administrator | - | `MessageResponse` | 200, 404 |

---

### 2.5. Tag: Attendance (3 Endpoint)
| Method | Endpoint Path | Operation ID | Tujuan Bisnis | Role Berwenang | Request Schema | Response Schema | Status |
|---|---|---|---|---|---|---|:---:|
| `GET` | `/api/attendance/roster` | `getAttendanceRoster` | Ambil lembar siswa & status hari ini | Guru, Wali Kelas | Query (`class_id`, `date`)| `AttendanceRosterResponse`| 200, 403 |
| `POST` | `/api/attendance/bulk` | `saveAttendanceBulk` | Simpan absensi massal atomik | Guru, Wali Kelas | `SaveAttendanceBulkRequest`| `AttendanceBulkResponse`| 200, 409, 422 |
| `GET` | `/api/attendance` | `getAttendanceRecap` | Rekapitulasi kehadiran kelas/sekolah | Guru, Wali, Kesiswaan, Pimpinan | Query params | `AttendanceRecapResponse` | 200, 403 |

---

### 2.6. Tag: Student Affairs (4 Endpoint)
| Method | Endpoint Path | Operation ID | Tujuan Bisnis | Role Berwenang | Request Schema | Response Schema | Status |
|---|---|---|---|---|---|---|:---:|
| `GET` | `/api/student-affairs/cases` | `listStudentCases` | Daftar kasus kedisiplinan siswa | Kesiswaan, Wali Kelas | Query params | `StudentCaseListResponse` | 200, 403 |
| `POST` | `/api/student-affairs/cases` | `createStudentCase` | Catat laporan kasus kesiswaan | Kesiswaan, Wali Kelas | `CreateStudentCaseRequest`| `StudentCaseResponse` | 201, 422 |
| `GET` | `/api/student-affairs/cases/{id}`| `getStudentCaseDetail`| Rincian kasus & tindakan BK (DEC-TECH-18)| Konselor Terkait, Wali Siswa | - | `StudentCaseDetailResponse`| 200, 403, 404 |
| `POST` | `/api/student-affairs/cases/{id}/transitions`| `transitionStudentCase`| Mutasi status penanganan kasus | Kesiswaan, Wali Kelas | `CaseTransitionRequest` | `StudentCaseResponse` | 200, 409, 422 |

---

### 2.7. Tag: Administration & Documents (10 Endpoint)
| Method | Endpoint Path | Operation ID | Tujuan Bisnis | Role Berwenang | Request Schema | Response Schema | Status |
|---|---|---|---|---|---|---|:---:|
| `GET` | `/api/administration/service-types`| `listServiceTypes` | Katalog master jenis surat | Semua Staf | Query params | `ServiceTypeListResponse` | 200 |
| `POST` | `/api/administration/service-types`| `createServiceType` | Tambah jenis layanan surat baru | Administrator | `CreateServiceTypeRequest`| `ServiceTypeResponse` | 201, 422 |
| `PATCH` | `/api/administration/service-types/{id}`| `updateServiceType`| Ubah jenis layanan surat | Administrator | `UpdateServiceTypeRequest`| `ServiceTypeResponse` | 200, 422 |
| `GET` | `/api/administration/requests` | `listServiceRequests`| Daftar permohonan / antrean disposisi | Tata Usaha, Pimpinan | Query (`status`, dll.) | `ServiceRequestListResponse`| 200, 403 |
| `POST` | `/api/administration/requests` | `createServiceRequest`| Buat permohonan surat baru | Tata Usaha | `CreateServiceRequest` | `ServiceRequestResponse` | 201, 422 |
| `GET` | `/api/administration/requests/{id}`| `getServiceRequestDetail`| Rincian permohonan & berkas | Tata Usaha, Pimpinan | - | `ServiceRequestDetailResponse`| 200, 404 |
| `POST` | `/api/administration/requests/{id}/documents`| `uploadRequestDocument`| Unggah lampiran berkas privat | Tata Usaha | Multipart Form File | `DocumentResponse` | 201, 415, 422 |
| `POST` | `/api/administration/requests/{id}/transitions`| `transitionServiceRequest`| Mutasi status persuratan & disposisi | TU, Pimpinan | `TransitionRequest` | `ServiceRequestResponse` | 200, 409, 422 |
| `GET` | `/api/administration/documents` | `listArchivedDocuments`| Daftar arsip dokumen fisik | Tata Usaha, Pimpinan | Query params | `DocumentListResponse` | 200, 403 |
| `GET` | `/api/administration/documents/{id}/download`| `downloadPrivateDocument`| Unduh berkas fisik privat aman | Terotorisasi (TU/Pimpinan)| - | File Stream (PDF/Gambar) | 200, 403, 404 |

---

### 2.8. Tag: Reports & Audit (4 Endpoint)
| Method | Endpoint Path | Operation ID | Tujuan Bisnis | Role Berwenang | Request Schema | Response Schema | Status |
|---|---|---|---|---|---|---|:---:|
| `GET` | `/api/reports/dashboard` | `getDashboardMetrics` | Metrik agregasi dasbor real-time | Semua Peran | Query (`role_scope`) | `DashboardMetricsResponse`| 200 |
| `GET` | `/api/reports/attendance.xlsx` | `exportAttendanceExcel`| Unduh rekapitulasi presensi Excel | Guru, Wali, Kesiswaan, Pimpinan | Query (`class_id`, dll.) | Binary Excel (.xlsx) | 200, 403 |
| `GET` | `/api/reports/administration.pdf`| `exportAdministrationPdf`| Unduh rekapitulasi surat resmi PDF | Tata Usaha, Pimpinan | Query params | Binary PDF (.pdf) | 200, 403 |
| `GET` | `/api/audit-logs` | `listAuditLogs` | Jelajahi jejak log audit sistem | Administrator | Query (`action`, `date`)| `AuditLogListResponse` | 200, 403 |
