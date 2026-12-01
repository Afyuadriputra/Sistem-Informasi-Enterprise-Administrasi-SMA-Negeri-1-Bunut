# 26. Protokol Pemeliharaan Dokumentasi Sistem (Documentation Maintenance)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Tujuan Protokol | Menjaga Basis Pengetahuan Tetap Akurat, Tersinkronisasi & Evergreen |
| Pengelola | Lead Documentation Engineer / System Architect |

---

## 1. Prinsip Pemeliharaan Basis Pengetahuan (Evergreen Philosophy)

Dokumentasi yang usang lebih berbahaya daripada ketiadaan dokumentasi. Setiap perubahan kode atau arsitektur pada masa depan **wajib** diikuti dengan pembaruan dokumen pengetahuan terkait pada direktori [docs/system-knowledge/](00_DOCUMENTATION_INDEX.md) sesuai pemicu (*triggers*) yang telah ditetapkan.

```mermaid
flowchart TD
    CHANGE["Perubahan pada Repositori"] --> DETECT{"Jenis Perubahan"}
    
    DETECT -- Logika Bisnis / Status --> D_BIZ["Update 04_BUSINESS_PROCESS.md &<br/>17_ENTITY_STATE_MACHINES.md"]
    DETECT -- Endpoint API Baru / Ubah Payload --> D_API["Prosedur CCR -> Update openapi.v1.yaml<br/>-> Update 11_API_CONTRACT_CATALOG.md &<br/>22_CONTRACT_ALIGNMENT_AUDIT.md"]
    DETECT -- Migrasi Tabel Basis Data --> D_DB["Update database.dbml -><br/>Update 09_DATABASE_ARCHITECTURE.md &<br/>10_DATA_DICTIONARY.md"]
    DETECT -- Hak Akses Peran / RBAC --> D_RBAC["Update docs/RBAC_MATRIX.md &<br/>05_ROLE_AND_PERMISSION_MATRIX.md"]
    DETECT -- Halaman Frontend Baru --> D_FE["Update 13_PAGE_INVENTORY.md &<br/>14_COMPONENT_INVENTORY.md"]
    DETECT -- Penambahan Kasus Pengujian --> D_TEST["Update 21_TESTING_AND_VERIFICATION.md &<br/>16_FEATURE_TRACEABILITY_MATRIX.md"]
```

---

## 2. Pemicu Pembaruan & Dokumen yang Wajib Disinkronkan

| Pemicu Perubahan (*Change Trigger*) | Contoh Kasus Nyata | Berkas yang Wajib Diperbarui |
|---|---|---|
| **Perubahan Aturan Bisnis** | Perubahan batas waktu koreksi presensi atau syarat persetujuan surat dinas. | `04_BUSINESS_PROCESS_WORKFLOW.md`, `17_ENTITY_STATE_MACHINES.md`, `06_USER_JOURNEY_AND_USER_GUIDE.md` |
| **Mutasi Kontrak API** | Penambahan parameter kueri filter atau perubahan skema payload JSON. | `coordination/CONTRACT_CHANGE_REQUESTS.md`, `contracts/openapi.v1.yaml`, `11_API_CONTRACT_CATALOG.md`, `22_CONTRACT_ALIGNMENT_AUDIT.md` |
| **Migrasi Skema Basis Data** | Penambahan kolom, indeks baru, atau tabel baru via `makemigrations`. | `contracts/database.dbml`, `09_DATABASE_ARCHITECTURE.md`, `10_DATA_DICTIONARY.md` |
| **Pembaruan Otorisasi & RBAC** | Perubahan wewenang tindakan antar-peran atau pengesahan item SOP baru. | `docs/RBAC_MATRIX.md`, `05_ROLE_AND_PERMISSION_MATRIX.md` |
| **Pengembangan Halaman Web** | Penambahan rute halaman baru atau komponen antarmuka atomik baru. | `13_FRONTEND_PAGE_INVENTORY.md`, `14_FRONTEND_COMPONENT_INVENTORY.md` |
| **Penambahan Kasus Uji** | Penambahan skenario test baru di Pytest, Vitest, atau Playwright E2E. | `21_TESTING_AND_VERIFICATION.md`, `16_FEATURE_TRACEABILITY_MATRIX.md` |
| **Keputusan Arsitektur Kunci** | Penggantian pustaka, perubahan algoritma caching, atau pembaruan keamanan. | `03_SYSTEM_ARCHITECTURE.md`, `19_AUTHENTICATION_AND_SECURITY.md`, `.trail/learnings/` |

---

## 3. Protokol Penambahan Memori Pembelajaran Trail-Code (`.trail/learnings/`)

Ketika sebuah sesi kerja berhasil memecahkan masalah arsitektur kompleks atau menetapkan konvensi baru, agent/pengembang wajib mencatatnya ke direktori `.trail/learnings/` dengan aturan berikut:

1. **Format Nama Berkas:**
   ```text
   .trail/learnings/NN_topik_pembelajaran_singkat.md
   ```
   (Contoh: `01_project_architecture_and_monolith_structure.md`).
2. **Struktur Isi Standar:**
   - **Judul Pembelajaran:** Singkat dan padat.
   - **Konteks & Masalah:** Apa yang dihadapi dan mengapa memerlukan penanganan khusus.
   - **Keputusan / Temuan Terverifikasi:** Solusi konkret yang dipilih dan bukti bahwa solusi tersebut bekerja.
   - **Apa yang Harus Diwaspadai (*What to watch out for*):** Jebakan atau risiko regresi yang mungkin muncul di masa depan jika kode diubah sembarangan.
   - **Referensi Bukti Sumber:** File, simbol, dan pengujian terkait.

---

## 4. Daftar Periksa Kualitas Dokumentasi (Checklist)

Sebelum menandai dokumentasi selesai:
- [x] Seluruh tautan antar-dokumen menggunakan format Markdown relatif (*relative links*) yang valid.
- [x] Tidak ada nomor baris atau klaim fungsional yang dikarang tanpa verifikasi kode aktual.
- [x] Tidak ada kata sandi aktif, token, kunci rahasia, atau data pribadi yang bocor pada teks dokumentasi.
- [x] Seluruh blok diagram Mermaid memiliki sintaks yang valid dan dapat di-render dengan sempurna.
- [x] Bahasa pengantar menggunakan Bahasa Indonesia formal, lugas, profesional, dan mempertahankan istilah teknis asli.
