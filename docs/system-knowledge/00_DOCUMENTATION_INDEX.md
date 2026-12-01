# 00. Master Documentation Index & Knowledge Navigation

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Tanggal Pembaruan | 16 November 2026 |
| Lingkup Analisis | Seluruh Direktori Repositori (`backend/`, `frontend/`, `contracts/`, `docs/`, `scripts/`) |
| Pengelola | Senior System Architect / Documentation Engineer |

---

## 1. Peta Indeks Dokumentasi Pengetahuan Terpusat

Indeks ini memetakan 28 dokumen pengetahuan sistem yang saling terhubung dengan tautan relatif (*relative links*). Setiap dokumen memiliki fokus analitis mendalam berbasis bukti implementasi aktual (*runtime-verified evidence*).

```mermaid
flowchart TD
    ROOT["SYSTEM_KNOWLEDGE.md<br/>(Master Root Entry)"] --> IDX["00_DOCUMENTATION_INDEX.md<br/>(Peta Indeks & Navigasi)"]
    
    subgraph ARSITEKTUR_SISTEM ["Fondasi Arsitektur & Struktur"]
        IDX --> D01["01_SYSTEM_OVERVIEW.md"]
        IDX --> D02["02_REPOSITORY_STRUCTURE.md"]
        IDX --> D03["03_SYSTEM_ARCHITECTURE.md"]
        IDX --> D20["20_DEPENDENCY_AND_IMPACT_MAP.md"]
    end

    subgraph PROSES_DAN_PERAN ["Bisnis, Otorisasi & Alur Kerja"]
        IDX --> D04["04_BUSINESS_PROCESS_WORKFLOW.md"]
        IDX --> D05["05_ROLE_AND_PERMISSION_MATRIX.md"]
        IDX --> D06["06_USER_JOURNEY_AND_USER_GUIDE.md"]
        IDX --> D15["15_END_TO_END_SYSTEM_WORKFLOW.md"]
        IDX --> D16["16_FEATURE_TRACEABILITY_MATRIX.md"]
        IDX --> D17["17_ENTITY_STATE_MACHINES.md"]
        IDX --> D18["18_DASHBOARD_DATA_MAPPING.md"]
    end

    subgraph BACKEND_DAN_DATA ["Backend, Data & Keamanan"]
        IDX --> D07["07_BACKEND_ARCHITECTURE.md"]
        IDX --> D08["08_BACKEND_REQUEST_LIFECYCLE.md"]
        IDX --> D09["09_DATABASE_ARCHITECTURE.md"]
        IDX --> D10["10_DATA_DICTIONARY.md"]
        IDX --> D19["19_AUTHENTICATION_AND_SECURITY.md"]
    end

    subgraph KONTRAK_DAN_FRONTEND ["Kontrak API & Frontend Web"]
        IDX --> D11["11_API_CONTRACT_CATALOG.md"]
        IDX --> D12["12_FRONTEND_ARCHITECTURE.md"]
        IDX --> D13["13_FRONTEND_PAGE_INVENTORY.md"]
        IDX --> D14["14_FRONTEND_COMPONENT_INVENTORY.md"]
        IDX --> D22["22_CONTRACT_ALIGNMENT_AUDIT.md"]
    end

    subgraph PENGUJIAN_DAN_OPERASIONAL ["Kualitas, Risiko & Operasional"]
        IDX --> D21["21_TESTING_AND_VERIFICATION.md"]
        IDX --> D23["23_KNOWN_GAPS_AND_RISKS.md"]
        IDX --> D24["24_DEVELOPER_ONBOARDING_GUIDE.md"]
        IDX --> D25["25_AI_AGENT_PROJECT_HANDOFF.md"]
        IDX --> D26["26_DOCUMENTATION_MAINTENANCE.md"]
        IDX --> D27["27_FINAL_KNOWLEDGE_AUDIT_REPORT.md"]
    end
```

---

## 2. Katalog Lengkap Modul Dokumentasi

| No | Berkas Dokumentasi | Fokus Utama & Tanggung Jawab Isi | Target Pembaca |
|---|---|---|---|
| **00** | [00_DOCUMENTATION_INDEX.md](00_DOCUMENTATION_INDEX.md) | Indeks navigasi terpadu, urutan membaca, dan keterkaitan antardokumen. | Semua Peran |
| **01** | [01_SYSTEM_OVERVIEW.md](01_SYSTEM_OVERVIEW.md) | Gambaran umum sistem, latar belakang sekolah, visi produk, dan ruang lingkup modular. | Semua Peran |
| **02** | [02_REPOSITORY_STRUCTURE.md](02_REPOSITORY_STRUCTURE.md) | Dekomposisi struktur direktori, tanggung jawab folder, dan aturan kepemilikan file (*file ownership*). | Developer, AI Agent |
| **03** | [03_SYSTEM_ARCHITECTURE.md](03_SYSTEM_ARCHITECTURE.md) | Arsitektur Modular Monolith, integrasi Django Ninja dan Vite SPA, infrastruktur Redis dan Granian. | Architect, Lead Dev |
| **04** | [04_BUSINESS_PROCESS_WORKFLOW.md](04_BUSINESS_PROCESS_WORKFLOW.md) | Pemetaan rinci 6 domain proses bisnis sekolah beserta diagram flowchart aktivitas pengguna. | Analyst, Pengguna |
| **05** | [05_ROLE_AND_PERMISSION_MATRIX.md](05_ROLE_AND_PERMISSION_MATRIX.md) | Matriks hak akses 6 peran, penegakan deny-by-default, pembatasan tingkat objek, dan algoritma *multi-role union*. | Security, Developer |
| **06** | [06_USER_JOURNEY_AND_USER_GUIDE.md](06_USER_JOURNEY_AND_USER_GUIDE.md) | Perjalanan pengguna (*user journey*) dari login hingga selesai per peran, disertai panduan operasional. | End-User, Admin |
| **07** | [07_BACKEND_ARCHITECTURE.md](07_BACKEND_ARCHITECTURE.md) | Struktur backend modular, pola Service-Selector, penanganan error terpusat, dan integrasi Django Ninja. | Backend Dev, AI Agent |
| **08** | [08_BACKEND_REQUEST_LIFECYCLE.md](08_BACKEND_REQUEST_LIFECYCLE.md) | Penelusuran menyeluruh siklus permintaan HTTP dari ASGI server hingga serialisasi respon JSON. | Backend Dev, QA |
| **09** | [09_DATABASE_ARCHITECTURE.md](09_DATABASE_ARCHITECTURE.md) | Desain basis data relasional 18 tabel, relasi foreign key, indeks, constraint, dan ERD Mermaid. | Database Architect, Dev |
| **10** | [10_DATA_DICTIONARY.md](10_DATA_DICTIONARY.md) | Kamus data lengkap seluruh tabel dan tipe enumerasi, atribut kolom, batasan nilai, dan nullability. | Developer, Analyst |
| **11** | [11_API_CONTRACT_CATALOG.md](11_API_CONTRACT_CATALOG.md) | Katalog 55 endpoint API Django Ninja dan 49 operasi OpenAPI, schema request/response, dan query params. | Frontend, Backend |
| **12** | [12_FRONTEND_ARCHITECTURE.md](12_FRONTEND_ARCHITECTURE.md) | Fondasi arsitektur React, Vite, TypeScript, Atomic Design, Zustand state, dan Axios memory client. | Frontend Dev |
| **13** | [13_FRONTEND_PAGE_INVENTORY.md](13_FRONTEND_PAGE_INVENTORY.md) | Inventori 18 rute halaman aplikasi web, komponen pembuat, formulir, aksi pengguna, dan pengamanan rute. | Frontend Dev, QA |
| **14** | [14_FRONTEND_COMPONENT_INVENTORY.md](14_FRONTEND_COMPONENT_INVENTORY.md) | Inventori komponen Atomic Design (Atoms, Molecules, Organisms, Templates) dan properti penggunaannya. | Frontend Dev, UI/UX |
| **15** | [15_END_TO_END_SYSTEM_WORKFLOW.md](15_END_TO_END_SYSTEM_WORKFLOW.md) | Pelacakan alur data end-to-end melintasi UI, API client, router, service, ORM hingga basis data. | Architect, Integrator |
| **16** | [16_FEATURE_TRACEABILITY_MATRIX.md](16_FEATURE_TRACEABILITY_MATRIX.md) | Matriks keterlacakan 360 derajat antara kebutuhan bisnis, kontrak, kode frontend, kode backend, dan pengujian. | QA, Auditor, PM |
| **17** | [17_ENTITY_STATE_MACHINES.md](17_ENTITY_STATE_MACHINES.md) | Mesin status transisi permohonan persuratan, kasus kesiswaan, keaktifan tahun ajaran, dan diagram status. | Analyst, Backend Dev |
| **18** | [18_DASHBOARD_DATA_MAPPING.md](18_DASHBOARD_DATA_MAPPING.md) | Pemetaan widget dashboard untuk 6 peran, formula agregasi SQL/ORM, dan strategi caching Redis. | Fullstack Dev, Analyst |
| **19** | [19_AUTHENTICATION_AND_SECURITY.md](19_AUTHENTICATION_AND_SECURITY.md) | Audit keamanan sistem: Argon2, JWT token rotation, blacklist Redis fail-closed, rate limiting, dan privasi. | Security Engineer, Dev |
| **20** | [20_DEPENDENCY_AND_IMPACT_MAP.md](20_DEPENDENCY_AND_IMPACT_MAP.md) | Peta dependensi modul, analisis keterkaitan simbol (*blast radius*), dan mitigasi risiko regresi. | Lead Architect, AI Agent |
| **21** | [21_TESTING_AND_VERIFICATION.md](21_TESTING_AND_VERIFICATION.md) | Laporan eksekusi pengujian otomatis: 114 Pytest backend, 74 Vitest frontend, 7 Playwright E2E, 8 Gerbang Integrasi. | QA, Test Engineer |
| **22** | [22_CONTRACT_ALIGNMENT_AUDIT.md](22_CONTRACT_ALIGNMENT_AUDIT.md) | Audit keselarasan kontrak tiga arah (OpenAPI Contract vs Django Ninja Backend vs React Frontend Client). | Integration Lead |
| **23** | [23_KNOWN_GAPS_AND_RISKS.md](23_KNOWN_GAPS_AND_RISKS.md) | Temuan kesenjangan implementasi aktual, keterbatasan lingkungan, hutang teknis, dan mitigasinya. | Product Owner, Lead Dev |
| **24** | [24_DEVELOPER_ONBOARDING_GUIDE.md](24_DEVELOPER_ONBOARDING_GUIDE.md) | Panduan langkah demi langkah memulai lingkungan kerja lokal dari nol bagi developer manusia. | New Developer |
| **25** | [25_AI_AGENT_PROJECT_HANDOFF.md](25_AI_AGENT_PROJECT_HANDOFF.md) | Panduan khusus AI Coding Agent untuk memahami konteks, navigasi CodeGraph/Trail, dan aturan kerja aman. | AI Coding Agent |
| **26** | [26_DOCUMENTATION_MAINTENANCE.md](26_DOCUMENTATION_MAINTENANCE.md) | Protokol pemeliharaan dokumentasi, pemicu pembaruan, dan tata kelola Trail-Code learnings. | Documentation Lead |
| **27** | [27_FINAL_KNOWLEDGE_AUDIT_REPORT.md](27_FINAL_KNOWLEDGE_AUDIT_REPORT.md) | Laporan audit menyeluruh cakupan pengetahuan, statistik pembuktian, dan vonis kesiapan dokumentasi. | Master Auditor |

---

## 3. Matriks Alur Baca Berdasarkan Skenario Kerja

```mermaid
graph LR
    subgraph Skenario_Developer_Baru ["Pengembang Baru"]
        D_START[Mulai] --> D01_READ[01_SYSTEM_OVERVIEW]
        D01_READ --> D24_READ[24_DEVELOPER_ONBOARDING]
        D24_READ --> D03_READ[03_SYSTEM_ARCHITECTURE]
        D03_READ --> D08_READ[08_REQUEST_LIFECYCLE]
    end

    subgraph Skenario_AI_Agent ["AI Coding Agent"]
        A_START[Mulai] --> AG_READ[Root AGENTS.md]
        AG_READ --> A25_READ[25_AI_AGENT_HANDOFF]
        A25_READ --> A20_READ[20_DEPENDENCY_AND_IMPACT]
        A20_READ --> A16_READ[16_FEATURE_TRACEABILITY]
    end

    subgraph Skenario_QA_Auditor ["QA & Security Auditor"]
        Q_START[Mulai] --> Q19_READ[19_AUTH_AND_SECURITY]
        Q19_READ --> Q22_READ[22_CONTRACT_ALIGNMENT]
        Q22_READ --> Q21_READ[21_TESTING_VERIFICATION]
        Q21_READ --> Q27_READ[27_FINAL_AUDIT_REPORT]
    end
```

---

## 4. Referensi Silang ke Dokumen Desain & Perencanaan Awal

Basis pengetahuan ini melengkapi dan menyempurnakan dokumen spesifikasi awal yang tersimpan pada direktori [docs/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/docs/):
- **[PRD.md](../PRD.md):** Product Requirements Document awal.
- **[TRD.md](../TRD.md):** Technical Requirements Document awal.
- **[BSD.md](../BSD.md):** Backend Specification Document awal.
- **[DBD.md](../DBD.md):** Database Design Document awal.
- **[AFD.md](../AFD.md):** Application Flow Document awal.
- **[UID.md](../UID.md):** UI Design Document awal.
- **[RBAC_MATRIX.md](../RBAC_MATRIX.md):** Master RBAC Matrix awal.
- **[DECISION_LOG.md](../DECISION_LOG.md):** Catatan log keputusan arsitektural.
- **[TECHNICAL_GUIDE.md](../guide/TECHNICAL_GUIDE.md):** Panduan teknis pengoperasian server lokal.
- **[USER_GUIDE.md](../guide/USER_GUIDE.md):** Panduan pengguna operasional sekolah.
