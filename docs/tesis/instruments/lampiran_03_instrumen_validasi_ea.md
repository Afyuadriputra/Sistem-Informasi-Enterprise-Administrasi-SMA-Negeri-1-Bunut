# LAMPIRAN 3 — INSTRUMEN VALIDASI AHLI ENTERPRISE ARCHITECTURE

Instrumen ini digunakan oleh validator ahli Enterprise Architecture dan Rekayasa Perangkat Lunak untuk menilai kelayakan ilmiah dan keselarasan teknis cetak biru arsitektur enterprise empat domain.

### Tabel L3.1 Lembar Penilaian Validasi Ahli Arsitektur Enterprise (Skala 1 - 4)

| No. | Domain Arsitektur & Indikator Penilaian | Skor Ahli 1 (1-4) | Skor Ahli 2 (1-4) | Komentar / Saran Perbaikan |
| --- | --- | --- | --- | --- |
| I | ARSITEKTUR BISNIS (BUSINESS ARCHITECTURE) |  |  |  |
| 1.1 | Kejelasan pemetaan peran dan wewenang pemangku kepentingan (Stakeholder Map) | [ ] | [ ] |  |
| 1.2 | Kesesuaian pemodelan use case sistem terhadap 7 modul layanan administratif sekolah | [ ] | [ ] |  |
| 1.3 | Ketepatan notasi BPMN 2.0 To-Be pada proses presensi massal, kesiswaan, dan persuratan | [ ] | [ ] |  |
| 1.4 | Kemampuan proses bisnis To-Be dalam mengeliminasi redundansi dan bottleneck kerja | [ ] | [ ] |  |
| II | ARSITEKTUR DATA (DATA ARCHITECTURE) |  |  |  |
| 2.1 | Kelengkapan dan ketepatan relasi entitas pada skema basis data 18 tabel domain | [ ] | [ ] |  |
| 2.2 | Kepatuhan struktur tabel terhadap kaidah normalisasi Bentuk Ketiga (3NF) | [ ] | [ ] |  |
| 2.3 | Penerapan prinsip Single Source of Truth dalam mengintegrasikan master data siswa/guru | [ ] | [ ] |  |
| 2.4 | Keandalan mekanisme penegakan integritas referensial dan kontrol konkurensi optimistik | [ ] | [ ] |  |
| III | ARSITEKTUR APLIKASI (APPLICATION ARCHITECTURE) |  |  |  |
| 3.1 | Ketepatan pemilihan pola arsitektur Modular Monolith untuk batas domain modul | [ ] | [ ] |  |
| 3.2 | Kelayakan perancangan 49 endpoint REST API Django Ninja berbasis kontrak OpenAPI | [ ] | [ ] |  |
| 3.3 | Penerapan metodologi Atomic Design pada 18 screen groups antarmuka React TypeScript | [ ] | [ ] |  |
| 3.4 | Efektivitas manajemen state dan caching client-side menggunakan TanStack Query | [ ] | [ ] |  |
| IV | ARSITEKTUR TEKNOLOGI (TECHNOLOGY ARCHITECTURE) |  |  |  |
| 4.1 | Kesesuaian runtime server Granian ASGI dan Python 3.12 terhadap beban transaksi | [ ] | [ ] |  |
| 4.2 | Ketepatan pemilihan DBMS PostgreSQL 17 dengan jaminan transaksi ACID | [ ] | [ ] |  |
| 4.3 | Keandalan Redis 7 dalam manajemen token revocation dan kebijakan Fail-Closed | [ ] | [ ] |  |
| 4.4 | Keamanan penyimpanan berkas privat dan perlindungan terhadap akses tidak sah | [ ] | [ ] |  |

