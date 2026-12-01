# DIAGRAM TRACEABILITY MATRIX

**Repository Commit:** `37486793db329e2e59842e7ccc8a68df5b696ede`  
**Total Diagram Terverifikasi:** 18 diagram

| ID | Judul Diagram | Jenis | Bab Penempatan | File Sumber | Bukti Implementasi | Commit | Status Verifikasi | Status Sifat |
|---|---|---|---|---|---|---|---|---|
| `D-01` | Kerangka Berpikir Penelitian | Conceptual Framework | BAB II (2.3) | `source/diagram_01_kerangka_pemikiran.mmd` | `BAB I-III & Peffers (2007) + TOGAF` | `37486793` | `VERIFIED (3600x2400)` | `TO-BE / Research Design` |
| `D-02` | Integrasi Metodologi DSRM dan TOGAF ADM | Methodology Mapping | BAB III (3.1) | `source/diagram_02_dsrm_togaf_adm.mmd` | `Peffers (2007) & The Open Group (2018)` | `37486793` | `VERIFIED (3300x2400)` | `TO-BE / Methodology` |
| `D-03` | Model Konseptual Sistem Informasi Enterprise Sekolah | Conceptual Model | BAB II (2.3) | `source/diagram_03_model_konseptual.mmd` | `docs/system-knowledge/01_SYSTEM_OVERVIEW.md` | `37486793` | `VERIFIED (3300x2400)` | `IMPLEMENTED` |
| `D-04` | Arsitektur Enterprise Empat Domain TOGAF | Enterprise Architecture | BAB III (3.1) | `source/diagram_04_ea_empat_domain.mmd` | `TOGAF ADM Fase B, C, D & backend/frontend` | `37486793` | `VERIFIED (3300x2550)` | `TO-BE / IMPLEMENTED` |
| `D-05` | Flowchart Tahapan Penelitian DSRM | Research Flowchart | BAB III (3.1) | `source/diagram_05_flowchart_dsrm.mmd` | `Metodologi DSRM & Instrumen Evaluasi` | `37486793` | `VERIFIED (3000x2550)` | `TO-BE / Research Plan` |
| `D-06` | Peta Pemangku Kepentingan (Stakeholder Map) | Stakeholder Diagram | BAB III (3.2) | `source/diagram_06_stakeholder_map.mmd` | `docs/system-knowledge/05_ROLE_AND_PERMISSION_MATRIX.md` | `37486793` | `VERIFIED (3000x2400)` | `IMPLEMENTED` |
| `D-07` | Use Case Diagram Sistem Informasi Enterprise | UML Use Case | BAB III (3.1) | `source/diagram_07_use_case_sistem.mmd` | `contracts/openapi.v1.yaml (49 endpoints)` | `37486793` | `VERIFIED (3300x2550)` | `IMPLEMENTED` |
| `D-08` | BPMN TO-BE Proses Presensi Harian | BPMN 2.0 | BAB III (3.1) | `source/diagram_08_bpmn_tobe_absensi.mmd` | `backend/apps/attendance/services.py` | `37486793` | `VERIFIED (3300x2400)` | `IMPLEMENTED` |
| `D-09` | BPMN TO-BE Penanganan Kasus Kesiswaan & BK | BPMN 2.0 | BAB III (3.1) | `source/diagram_09_bpmn_tobe_kesiswaan.mmd` | `backend/apps/student_affairs/services.py` | `37486793` | `VERIFIED (3300x2400)` | `IMPLEMENTED` |
| `D-10` | BPMN TO-BE Pelayanan Persuratan & Disposisi | BPMN 2.0 | BAB III (3.1) | `source/diagram_10_bpmn_tobe_persuratan.mmd` | `backend/apps/administration/services.py` | `37486793` | `VERIFIED (3300x2400)` | `IMPLEMENTED` |
| `D-11` | Alur Kerja Pelaporan Terpadu & Audit | Workflow Diagram | BAB III (3.1) | `source/diagram_11_workflow_pelaporan.mmd` | `backend/apps/reports/services.py` | `37486793` | `VERIFIED (3300x2400)` | `IMPLEMENTED` |
| `D-12` | Entity Relationship Diagram (18 Tabel 3NF) | Database ERD | BAB III (3.1) | `source/diagram_12_erd_aktual.mmd` | `contracts/database.dbml` | `37486793` | `VERIFIED (3600x2700)` | `IMPLEMENTED` |
| `D-13` | Diagram Komponen Arsitektur Aplikasi Modular Monolith | Component Diagram | BAB III (3.1) | `source/diagram_13_arsitektur_aplikasi.mmd` | `backend/apps/ & frontend/src/` | `37486793` | `VERIFIED (3300x2550)` | `IMPLEMENTED` |
| `D-14` | Arsitektur Frontend-Backend & Keamanan JWT/RBAC | Architecture Diagram | BAB III (3.1) | `source/diagram_14_arsitektur_fe_be.mmd` | `backend/apps/core/security.py & frontend/src/lib/api-client.ts` | `37486793` | `VERIFIED (3300x2550)` | `IMPLEMENTED` |
| `D-15` | Arsitektur Teknologi & Deployment Infrastruktur | Deployment Diagram | BAB III (3.1) | `source/diagram_15_arsitektur_teknologi.mmd` | `scripts/start-local.ps1 & backend/config/settings.py` | `37486793` | `VERIFIED (3300x2550)` | `IMPLEMENTED` |
| `D-16` | Sequence Diagram Alur Persuratan & Disposisi Lintas Peran | UML Sequence | BAB III (3.1) | `source/diagram_16_sequence_diagram.mmd` | `backend/apps/administration/api.py` | `37486793` | `VERIFIED (3300x2550)` | `IMPLEMENTED` |
| `D-17` | Peta Integrasi Data Lintas Modul | Data Flow Diagram | BAB II (2.3) / BAB III | `source/diagram_17_integrasi_data_lintas_modul.mmd` | `contracts/database.dbml & services.py` | `37486793` | `VERIFIED (3300x2550)` | `IMPLEMENTED` |
| `D-18` | Desain Evaluasi Artefak DSRM Multi-Dimensi | Evaluation Framework | BAB III (3.4) | `source/diagram_18_desain_evaluasi.mmd` | `docs/tesis/instruments/` | `37486793` | `VERIFIED (3300x2550)` | `TO-BE / Evaluation Plan` |