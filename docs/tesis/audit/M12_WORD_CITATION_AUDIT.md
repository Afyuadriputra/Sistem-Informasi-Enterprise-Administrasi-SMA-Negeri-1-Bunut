# M12 — WORD CITATION & BIBLIOGRAPHY AUDIT

**Hasil Pengujian Word COM Acceptance Test (`verify_final_proposal.py`):**
- **Current List (`doc.Bibliography.Sources`):** 34 sumber terverifikasi dimuat langsung ke dokumen (`customXml/item1.xml`).
- **Native `CITATION` Fields:** 87 field `CITATION` di teks & tabel (34 tag unik).
- **Orphan Citations:** 0
- **Uncited Sources in Current List:** 0
- **Native `BIBLIOGRAPHY` Field:** 1 field aktif (6.985 karakter output APA).
- **Dynamic Update Test (pada salinan uji):** Penambahan sumber uji sementara + `Fields.Update()` berhasil memunculkan sumber baru pada `BIBLIOGRAPHY` (`True`), kemudian salinan uji dihapus.
- **Catatan APA 7:** Word Desktop 16.0 menggunakan stylesheet bawaan APA (`\APASixthEditionOfficeOnline.xsl` / APA); metadata DOI dan URL telah lengkap pada setiap entri `Word_Sources.xml`.
