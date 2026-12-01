# 25. Panduan Orientasi AI Coding Agent (AI Agent Project Handoff)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & MANDATORY ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Target Pembaca | **AI Coding Agent Baru / Sesi Pengembangan AI Masa Depan** |
| Acuan Mutlak | Root `AGENTS.md`, `coordination/*`, `contracts/*` |
| Pengelola | Lead Integration Agent / Coordinator |

---

## 1. Selamat Datang, AI Coding Agent!

Dokumen ini adalah instruksi operasional resmi bagi AI coding agent pada sesi percakapan berikutnya. Sistem ini bukan proyek percobaan sederhana, melainkan **Sistem Informasi Enterprise Administrasi Sekolah** berskala penuh dengan integritas kontrak API ketat, arsitektur modular monolith, dan ribuan data operasional yang telah diverifikasi.

Sebelum menyentuh satu baris kode pun, Anda **wajib** memahami aturan main, batasan kepemilikan berkas, dan tata kelola navigasi kode di repositori ini.

---

## 2. Urutan Membaca Wajib bagi AI Agent (Reading Order)

Jangan membaca seluruh repositori secara acak. Ikuti urutan baca yang efisien untuk meminimalkan konsumsi token dan memaksimalkan pemahaman konteks:

```text
1. AGENTS.md                               <- Master rules, batasan peran & file ownership
2. SYSTEM_KNOWLEDGE.md                     <- Pintu gerbang utama repositori
3. docs/system-knowledge/00_DOCUMENTATION_INDEX.md  <- Peta indeks seluruh modul
4. docs/system-knowledge/25_AI_AGENT_PROJECT_HANDOFF.md <- [Dokumen Ini] Pedoman kerja AI
5. docs/system-knowledge/03_SYSTEM_ARCHITECTURE.md <- Arsitektur Granian, Django & React
6. docs/system-knowledge/05_ROLE_AND_PERMISSION_MATRIX.md <- Hak akses 6 peran & Deny-by-Default
7. docs/system-knowledge/11_API_CONTRACT_CATALOG.md <- Katalog lengkap 55 endpoint
8. docs/system-knowledge/15_END_TO_END_SYSTEM_WORKFLOW.md <- Penelusuran alur data E2E
9. docs/system-knowledge/20_DEPENDENCY_AND_IMPACT_MAP.md <- Peta blast radius sebelum edit
10. Berkas status terkini di coordination/ (PROJECT_STATUS.md, BACKEND_STATUS.md, FRONTEND_STATUS.md)
11. Catatan pembelajaran di .trail/learnings/
12. Kode sumber spesifik yang relevan dengan tugas Anda
```

---

## 3. Batas Kepemilikan Berkas (File Ownership Boundaries)

Anda **DILARANG KERAS** melanggar batas kepemilikan berkas berdasarkan peran yang Anda emban:

```mermaid
graph LR
    subgraph BACKEND_AGENT ["Backend Agent"]
        B_WRITE["Writable: backend/**<br/>coordination/BACKEND_STATUS.md"]
        B_READ["Read-Only: frontend/**, design/**,<br/>contracts/**, docs/**"]
    end

    subgraph FRONTEND_AGENT ["Frontend Agent"]
        F_WRITE["Writable: frontend/**<br/>coordination/FRONTEND_STATUS.md"]
        F_READ["Read-Only: backend/**, design/**,<br/>contracts/**, docs/**"]
    end

    subgraph COORDINATOR_AGENT ["Integration / Coordinator Agent"]
        C_WRITE["Writable: contracts/**, coordination/*,<br/>docs/system-knowledge/**, SYSTEM_KNOWLEDGE.md,<br/>integration/**"]
        C_READ["Read-Only: Seluruh repositori (izin analisis)"]
    end
```

### Aturan Ketat Isolasi:
1. Backend Agent **DILARANG** menyentuh `frontend/**` atau `design/**`.
2. Frontend Agent **DILARANG** menyentuh `backend/**` atau `design/**`.
3. Jika ditemukan ketidaksesuaian kontrak pada sisi lain, **JANGAN** memperbaikinya secara sepihak. Ajukan permohonan melalui [coordination/CONTRACT_CHANGE_REQUESTS.md](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/coordination/CONTRACT_CHANGE_REQUESTS.md).
4. Berkas desain `.pen` (`design/master-canvas.pen`) dikelola secara eksklusif oleh Pencil MCP tool, tidak boleh diedit sebagai berkas teks.

---

## 4. Cara Menavigasi Kode: Menggunakan CodeGraph & Trail-Code

### 4.1. Gunakan CodeGraph MCP (`codegraph_explore`)
Jangan menggunakan pembacaan file mentah (*read file loops*) yang menghabiskan kuota token jika Anda ingin menelusuri simbol atau alur. Gunakan tool MCP `codegraph_explore`:
- **Panggilan Contoh:**
  ```json
  {
    "query": "save_attendance_bulk AttendanceService roster_version"
  }
  ```
- Tool ini secara instan mengembalikan baris kode verbatim, simbol terkait, serta daftar seluruh pemanggil (*callers*) dan uji coba yang bergantung padanya (*blast radius*).

### 4.2. Gunakan Memori Persisten Trail-Code (`.trail/learnings/`)
Periksa direktori `.trail/learnings/` untuk membaca keputusan arsitektur masa lalu yang telah divalidasi. Sebelum menyelesaikan sesi kerja besar, catat pembelajaran baru ke dalam berkas markdown ringkas di direktori tersebut.

---

## 5. Protokol Kerja Aman (Safe Change Protocol)

Jika Anda ditugaskan memperbaiki bug atau memutakhirkan fitur:

1. **Langkah 1 (Analisis Dampak):** Buka [20_DEPENDENCY_AND_IMPACT_MAP.md](20_DEPENDENCY_AND_IMPACT_MAP.md) atau jalankan `codegraph_explore` untuk melihat modul apa saja yang akan terdampak.
2. **Langkah 2 (Eksekusi Terisolasi):** Ubah kode hanya pada cakupan yang menjadi hak tulis peran Anda.
3. **Langkah 3 (Verifikasi Regresi Segera):**
   - Jika mengubah backend: Jalankan `pytest backend/tests/test_<modul>.py`.
   - Jika mengubah frontend: Jalankan `npm --prefix frontend run test` dan `npm --prefix frontend run typecheck`.
4. **Langkah 4 (Pembaruan Status Sesi):** Catat langkah yang telah Anda selesaikan pada berkas status terkait di `coordination/` sebelum mengakhiri giliran.

---

## 6. Daftar Larangan Mutlak (Forbidden Actions)

1. **JANGAN PERNAH** menjalankan `manage.py flush` atau menghapus data presensi di basis data. Data 11.376 presensi adalah aset pengujian valid.
2. **JANGAN PERNAH** menampilkan kata sandi aktif, API key, atau secrets pada pesan chat atau dokumen publik. Gunakan referensi ke `docs/guide/ACCOUNTS.local.md`.
3. **JANGAN PERNAH** mengarang nama endpoint, parameter, atau role baru yang tidak ada dalam kontrak atau kode sumber.
4. **JANGAN PERNAH** menambahkan pustaka atau dependensi baru jika pustaka yang ada sudah mencukupi kebutuhan.
5. **JANGAN PERNAH** melakukan git commit atau push otomatis tanpa instruksi eksplisit dari pengguna.
