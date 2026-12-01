# M0 — PREFLIGHT, BACKUP DAN TOOL VERIFICATION REPORT

**Tanggal Pemeriksaan:** 1 Desember 2026  
**Workspace:** `D:\Kuliah\joki\radit\PROJEK istri bg givo`  
**Git HEAD:** `37486793db329e2e59842e7ccc8a68df5b696ede` (`main...origin/main`)

---

## 1. Inventarisasi Dokumen & Aset Awal

| Artefak | Lokasi | Status | Keterangan |
|---|---|---|---|
| Proposal Baseline | `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISED.docx` | Tersedia (Di-backup) | 100.679 bytes, SHA-256: `d65deae9983e43449092de7cb8d8e43362da1aa631eb9a414b8b51597d7b2477` |
| Proposal Revisi Sebelumnya | `docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.docx` | Tersedia (Di-backup) | 8.109.332 bytes, SHA-256: `2db0c2d4d89f40055c931af69ec1be2eb5f0711caceee6aebefc22efd6c85667` |
| Buku Pedoman UNILAK 2025 | `docs/tesis/BUKU PANDUAN PENULISAN TESIS SEKOLAH PASCASARJANA UNIVERSITAS LANCANG KUNING - EDISI REVISI 2025_28 AGUSTUS.md` | Tersedia | Acuan resmi format & sistematika |
| Dokumentasi System Knowledge | `docs/system-knowledge/` | Tersedia (28 berkas) | `00_DOCUMENTATION_INDEX.md` s.d. `27_FINAL_KNOWLEDGE_AUDIT_REPORT.md` |
| Instrumen Penelitian | `docs/tesis/instruments/` | Tersedia (11 berkas) | `lampiran_01` s.d. `lampiran_11` (Markdown) |
| Diagram Sebelumnya | `docs/tesis/assets/diagrams/` & `assets/figures/` | Tersedia (18 PNG) | Perlu audit ulang & penyimpanan sumber ke `diagrams/source/` & `diagrams/rendered/` |
| Direktori Jurnal Ilmiah | `docs/tesis/jurnal/` | Kosong (0 berkas) | Belum ada PDF, metadata, maupun matriks bukti literatur |
| Logo Resmi UNILAK | *(Belum ditemukan di workspace)* | **MISSING** | Akan dicari dari sumber resmi UNILAK atau ditandai sebagai blocker administratif |
| Identitas Mahasiswa & SK | *(Placeholder `[NAMA MAHASISWA]`, `[NIM]`)* | **PENDING** | Belum tersedia di repositori |

---

## 2. Pengukuran Struktural Dokumen DOCX

| Metrik | `PROPOSAL_..._REVISED.docx` (Baseline) | `PROPOSAL_..._REVISI_FINAL.docx` (Sebelumnya) |
|---|---|---|
| Ukuran Berkas | 100.679 bytes | 8.109.332 bytes |
| Jumlah Paragraf | 1.419 | 1.730 |
| Jumlah Tabel | 10 | 15 |
| Jumlah Gambar (`word/media/`) | 0 | 17 |
| Jumlah Section (`w:sectPr`) | 4 | 1 |
| Jumlah Field (`w:instrText` / `w:fldChar`) | 26 / 56 | 1 / 3 (hanya 1 TOC field) |
| `customXml` Bibliography | Tidak ada (`[]`) | Ada (`customXml/item1.xml`) namun **0 `CITATION` fields** di body |
| Placeholder / Bracket (`[...`) | 52 baris | Masih menggunakan sitasi teks statis, bukan native Word `CITATION` |

**Temuan Kritis M0:**
1. `PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.docx` sebelumnya **tidak** menggunakan native Word `CITATION` / `BIBLIOGRAPHY` fields (`w:instrText` hanya berisi 1 `TOC`), kehilangan pemisahan `section` (hanya 1 `sectPr`), serta mengubah judul dari 19 kata menjadi 15 kata secara sepihak.
2. Folder `docs/tesis/jurnal/` masih kosong (0 PDF), sehingga klaim verifikasi 43 referensi pada audit sebelumnya belum memiliki bukti PDF dan matriks halaman pendukung.

---

## 3. Verifikasi Perkakas & Lingkungan

| Tool / Komponen | Status | Detail |
|---|---|---|
| Microsoft Word Desktop & COM (`win32com.client`) | **READY** | Microsoft Word `16.0` (Build `16.0.20625`), ekspor PDF via Word COM tersedia |
| Python Environment (`backend\.venv`) | **READY** | `lxml`, `PIL`, `pypdf`, `requests`, `httpx`, `win32com.client` aktif |
| `paper-search` CLI (`0.1.4`) | **READY** | Terpasang di `backend\.venv\Scripts\paper-search.exe`, Crossref/arXiv/OpenAlex/Semantic Scholar aktif |
| Playwright Chromium (`1.65.1`) | **READY** | Tersedia di `frontend/node_modules/playwright` untuk rendering diagram HTML/SVG -> PNG 300 DPI |
| CodeGraph MCP | **READY** | Terhubung dan aktif di sesi ini |
| Trail MCP | **READY** | Terhubung (`192 files, 700 symbols, 2311 edges`) |
| `python-docx` / `matplotlib` / `graphviz` / `soffice` | **NOT INSTALLED** | Tidak diperlukan karena manipulasi DOCX menggunakan OpenXML (`lxml` + `zipfile`) + Word COM Automation (`win32com.client`), dan diagram menggunakan SVG + Playwright Chromium |

---

## 4. Backup & Struktur Direktori

Backup aman telah dibuat tanpa menyentuh file asli:
- `docs/tesis/backup/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISED.docx`
- `docs/tesis/backup/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.docx`

Direktori kerja M0–M15 telah disiapkan:
`final/`, `backup/`, `jurnal/{papers,metadata,notes,rejected,exports}/`, `diagrams/{source,rendered}/`, `audit/`, `scripts/`.
