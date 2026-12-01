# -*- coding: utf-8 -*-
"""
Microsoft Word Document Engineering Builder (M6-M14)
Menghasilkan PROPOSAL_TESIS_SIE_SMAN1_BUNUT_FINAL.docx & .pdf
menggunakan Microsoft Word COM Automation dengan:
- Native Word CITATION fields & Document-level Bibliography Sources (Word_Sources.xml)
- Native Word BIBLIOGRAPHY field
- Native Word TOC, Table of Tables, Table of Figures, dan Caption SEQ
- Native Word OMML Equations
- True Section Breaks (Tanpa Nomor -> Romawi Kecil -> Arab dengan Different First Page)
- Format Tabel 3 Garis Horizontal Tanpa Garis Vertikal (UNILAK 2025)
"""

import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
import win32com.client

sys.path.insert(0, str(Path(__file__).parent))
import thesis_content_data as content

ROOT = Path(r"D:\Kuliah\joki\radit\PROJEK istri bg givo")
TESIS_DIR = ROOT / "docs" / "tesis"
FINAL_DIR = TESIS_DIR / "final"
FINAL_DIR.mkdir(parents=True, exist_ok=True)

OUT_DOCX = FINAL_DIR / "PROPOSAL_TESIS_SIE_SMAN1_BUNUT_FINAL.docx"
OUT_PDF = FINAL_DIR / "PROPOSAL_TESIS_SIE_SMAN1_BUNUT_FINAL.pdf"
LOGO_PATH = TESIS_DIR / "assets" / "logo_unilak.png"
DIAGRAM_DIR = TESIS_DIR / "diagrams" / "rendered"
SOURCES_XML = TESIS_DIR / "jurnal" / "exports" / "Word_Sources.xml"
INSTRUMENTS_DIR = TESIS_DIR / "instruments"

# Word constants
wdPaperA4 = 7
wdAlignParagraphLeft = 0
wdAlignParagraphCenter = 1
wdAlignParagraphRight = 2
wdAlignParagraphJustify = 3
wdCollapseEnd = 0
wdSectionBreakNextPage = 2
wdPageBreak = 7
wdHeaderFooterPrimary = 1
wdHeaderFooterFirstPage = 2
wdPageNumberStyleArabic = 0
wdPageNumberStyleLowercaseRoman = 2
wdLineStyleNone = 0
wdLineStyleSingle = 1
wdLineWidth050pt = 4
wdLineWidth150pt = 12
wdBorderTop = -1
wdBorderLeft = -2
wdBorderBottom = -3
wdBorderRight = -4
wdBorderHorizontal = -5
wdBorderVertical = -6
wdExportFormatPDF = 17
wdStyleHeading1 = -2
wdStyleHeading2 = -3
wdStyleHeading3 = -4
wdStyleNormal = -1
wdStyleCaption = -35


def cm(val):
    return val * 28.3464567


def collect_used_tags():
    tags = set()
    pattern = re.compile(r"\[\[(?:N?CITE):([A-Za-z0-9_]+)\]\]")
    for block in content.BAB_I + content.BAB_II + content.BAB_III:
        if block[0] == "P":
            tags.update(pattern.findall(block[1]))
    for row in content.SOTA_ROWS:
        for cell in row:
            tags.update(pattern.findall(cell))
    return tags


def load_sources_into_doc(doc, used_tags):
    tree = ET.parse(str(SOURCES_XML))
    root = tree.getroot()
    ns = {"b": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"}
    added = 0
    for src in root.findall("b:Source", ns):
        tag_el = src.find("b:Tag", ns)
        if tag_el is not None and tag_el.text in used_tags:
            try:
                doc.Bibliography.Sources.Add(ET.tostring(src, encoding="unicode"))
                added += 1
            except Exception as e:
                print(f"Warning adding source {tag_el.text}: {e}")
    print(f"Loaded {added} cited sources into Document Bibliography.Sources (Current List).")


def append_para(doc, text="", style=wdStyleNormal, align=wdAlignParagraphJustify,
                bold=False, italic=False, size=12, space_before=0, space_after=0,
                line_spacing=1.5, first_line_cm=1.25):
    rng = doc.Content
    rng.Collapse(wdCollapseEnd)
    if rng.Start > 0:
        rng.InsertParagraphAfter()
        rng.Collapse(wdCollapseEnd)
    if style is not None:
        rng.Style = doc.Styles(style)
    rng.Font.Name = "Times New Roman"
    rng.Font.Size = size
    rng.Font.Bold = bold
    rng.Font.Italic = italic
    rng.ParagraphFormat.Alignment = align
    rng.ParagraphFormat.SpaceBefore = space_before
    rng.ParagraphFormat.SpaceAfter = space_after
    if line_spacing == 1.0:
        rng.ParagraphFormat.LineSpacingRule = 0  # wdLineSpaceSingle
    elif line_spacing == 1.5:
        rng.ParagraphFormat.LineSpacingRule = 1  # wdLineSpace1pt5
    elif line_spacing == 2.0:
        rng.ParagraphFormat.LineSpacingRule = 2  # wdLineSpaceDouble
    rng.ParagraphFormat.FirstLineIndent = cm(first_line_cm)

    if text:
        insert_text_with_citations(doc, rng, text, size=size, italic=italic, bold=bold)
    return rng


def insert_text_with_citations(doc, rng, text, size=12, italic=False, bold=False):
    pattern = re.compile(r"(\[\[(?:N?CITE):[A-Za-z0-9_]+\]\])")
    parts = pattern.split(text)
    for part in parts:
        if not part:
            continue
        m = re.match(r"^\[\[(N?CITE):([A-Za-z0-9_]+)\]\]$", part)
        if m:
            ctype, tag = m.group(1), m.group(2)
            r = doc.Content
            r.Collapse(wdCollapseEnd)
            switch = r"\n \l 1033" if ctype == "NCITE" else r"\l 1033"
            doc.Fields.Add(r, -1, f"CITATION {tag} {switch}", True)
        else:
            r = doc.Content
            r.Collapse(wdCollapseEnd)
            r.InsertAfter(part)
            r.Font.Name = "Times New Roman"
            r.Font.Size = size
            r.Font.Italic = italic
            r.Font.Bold = bold


def insert_equation(doc, eq_text):
    rng = append_para(doc, "", style=wdStyleNormal, align=wdAlignParagraphCenter,
                      space_before=6, space_after=6, line_spacing=1.5, first_line_cm=0)
    r = doc.Content
    r.Collapse(wdCollapseEnd)
    r.InsertAfter(eq_text)
    r.Font.Name = "Cambria Math"
    r.Font.Size = 11
    doc.OMaths.Add(r)
    doc.OMaths(doc.OMaths.Count).BuildUp()


def add_three_line_table(doc, headers, rows, col_widths_cm=None, font_size=9.5):
    r = doc.Content
    r.Collapse(wdCollapseEnd)
    r.InsertParagraphAfter()
    r.Collapse(wdCollapseEnd)

    nrows = 1 + len(rows)
    ncols = len(headers)
    tbl = doc.Tables.Add(r, nrows, ncols)
    tbl.AllowAutoFit = False
    tbl.Range.Font.Name = "Times New Roman"
    tbl.Range.Font.Size = font_size
    tbl.Range.ParagraphFormat.LineSpacingRule = 0  # single
    tbl.Range.ParagraphFormat.SpaceBefore = 2
    tbl.Range.ParagraphFormat.SpaceAfter = 2
    tbl.Range.ParagraphFormat.FirstLineIndent = 0

    if col_widths_cm:
        for c_idx, w in enumerate(col_widths_cm, 1):
            tbl.Columns(c_idx).Width = cm(w)

    # Borders: 3 horizontal lines only, NO vertical borders
    for b_id in [wdBorderLeft, wdBorderRight, wdBorderVertical, wdBorderHorizontal]:
        tbl.Borders(b_id).LineStyle = wdLineStyleNone
    tbl.Borders(wdBorderTop).LineStyle = wdLineStyleSingle
    tbl.Borders(wdBorderTop).LineWidth = wdLineWidth150pt
    tbl.Borders(wdBorderBottom).LineStyle = wdLineStyleSingle
    tbl.Borders(wdBorderBottom).LineWidth = wdLineWidth150pt

    # Populate header
    hdr_row = tbl.Rows(1)
    hdr_row.HeadingFormat = True
    hdr_row.AllowBreakAcrossPages = False
    hdr_row.Borders(wdBorderBottom).LineStyle = wdLineStyleSingle
    hdr_row.Borders(wdBorderBottom).LineWidth = wdLineWidth050pt
    for c_idx, htext in enumerate(headers, 1):
        cell = hdr_row.Cells(c_idx)
        cell.Range.Text = htext
        cell.Range.Font.Bold = True
        cell.Range.ParagraphFormat.Alignment = wdAlignParagraphCenter

    # Populate rows
    for r_idx, row_data in enumerate(rows, 2):
        trow = tbl.Rows(r_idx)
        trow.AllowBreakAcrossPages = False
        for c_idx, val in enumerate(row_data, 1):
            cell = trow.Cells(c_idx)
            cell.Range.Text = ""
            # Handle citations inside table cells!
            pattern = re.compile(r"(\[\[(?:N?CITE):[A-Za-z0-9_]+\]\])")
            parts = pattern.split(str(val))
            for part in parts:
                if not part:
                    continue
                m = re.match(r"^\[\[(N?CITE):([A-Za-z0-9_]+)\]\]$", part)
                if m:
                    cr = cell.Range
                    cr.Collapse(wdCollapseEnd)
                    # Move back before end-of-cell marker
                    cr.MoveEnd(1, -1)
                    doc.Fields.Add(cr, -1, f"CITATION {m.group(2)} \\l 1033", True)
                else:
                    cr = cell.Range
                    cr.Collapse(wdCollapseEnd)
                    cr.MoveEnd(1, -1)
                    cr.InsertAfter(part)
            cell.Range.ParagraphFormat.Alignment = wdAlignParagraphLeft
            cell.Range.Font.Name = "Times New Roman"
            cell.Range.Font.Size = font_size

    # Advance cursor after table
    after_r = doc.Content
    after_r.Collapse(wdCollapseEnd)
    after_r.InsertParagraphAfter()


def insert_figure(doc, filename, caption_text, max_width_cm=13.5):
    img_path = DIAGRAM_DIR / filename
    if not img_path.exists():
        append_para(doc, f"[MISSING DIAGRAM: {filename}]", align=wdAlignParagraphCenter, first_line_cm=0)
        return
    rng = append_para(doc, "", align=wdAlignParagraphCenter, space_before=6, space_after=4, line_spacing=1.0, first_line_cm=0)
    r = doc.Content
    r.Collapse(wdCollapseEnd)
    shp = doc.InlineShapes.AddPicture(str(img_path), False, True, r)
    shp.LockAspectRatio = True
    if shp.Width > cm(max_width_cm):
        shp.Width = cm(max_width_cm)

    # Caption below using native Word SEQ Gambar field
    append_para(doc, "", style=wdStyleCaption, align=wdAlignParagraphCenter,
                bold=True, size=10, space_before=2, space_after=8, line_spacing=1.0, first_line_cm=0)
    rc = doc.Content
    rc.Collapse(wdCollapseEnd)
    rc.InsertAfter("Gambar ")
    rc.Collapse(wdCollapseEnd)
    doc.Fields.Add(rc, -1, "SEQ Gambar \\* ARABIC", True)
    rc2 = doc.Content
    rc2.Collapse(wdCollapseEnd)
    clean_cap = re.sub(r"^Gambar\s+\d+(?:\.\d+)?\s*", "", caption_text)
    rc2.InsertAfter(f" {clean_cap}")
    rc2.Font.Name = "Times New Roman"
    rc2.Font.Size = 10
    rc2.Font.Bold = True


def add_section_break(doc):
    r = doc.Content
    r.Collapse(wdCollapseEnd)
    r.InsertBreak(wdSectionBreakNextPage)


def configure_section_page_numbers(sec, style=wdPageNumberStyleArabic, restart=False, start_num=1,
                                   diff_first_page=False, show_numbers=True):
    ps = sec.PageSetup
    ps.PaperSize = wdPaperA4
    ps.LeftMargin = cm(4.0)
    ps.TopMargin = cm(3.0)
    ps.RightMargin = cm(3.0)
    ps.BottomMargin = cm(3.0)
    ps.DifferentFirstPageHeaderFooter = diff_first_page

    for hf_type in [wdHeaderFooterPrimary, wdHeaderFooterFirstPage]:
        hdr = sec.Headers(hf_type)
        hdr.LinkToPrevious = False
        hdr.Range.Text = ""
        ftr = sec.Footers(hf_type)
        ftr.LinkToPrevious = False
        ftr.Range.Text = ""

    if not show_numbers:
        return

    ftr1 = sec.Footers(wdHeaderFooterPrimary)
    ftr1.PageNumbers.NumberStyle = style
    ftr1.PageNumbers.RestartNumberingAtSection = restart
    if restart:
        ftr1.PageNumbers.StartingNumber = start_num

    if diff_first_page:
        # Page 1 of chapter: centered bottom footer
        ftr_first = sec.Footers(wdHeaderFooterFirstPage)
        r_ff = ftr_first.Range
        r_ff.ParagraphFormat.Alignment = wdAlignParagraphCenter
        r_ff.Font.Name = "Times New Roman"
        r_ff.Font.Size = 11
        ftr_first.Range.Fields.Add(r_ff, -1, "PAGE", True)
        # Subsequent pages: top-right header
        hdr_prim = sec.Headers(wdHeaderFooterPrimary)
        r_hp = hdr_prim.Range
        r_hp.ParagraphFormat.Alignment = wdAlignParagraphRight
        r_hp.Font.Name = "Times New Roman"
        r_hp.Font.Size = 11
        hdr_prim.Range.Fields.Add(r_hp, -1, "PAGE", True)
    else:
        # Centered bottom footer on all pages (Front matter)
        r_fp = ftr1.Range
        r_fp.ParagraphFormat.Alignment = wdAlignParagraphCenter
        r_fp.Font.Name = "Times New Roman"
        r_fp.Font.Size = 11
        ftr1.Range.Fields.Add(r_fp, -1, "PAGE", True)


def render_chapter_blocks(doc, blocks):
    for item in blocks:
        kind = item[0]
        if kind == "H2":
            append_para(doc, item[1], style=wdStyleHeading2, align=wdAlignParagraphLeft,
                        bold=True, size=12, space_before=12, space_after=4, line_spacing=1.5, first_line_cm=0)
        elif kind == "H3":
            append_para(doc, item[1], style=wdStyleHeading3, align=wdAlignParagraphLeft,
                        bold=True, size=12, space_before=8, space_after=2, line_spacing=1.5, first_line_cm=0)
        elif kind == "P":
            append_para(doc, item[1], style=wdStyleNormal, align=wdAlignParagraphJustify,
                        size=12, space_before=0, space_after=6, line_spacing=1.5, first_line_cm=1.25)
        elif kind == "EQ":
            insert_equation(doc, item[1])
        elif kind == "FIGURE":
            insert_figure(doc, item[1], item[2])
        elif kind == "CAPTION_TABLE":
            append_para(doc, "", style=wdStyleCaption, align=wdAlignParagraphCenter,
                        bold=True, size=10, space_before=8, space_after=3, line_spacing=1.0, first_line_cm=0)
            rt = doc.Content
            rt.Collapse(wdCollapseEnd)
            rt.InsertAfter("Tabel ")
            rt.Collapse(wdCollapseEnd)
            doc.Fields.Add(rt, -1, "SEQ Tabel \\* ARABIC", True)
            rt2 = doc.Content
            rt2.Collapse(wdCollapseEnd)
            clean_tcap = re.sub(r"^Tabel\s+\d+(?:\.\d+)?\s*", "", item[1])
            rt2.InsertAfter(f" {clean_tcap}")
            rt2.Font.Name = "Times New Roman"
            rt2.Font.Size = 10
            rt2.Font.Bold = True
        elif kind == "TABLE_SOTA":
            headers = ["Peneliti (Tahun)", "Objek", "Metode", "Artefak", "Integrasi", "Evaluasi", "Temuan / Keterbatasan"]
            add_three_line_table(doc, headers, content.SOTA_ROWS, col_widths_cm=[2.2, 1.8, 1.8, 2.0, 1.8, 1.9, 2.5], font_size=8.5)
        elif kind == "TABLE_JADWAL":
            headers = ["No", "Kegiatan Penelitian", "Bln 1", "Bln 2", "Bln 3", "Bln 4", "Bln 5", "Bln 6"]
            add_three_line_table(doc, headers, content.JADWAL_ROWS, col_widths_cm=[1.0, 7.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0], font_size=9.5)
        elif kind == "TABLE_TRACEABILITY":
            headers = ["Rumusan Masalah", "Metode & Pendekatan", "Instrumen", "Target Luaran"]
            add_three_line_table(doc, headers, content.TRACEABILITY_ROWS, col_widths_cm=[3.2, 3.5, 3.5, 3.8], font_size=9.5)


def build_document():
    used_tags = collect_used_tags()
    print(f"Unique citation tags referenced in text/tables: {len(used_tags)}")

    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    doc = word.Documents.Add()

    try:
        # Configure base styles
        for s_name, f_size, is_bold in [(wdStyleNormal, 12, False), (wdStyleHeading1, 14, True),
                                        (wdStyleHeading2, 12, True), (wdStyleHeading3, 12, True), (wdStyleCaption, 10, True)]:
            st = doc.Styles(s_name)
            st.Font.Name = "Times New Roman"
            st.Font.Size = f_size
            st.Font.Bold = is_bold

        # Load verified sources into Document Bibliography
        load_sources_into_doc(doc, used_tags)

        # =====================================================================
        # SECTION 1: SAMPUL DEPAN & SAMPUL DALAM (No Page Number)
        # =====================================================================
        append_para(doc, "PROPOSAL TESIS", align=wdAlignParagraphCenter, bold=True, size=14, space_after=18, first_line_cm=0)
        append_para(doc, content.TITLE_UPPER, align=wdAlignParagraphCenter, bold=True, size=14, space_after=24, line_spacing=1.5, first_line_cm=0)

        if LOGO_PATH.exists():
            r_logo = append_para(doc, "", align=wdAlignParagraphCenter, space_before=12, space_after=24, line_spacing=1.0, first_line_cm=0)
            rl = doc.Content
            rl.Collapse(wdCollapseEnd)
            lshp = doc.InlineShapes.AddPicture(str(LOGO_PATH), False, True, rl)
            lshp.LockAspectRatio = True
            lshp.Width = cm(4.0)

        append_para(doc, "Disusun oleh:", align=wdAlignParagraphCenter, size=12, space_before=12, space_after=4, first_line_cm=0)
        append_para(doc, "[NAMA MAHASISWA]\nNIM: [NIM]", align=wdAlignParagraphCenter, bold=True, size=12, space_after=24, first_line_cm=0)
        append_para(doc,
                    "PROGRAM STUDI MAGISTER ILMU KOMPUTER\n"
                    "KONSENTRASI SISTEM INFORMASI ENTERPRISE\n"
                    "SEKOLAH PASCASARJANA\n"
                    "UNIVERSITAS LANCANG KUNING\n"
                    "PEKANBARU\n2026",
                    align=wdAlignParagraphCenter, bold=True, size=12, space_before=12, line_spacing=1.5, first_line_cm=0)

        # =====================================================================
        # SECTION 2: HALAMAN AWAL (Roman i, ii, iii...)
        # =====================================================================
        add_section_break(doc)

        # Lembar Persetujuan (compact so it fits on 1 page)
        append_para(doc, "LEMBAR PERSETUJUAN PROPOSAL TESIS", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=8, first_line_cm=0)
        append_para(doc, content.TITLE_UPPER, align=wdAlignParagraphCenter, bold=True, size=12, space_after=8, line_spacing=1.15, first_line_cm=0)
        append_para(doc, "Disusun oleh: [NAMA MAHASISWA] | NIM: [NIM]\nProgram Studi Magister Ilmu Komputer — Konsentrasi Sistem Informasi Enterprise", align=wdAlignParagraphCenter, size=11, space_after=10, line_spacing=1.15, first_line_cm=0)
        append_para(doc, "Telah diperiksa dan disetujui untuk diseminarkan pada Forum Seminar Proposal Tesis:", align=wdAlignParagraphCenter, size=11, space_after=10, first_line_cm=0)

        # Borderless 2-column approval table
        r_apr = doc.Content
        r_apr.Collapse(wdCollapseEnd)
        r_apr.InsertParagraphAfter()
        r_apr.Collapse(wdCollapseEnd)
        t_apr = doc.Tables.Add(r_apr, 2, 2)
        t_apr.AllowAutoFit = False
        t_apr.Columns(1).Width = cm(7.0)
        t_apr.Columns(2).Width = cm(7.0)
        for b in [wdBorderTop, wdBorderBottom, wdBorderLeft, wdBorderRight, wdBorderHorizontal, wdBorderVertical]:
            t_apr.Borders(b).LineStyle = wdLineStyleNone
        t_apr.Rows(1).Cells(1).Range.Text = "Pembimbing I,\n\n\nAssoc. Prof. Dr. Susandri, S.Kom., M.Kom.\nNIDN: [PERLU KONFIRMASI]"
        t_apr.Rows(1).Cells(2).Range.Text = "Pembimbing II,\n\n\nDr. EDDISSYAH PUTRA PANE, M.Kom., MTA\nNIDN: [PERLU KONFIRMASI]"
        for col_i in (1, 2):
            t_apr.Rows(1).Cells(col_i).Range.Font.Name = "Times New Roman"
            t_apr.Rows(1).Cells(col_i).Range.Font.Size = 11
            t_apr.Rows(1).Cells(col_i).Range.ParagraphFormat.Alignment = wdAlignParagraphCenter
            t_apr.Rows(1).Cells(col_i).Range.ParagraphFormat.LineSpacingRule = 0
        t_apr.Rows(2).Cells(1).Merge(t_apr.Rows(2).Cells(2))
        t_apr.Rows(2).Cells(1).Range.Text = "\nMengetahui,\nKetua Program Studi Magister Ilmu Komputer\n\n\n[NAMA KETUA PROGRAM STUDI — PERLU KONFIRMASI]\nPekanbaru, [TANGGAL PERSETUJUAN]"
        t_apr.Rows(2).Cells(1).Range.Font.Name = "Times New Roman"
        t_apr.Rows(2).Cells(1).Range.Font.Size = 11
        t_apr.Rows(2).Cells(1).Range.ParagraphFormat.Alignment = wdAlignParagraphCenter
        t_apr.Rows(2).Cells(1).Range.ParagraphFormat.LineSpacingRule = 0

        # Page Break -> ABSTRAK
        doc.Content.InsertParagraphAfter()
        r_pb = doc.Content; r_pb.Collapse(wdCollapseEnd); r_pb.InsertBreak(wdPageBreak)
        append_para(doc, "ABSTRAK", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=12, first_line_cm=0)
        append_para(doc, content.ABSTRAK_ID, align=wdAlignParagraphJustify, size=12, line_spacing=1.0, space_after=10, first_line_cm=0)
        append_para(doc, f"Kata kunci: {content.KEYWORDS_ID}", align=wdAlignParagraphLeft, italic=True, size=12, line_spacing=1.0, first_line_cm=0)

        # Page Break -> ABSTRACT
        r_pb = doc.Content; r_pb.Collapse(wdCollapseEnd); r_pb.InsertBreak(wdPageBreak)
        append_para(doc, "ABSTRACT", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=12, first_line_cm=0)
        append_para(doc, content.ABSTRACT_EN, align=wdAlignParagraphJustify, italic=True, size=12, line_spacing=1.0, space_after=10, first_line_cm=0)
        append_para(doc, f"Keywords: {content.KEYWORDS_EN}", align=wdAlignParagraphLeft, italic=True, size=12, line_spacing=1.0, first_line_cm=0)

        # Page Break -> KATA PENGANTAR
        r_pb = doc.Content; r_pb.Collapse(wdCollapseEnd); r_pb.InsertBreak(wdPageBreak)
        append_para(doc, "KATA PENGANTAR", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=12, first_line_cm=0)
        for kp in content.KATA_PENGANTAR:
            append_para(doc, kp, align=wdAlignParagraphJustify, size=12, line_spacing=1.5, space_after=6, first_line_cm=1.25 if not kp[0].isdigit() else 0)

        # Page Break -> DAFTAR ISI (Native TOC)
        r_pb = doc.Content; r_pb.Collapse(wdCollapseEnd); r_pb.InsertBreak(wdPageBreak)
        append_para(doc, "DAFTAR ISI", align=wdAlignParagraphCenter, bold=True, size=14, space_after=12, first_line_cm=0)
        r_toc = doc.Content; r_toc.Collapse(wdCollapseEnd)
        r_toc.InsertParagraphAfter(); r_toc.Collapse(wdCollapseEnd)
        doc.TablesOfContents.Add(r_toc, True, 1, 3)

        # Page Break -> DAFTAR TABEL
        r_pb = doc.Content; r_pb.Collapse(wdCollapseEnd); r_pb.InsertBreak(wdPageBreak)
        append_para(doc, "DAFTAR TABEL", align=wdAlignParagraphCenter, bold=True, size=14, space_after=12, first_line_cm=0)
        r_tot = doc.Content; r_tot.Collapse(wdCollapseEnd)
        r_tot.InsertParagraphAfter(); r_tot.Collapse(wdCollapseEnd)
        doc.TablesOfFigures.Add(r_tot, "Tabel", True)

        # Page Break -> DAFTAR GAMBAR
        r_pb = doc.Content; r_pb.Collapse(wdCollapseEnd); r_pb.InsertBreak(wdPageBreak)
        append_para(doc, "DAFTAR GAMBAR", align=wdAlignParagraphCenter, bold=True, size=14, space_after=12, first_line_cm=0)
        r_tog = doc.Content; r_tog.Collapse(wdCollapseEnd)
        r_tog.InsertParagraphAfter(); r_tog.Collapse(wdCollapseEnd)
        doc.TablesOfFigures.Add(r_tog, "Gambar", True)

        # Page Break -> DAFTAR SINGKATAN
        r_pb = doc.Content; r_pb.Collapse(wdCollapseEnd); r_pb.InsertBreak(wdPageBreak)
        append_para(doc, "DAFTAR SINGKATAN", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=12, first_line_cm=0)
        add_three_line_table(doc, ["Singkatan", "Kepanjangan"], content.SINGKATAN, col_widths_cm=[3.5, 10.5], font_size=10)

        # =====================================================================
        # SECTION 3: BAB I PENDAHULUAN (Arabic starting at 1)
        # =====================================================================
        add_section_break(doc)
        append_para(doc, "BAB I\nPENDAHULUAN", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=14, line_spacing=1.5, first_line_cm=0)
        render_chapter_blocks(doc, content.BAB_I)

        # =====================================================================
        # SECTION 4: BAB II TINJAUAN PUSTAKA
        # =====================================================================
        add_section_break(doc)
        append_para(doc, "BAB II\nTINJAUAN PUSTAKA", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=14, line_spacing=1.5, first_line_cm=0)
        render_chapter_blocks(doc, content.BAB_II)

        # =====================================================================
        # SECTION 5: BAB III METODE PENELITIAN
        # =====================================================================
        add_section_break(doc)
        append_para(doc, "BAB III\nMETODE PENELITIAN", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=14, line_spacing=1.5, first_line_cm=0)
        render_chapter_blocks(doc, content.BAB_III)

        # =====================================================================
        # SECTION 6: DAFTAR PUSTAKA (Native Word BIBLIOGRAPHY Field)
        # =====================================================================
        add_section_break(doc)
        append_para(doc, "DAFTAR PUSTAKA", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=14, line_spacing=1.5, first_line_cm=0)
        r_bib = doc.Content; r_bib.Collapse(wdCollapseEnd)
        r_bib.InsertParagraphAfter(); r_bib.Collapse(wdCollapseEnd)
        doc.Fields.Add(r_bib, -1, "BIBLIOGRAPHY", True)

        # =====================================================================
        # SECTION 7: LAMPIRAN 1 - 11
        # =====================================================================
        add_section_break(doc)
        append_para(doc, "LAMPIRAN", style=wdStyleHeading1, align=wdAlignParagraphCenter, bold=True, size=14, space_after=14, line_spacing=1.5, first_line_cm=0)
        lamp_files = sorted(INSTRUMENTS_DIR.glob("lampiran_*.md"))
        for idx_l, lf in enumerate(lamp_files):
            if idx_l > 0:
                r_pb = doc.Content; r_pb.Collapse(wdCollapseEnd); r_pb.InsertBreak(wdPageBreak)
            lines = lf.read_text(encoding="utf-8").splitlines()
            for ln in lines:
                s = ln.strip()
                if not s:
                    continue
                if s.startswith("# "):
                    append_para(doc, s[2:], style=wdStyleHeading2, align=wdAlignParagraphLeft, bold=True, size=12, space_before=6, space_after=6, first_line_cm=0)
                elif s.startswith("## "):
                    append_para(doc, s[3:], style=wdStyleHeading3, align=wdAlignParagraphLeft, bold=True, size=11, space_before=4, space_after=4, first_line_cm=0)
                else:
                    clean = s.replace("**", "").replace("`", "")
                    append_para(doc, clean, style=wdStyleNormal, align=wdAlignParagraphLeft, size=10.5, line_spacing=1.0, space_after=2, first_line_cm=0)

        # Configure Section Page Setup & Numbering
        secs = doc.Sections
        print(f"Total sections created: {secs.Count}")
        configure_section_page_numbers(secs(1), show_numbers=False)
        configure_section_page_numbers(secs(2), style=wdPageNumberStyleLowercaseRoman, restart=True, start_num=1, diff_first_page=False, show_numbers=True)
        configure_section_page_numbers(secs(3), style=wdPageNumberStyleArabic, restart=True, start_num=1, diff_first_page=True, show_numbers=True)
        for si in range(4, secs.Count + 1):
            configure_section_page_numbers(secs(si), style=wdPageNumberStyleArabic, restart=False, diff_first_page=True, show_numbers=True)

        # Update all fields, TOC, Repaginate, and Export PDF
        doc.Repaginate()
        doc.Fields.Update()
        for toc in doc.TablesOfContents:
            toc.Update()
        for tof in doc.TablesOfFigures:
            tof.Update()
        doc.Repaginate()
        doc.Fields.Update()

        doc.SaveAs2(str(OUT_DOCX))
        print(f"Saved DOCX: {OUT_DOCX}")
        doc.ExportAsFixedFormat(str(OUT_PDF), wdExportFormatPDF)
        print(f"Exported PDF: {OUT_PDF}")

        # Print live stats from Word COM
        print(f"Word COM Verification -> Pages: {doc.ComputeStatistics(2)} | Sources: {doc.Bibliography.Sources.Count} | Fields: {doc.Fields.Count} | Tables: {doc.Tables.Count} | InlineShapes: {doc.InlineShapes.Count} | OMaths: {doc.OMaths.Count}")
    finally:
        doc.Close(False)
        word.Quit()


if __name__ == "__main__":
    build_document()
