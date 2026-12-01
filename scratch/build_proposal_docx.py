import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

# Import content modules from scratch/
sys.path.append(os.path.abspath('scratch'))
from content_front_matter import (
    COVER_DATA, APPROVAL_DATA, ABSTRAK_ID, KEYWORDS_ID,
    ABSTRACT_EN, KEYWORDS_EN, KATA_PENGANTAR_TEXT, ABBREVIATIONS
)
from content_bab1 import BAB1_TITLE, SECTIONS_BAB1
from content_bab2 import (
    BAB2_TITLE, SECTIONS_BAB2,
    TABLE_2_1_HEADERS, TABLE_2_1_DATA
)
from content_bab3 import (
    BAB3_TITLE, SECTIONS_BAB3,
    TABLE_3_1_HEADERS, TABLE_3_1_DATA,
    TABLE_3_2_HEADERS, TABLE_3_2_DATA,
    TABLE_3_3_HEADERS, TABLE_3_3_DATA
)
from content_references import REFERENCES_TITLE, REFERENCES_LIST
from content_appendices import APPENDICES_DATA

def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        r'<w:tblBorders %s>'
        r'<w:top w:val="single" w:sz="10" w:space="0" w:color="1E3A8A"/>'
        r'<w:bottom w:val="single" w:sz="10" w:space="0" w:color="1E3A8A"/>'
        r'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="94A3B8"/>'
        r'<w:left w:val="none"/>'
        r'<w:right w:val="none"/>'
        r'<w:insideV w:val="none"/>'
        r'</w:tblBorders>' % nsdecls('w')
    )
    tblPr.append(borders)

def set_cell_shading(cell, color_hex="F1F5F9"):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}" w:val="clear"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def add_styled_table(doc, headers, data, caption=None, note=None):
    if caption:
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(4)
        run_cap = p_cap.add_run(caption)
        run_cap.font.name = "Times New Roman"
        run_cap.font.size = Pt(11)
        run_cap.font.bold = True
        run_cap.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    table = doc.add_table(rows=len(data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    set_table_borders(table)

    # Header Row
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_shading(hdr_cells[i], "EFF6FF")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=120, right=120)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    # Repeat header row on each page
    header_tr = table.rows[0]._tr.get_or_add_trPr()
    header_tr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    # Data Rows
    for r_idx, row_data in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row_data):
            row_cells[c_idx].text = str(val)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=100, right=100)
            p = row_cells[c_idx].paragraphs[0]
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            # Center small columns like No. or short code
            if c_idx == 0 and len(str(val)) <= 4:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(9)
                r.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    if note:
        p_note = doc.add_paragraph()
        p_note.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_note.paragraph_format.space_before = Pt(2)
        p_note.paragraph_format.space_after = Pt(8)
        run_note = p_note.add_run(note)
        run_note.font.name = "Times New Roman"
        run_note.font.size = Pt(8.5)
        run_note.font.italic = True
        run_note.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Spacing after table
    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(6)

def add_figure_image(doc, img_path, caption, source="Sumber: Diolah peneliti (2026)"):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(6.0))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(2)
        run_cap = p_cap.add_run(caption)
        run_cap.font.name = "Times New Roman"
        run_cap.font.size = Pt(11)
        run_cap.font.bold = True
        run_cap.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

        p_src = doc.add_paragraph()
        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_src.paragraph_format.space_before = Pt(0)
        p_src.paragraph_format.space_after = Pt(8)
        run_src = p_src.add_run(source)
        run_src.font.name = "Times New Roman"
        run_src.font.size = Pt(9)
        run_src.font.italic = True
        run_src.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
    else:
        print(f"Warning: Figure image not found: {img_path}")

def format_body_paragraph(p, indent=True, line_spacing=1.5, space_after=0):
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.25)
    else:
        p.paragraph_format.first_line_indent = Cm(0)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

def add_heading_1(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    return p

def add_heading_3(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p

print("Constructing Document...")
doc = Document()

# Default styles
style_normal = doc.styles['Normal']
style_normal.font.name = 'Times New Roman'
style_normal.font.size = Pt(12)
style_normal.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

# Section 1: Front Matter (Cover, Approval, Abstract, Preface, TOC, Lists)
sec_front = doc.sections[0]
sec_front.top_margin = Cm(3.0)
sec_front.bottom_margin = Cm(3.0)
sec_front.left_margin = Cm(4.0)
sec_front.right_margin = Cm(3.0)
sec_front.page_width = Cm(21.0)
sec_front.page_height = Cm(29.7)

# -------------------------------------------------------------
# COVER PAGE
# -------------------------------------------------------------
p_cov_type = doc.add_paragraph()
p_cov_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cov_type.paragraph_format.space_before = Pt(10)
p_cov_type.paragraph_format.space_after = Pt(18)
r_type = p_cov_type.add_run(COVER_DATA["level"])
r_type.font.size = Pt(14)
r_type.font.bold = True
r_type.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

p_cov_title = doc.add_paragraph()
p_cov_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cov_title.paragraph_format.line_spacing = 1.15
p_cov_title.paragraph_format.space_before = Pt(0)
p_cov_title.paragraph_format.space_after = Pt(36)
r_title = p_cov_title.add_run(COVER_DATA["title"])
r_title.font.size = Pt(14)
r_title.font.bold = True
r_title.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

# Logo Box
p_logo = doc.add_paragraph()
p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_logo.paragraph_format.space_before = Pt(20)
p_logo.paragraph_format.space_after = Pt(40)
r_logo = p_logo.add_run("[LOGO RESMI UNIVERSITAS LANCANG KUNING]")
r_logo.font.size = Pt(11)
r_logo.font.bold = True
r_logo.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

# By student
p_by = doc.add_paragraph()
p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_by.paragraph_format.space_before = Pt(10)
p_by.paragraph_format.space_after = Pt(4)
r_by = p_by.add_run("Disusun oleh:")
r_by.font.size = Pt(12)

p_name = doc.add_paragraph()
p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_name.paragraph_format.space_before = Pt(0)
p_name.paragraph_format.space_after = Pt(2)
r_name = p_name.add_run(COVER_DATA["student_name"])
r_name.font.size = Pt(12)
r_name.font.bold = True

p_nim = doc.add_paragraph()
p_nim.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_nim.paragraph_format.space_before = Pt(0)
p_nim.paragraph_format.space_after = Pt(4)
r_nim = p_nim.add_run(f"NIM: {COVER_DATA['student_nim']}")
r_nim.font.size = Pt(12)

p_conc = doc.add_paragraph()
p_conc.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_conc.paragraph_format.space_before = Pt(0)
p_conc.paragraph_format.space_after = Pt(40)
r_conc = p_conc.add_run(COVER_DATA["concentration"])
r_conc.font.size = Pt(11)
r_conc.font.italic = True

p_inst = doc.add_paragraph()
p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_inst.paragraph_format.line_spacing = 1.15
p_inst.paragraph_format.space_before = Pt(20)
p_inst.paragraph_format.space_after = Pt(0)
r_inst = p_inst.add_run(f"{COVER_DATA['program']}\n{COVER_DATA['institution']}\n{COVER_DATA['year']}")
r_inst.font.size = Pt(13)
r_inst.font.bold = True
r_inst.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

doc.add_page_break()

# -------------------------------------------------------------
# LEMBAR PERSETUJUAN
# -------------------------------------------------------------
add_heading_1(doc, "LEMBAR PERSETUJUAN PROPOSAL TESIS")

p_app_title = doc.add_paragraph()
p_app_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_app_title.paragraph_format.line_spacing = 1.15
p_app_title.paragraph_format.space_before = Pt(10)
p_app_title.paragraph_format.space_after = Pt(16)
r_at = p_app_title.add_run(f"Judul: {APPROVAL_DATA['title']}")
r_at.font.size = Pt(12)
r_at.font.bold = True

p_app_meta = doc.add_paragraph()
p_app_meta.alignment = WD_ALIGN_PARAGRAPH.LEFT
p_app_meta.paragraph_format.line_spacing = 1.25
p_app_meta.paragraph_format.space_after = Pt(20)
r_am = p_app_meta.add_run(
    f"Nama Mahasiswa\t: {APPROVAL_DATA['student_name']}\n"
    f"NIM\t\t\t: {APPROVAL_DATA['student_nim']}\n"
    f"Program Studi\t\t: {APPROVAL_DATA['program']}\n"
    f"Konsentrasi\t\t: {APPROVAL_DATA['concentration']}"
)
r_am.font.size = Pt(12)

p_app_statement = doc.add_paragraph()
p_app_statement.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_app_statement.paragraph_format.space_after = Pt(24)
r_as = p_app_statement.add_run(
    "Proposal tesis ini telah diperiksa, disetujui, dan dinyatakan memenuhi syarat untuk "
    "diseminarkan di hadapan Komisi Penguji Seminar Proposal Program Studi Magister Ilmu Komputer, "
    "Sekolah Pascasarjana Universitas Lancang Kuning."
)
r_as.font.size = Pt(12)

# Signatures Table (Clean layout without borders)
sig_table = doc.add_table(rows=5, cols=2)
sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
for row in sig_table.rows:
    for cell in row.cells:
        cell.paragraphs[0].paragraph_format.space_before = Pt(2)
        cell.paragraphs[0].paragraph_format.space_after = Pt(2)
        cell.paragraphs[0].paragraph_format.line_spacing = 1.15

sig_table.rows[0].cells[0].paragraphs[0].text = "Menyetujui,\nPembimbing I"
sig_table.rows[0].cells[1].paragraphs[0].text = f"{APPROVAL_DATA['approval_date']}\nPembimbing II"
sig_table.rows[1].cells[0].paragraphs[0].text = "\n\n\n"
sig_table.rows[1].cells[1].paragraphs[0].text = "\n\n\n"
sig_table.rows[2].cells[0].paragraphs[0].text = f"{APPROVAL_DATA['supervisor_1']}\n{APPROVAL_DATA['supervisor_1_nip']}"
sig_table.rows[2].cells[1].paragraphs[0].text = f"{APPROVAL_DATA['supervisor_2']}\n{APPROVAL_DATA['supervisor_2_nip']}"

for cell in [sig_table.rows[0].cells[0], sig_table.rows[0].cells[1], sig_table.rows[2].cells[0], sig_table.rows[2].cells[1]]:
    for r in cell.paragraphs[0].runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

p_mid = doc.add_paragraph()
p_mid.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_mid.paragraph_format.space_before = Pt(24)
p_mid.paragraph_format.space_after = Pt(60)
r_mid = p_mid.add_run(
    "Mengetahui,\nKetua Program Studi Magister Ilmu Komputer\n\n\n\n\n"
    f"{APPROVAL_DATA['head_of_program']}\n{APPROVAL_DATA['head_of_program_nip']}"
)
r_mid.font.size = Pt(11)

doc.add_page_break()

# -------------------------------------------------------------
# ABSTRAK (BAHASA INDONESIA)
# -------------------------------------------------------------
add_heading_1(doc, "ABSTRAK")

p_abs_meta = doc.add_paragraph()
p_abs_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_abs_meta.paragraph_format.line_spacing = 1.15
p_abs_meta.paragraph_format.space_after = Pt(12)
r_abm = p_abs_meta.add_run(
    f"{APPROVAL_DATA['student_name']}. 2026. {APPROVAL_DATA['title']}. "
    f"Tesis, Program Studi Magister Ilmu Komputer, Sekolah Pascasarjana Universitas Lancang Kuning. "
    f"Pembimbing: (I) {APPROVAL_DATA['supervisor_1']}, (II) {APPROVAL_DATA['supervisor_2']}."
)
r_abm.font.name = "Times New Roman"
r_abm.font.size = Pt(11)
r_abm.font.italic = True

p_abs = doc.add_paragraph()
p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_abs.paragraph_format.line_spacing = 1.0
p_abs.paragraph_format.first_line_indent = Cm(1.25)
p_abs.paragraph_format.space_after = Pt(12)
r_abs = p_abs.add_run(ABSTRAK_ID)
r_abs.font.name = "Times New Roman"
r_abs.font.size = Pt(11)

p_kw = doc.add_paragraph()
p_kw.alignment = WD_ALIGN_PARAGRAPH.LEFT
p_kw.paragraph_format.space_after = Pt(0)
r_kw_label = p_kw.add_run("Kata Kunci: ")
r_kw_label.font.bold = True
r_kw_label.font.size = Pt(11)
r_kw = p_kw.add_run(KEYWORDS_ID)
r_kw.font.size = Pt(11)
r_kw.font.italic = True

doc.add_page_break()

# -------------------------------------------------------------
# ABSTRACT (ENGLISH)
# -------------------------------------------------------------
add_heading_1(doc, "ABSTRACT")

p_eng_meta = doc.add_paragraph()
p_eng_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_eng_meta.paragraph_format.line_spacing = 1.15
p_eng_meta.paragraph_format.space_after = Pt(12)
r_enm = p_eng_meta.add_run(
    f"{APPROVAL_DATA['student_name']}. 2026. Development and Evaluation of an Enterprise Information System "
    f"for Administration Efficiency at Sekolah Menengah Atas Negeri 1 Bunut. "
    f"Thesis, Master of Computer Science, Graduate School of Universitas Lancang Kuning. "
    f"Advisors: (I) {APPROVAL_DATA['supervisor_1']}, (II) {APPROVAL_DATA['supervisor_2']}."
)
r_enm.font.name = "Times New Roman"
r_enm.font.size = Pt(11)
r_enm.font.italic = True

p_en = doc.add_paragraph()
p_en.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_en.paragraph_format.line_spacing = 1.0
p_en.paragraph_format.first_line_indent = Cm(1.25)
p_en.paragraph_format.space_after = Pt(12)
r_en = p_en.add_run(ABSTRACT_EN)
r_en.font.name = "Times New Roman"
r_en.font.size = Pt(11)
r_en.font.italic = True

p_en_kw = doc.add_paragraph()
p_en_kw.alignment = WD_ALIGN_PARAGRAPH.LEFT
p_en_kw.paragraph_format.space_after = Pt(0)
r_en_kw_label = p_en_kw.add_run("Keywords: ")
r_en_kw_label.font.bold = True
r_en_kw_label.font.size = Pt(11)
r_en_kw = p_en_kw.add_run(KEYWORDS_EN)
r_en_kw.font.size = Pt(11)
r_en_kw.font.italic = True

doc.add_page_break()

# -------------------------------------------------------------
# KATA PENGANTAR
# -------------------------------------------------------------
add_heading_1(doc, "KATA PENGANTAR")
for p_text in KATA_PENGANTAR_TEXT:
    p = doc.add_paragraph()
    format_body_paragraph(p, indent=True, line_spacing=1.5, space_after=6)
    p.add_run(p_text)

doc.add_page_break()

# -------------------------------------------------------------
# DAFTAR ISI
# -------------------------------------------------------------
add_heading_1(doc, "DAFTAR ISI")

p_toc_note = doc.add_paragraph()
p_toc_note.alignment = WD_ALIGN_PARAGRAPH.LEFT
p_toc_note.paragraph_format.space_after = Pt(8)
r_tn = p_toc_note.add_run("[Daftar Isi Otomatis Diperbarui Melalui Field Microsoft Word]")
r_tn.font.italic = True
r_tn.font.size = Pt(10)
r_tn.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

# Insert Word TOC Field
p_toc = doc.add_paragraph()
r_toc = p_toc.add_run()
fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> TOC \o "1-3" \h \z \u </w:instrText>' % nsdecls('w'))
fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
r_toc._r.append(fldChar1)
r_toc._r.append(instrText)
r_toc._r.append(fldChar2)
r_toc._r.append(fldChar3)

doc.add_page_break()

# -------------------------------------------------------------
# DAFTAR TABEL
# -------------------------------------------------------------
add_heading_1(doc, "DAFTAR TABEL")

p_dt_note = doc.add_paragraph()
p_dt_note.paragraph_format.space_after = Pt(8)
r_dtn = p_dt_note.add_run("[Daftar Tabel Akademik Terdaftar]")
r_dtn.font.italic = True
r_dtn.font.size = Pt(10)
r_dtn.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

list_tables = [
    ("Tabel 2.1", "Matriks Perbandingan Penelitian Terdahulu (25 Studi Komparatif)"),
    ("Tabel 3.1", "Distribusi Populasi dan Sampel Responden Pengujian Berdasarkan Peran"),
    ("Tabel 3.2", "Jadwal dan Rencana Pelaksanaan Penelitian (Gantt Chart 6 Bulan)"),
    ("Tabel 3.3", "Matriks Pemetaan Rumusan Masalah, Metodologi, dan Luaran (Traceability Matrix)"),
    ("Tabel L1.1", "Lembar Pengamatan Observasi Alur Kerja Administrasi Sekolah"),
    ("Tabel L3.1", "Lembar Penilaian Validasi Ahli Arsitektur Enterprise (Skala 1 - 4)"),
    ("Tabel L4.1", "Kuesioner Evaluasi User Acceptance Testing (UAT 12 Butir)"),
    ("Tabel L5.1", "Instrumen Baku System Usability Scale (SUS 10 Butir)"),
    ("Tabel L6.1", "Matriks Pengujian Fungsional Black Box Testing (49 Endpoint & 18 Screen Groups)"),
    ("Tabel L7.1", "Form Pencatatan Durasi Pengerjaan Tugas Berpasangan (As-Is vs To-Be)"),
    ("Tabel L8.1", "Matriks Validasi Konsistensi Data Lintas Modul (Zero Disparity Audit)"),
    ("Tabel L9.1", "Matriks Keterlacakan Komprehensif Penelitian"),
    ("Tabel L10.1", "Katalog Artefak Arsitektur dan Diagram Sistem (18 Diagram)")
]

for t_num, t_desc in list_tables:
    p_t = doc.add_paragraph()
    p_t.paragraph_format.line_spacing = 1.15
    p_t.paragraph_format.space_after = Pt(4)
    r1 = p_t.add_run(f"{t_num}\t{t_desc}")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)

doc.add_page_break()

# -------------------------------------------------------------
# DAFTAR GAMBAR
# -------------------------------------------------------------
add_heading_1(doc, "DAFTAR GAMBAR")

p_dg_note = doc.add_paragraph()
p_dg_note.paragraph_format.space_after = Pt(8)
r_dgn = p_dg_note.add_run("[Daftar Diagram dan Gambar Arsitektur Terdaftar]")
r_dgn.font.italic = True
r_dgn.font.size = Pt(10)
r_dgn.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

list_figures = [
    ("Gambar 2.1", "Pemetaan Integrasi DSRM dan TOGAF ADM"),
    ("Gambar 2.2", "Model Konseptual Sistem Informasi Enterprise Sekolah"),
    ("Gambar 2.3", "Arsitektur Enterprise Empat Domain (TOGAF 9.2)"),
    ("Gambar 2.4", "Kerangka Pemikiran Penelitian Sistem Informasi Enterprise"),
    ("Gambar 3.1", "Flowchart Tahapan Penelitian Berbasis DSRM"),
    ("Gambar 3.2", "Stakeholder Power/Interest Grid SMA Negeri 1 Bunut"),
    ("Gambar 3.3", "Use Case Diagram Sistem Informasi Enterprise"),
    ("Gambar 3.4", "BPMN 2.0 To-Be: Proses Bisnis Presensi Kelas Massal"),
    ("Gambar 3.5", "BPMN 2.0 To-Be: Manajemen Kesiswaan & Konseling BK"),
    ("Gambar 3.6", "BPMN 2.0 To-Be: Pelayanan Persuratan & Disposisi Digital"),
    ("Gambar 3.7", "Workflow Pelaporan Eksekutif dan Administrasi Terpadu"),
    ("Gambar 3.8", "Entity Relationship Diagram (ERD) Aktual Basis Data (18 Tabel)"),
    ("Gambar 3.9", "Model Integrasi Data Enterprise Lintas Modul"),
    ("Gambar 3.10", "Arsitektur Aplikasi Modular Monolith"),
    ("Gambar 3.11", "Diagram Integrasi Frontend SPA dan Backend API"),
    ("Gambar 3.12", "Arsitektur Teknologi dan Infrastruktur Deployment"),
    ("Gambar 3.13", "Sequence Diagram: Pencatatan Presensi Kelas Massal"),
    ("Gambar 3.14", "Desain Metodologi Evaluasi Penelitian (DSRM Phase 5)")
]

for g_num, g_desc in list_figures:
    p_g = doc.add_paragraph()
    p_g.paragraph_format.line_spacing = 1.15
    p_g.paragraph_format.space_after = Pt(4)
    r1 = p_g.add_run(f"{g_num}\t{g_desc}")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)

doc.add_page_break()

# -------------------------------------------------------------
# DAFTAR LAMPIRAN
# -------------------------------------------------------------
add_heading_1(doc, "DAFTAR LAMPIRAN")

p_dl_note = doc.add_paragraph()
p_dl_note.paragraph_format.space_after = Pt(8)
r_dln = p_dl_note.add_run("[Daftar Instrumen dan Dokumen Lampiran Penelitian]")
r_dln.font.italic = True
r_dln.font.size = Pt(10)
r_dln.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

for app in APPENDICES_DATA:
    p_l = doc.add_paragraph()
    p_l.paragraph_format.line_spacing = 1.15
    p_l.paragraph_format.space_after = Pt(4)
    r1 = p_l.add_run(f"Lampiran {app['num']}\t{app['title']}")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)

doc.add_page_break()

# -------------------------------------------------------------
# DAFTAR SINGKATAN DAN ISTILAH
# -------------------------------------------------------------
add_heading_1(doc, "DAFTAR SINGKATAN DAN ISTILAH")

table_abbr = doc.add_table(rows=len(ABBREVIATIONS) + 1, cols=2)
table_abbr.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(table_abbr)

table_abbr.rows[0].cells[0].text = "Singkatan / Istilah"
table_abbr.rows[0].cells[1].text = "Kepanjangan / Penjelasan"
set_cell_shading(table_abbr.rows[0].cells[0], "EFF6FF")
set_cell_shading(table_abbr.rows[0].cells[1], "EFF6FF")
table_abbr.rows[0].cells[0].paragraphs[0].runs[0].font.bold = True
table_abbr.rows[0].cells[1].paragraphs[0].runs[0].font.bold = True

for idx, (abbr, desc) in enumerate(ABBREVIATIONS):
    row_cells = table_abbr.rows[idx + 1].cells
    row_cells[0].text = abbr
    row_cells[1].text = desc
    set_cell_margins(row_cells[0], top=60, bottom=60, left=80, right=80)
    set_cell_margins(row_cells[1], top=60, bottom=60, left=80, right=80)
    row_cells[0].paragraphs[0].runs[0].font.size = Pt(9.5)
    row_cells[0].paragraphs[0].runs[0].font.bold = True
    row_cells[1].paragraphs[0].runs[0].font.size = Pt(9.5)

# SECTION BREAK TO MAIN BODY
doc.add_page_break()

# -------------------------------------------------------------
# BAB I PENDAHULUAN
# -------------------------------------------------------------
add_heading_1(doc, BAB1_TITLE)

for sec in SECTIONS_BAB1:
    add_heading_2(doc, sec["heading"])
    if "paragraphs" in sec:
        for p_text in sec["paragraphs"]:
            p = doc.add_paragraph()
            format_body_paragraph(p, indent=True, line_spacing=1.5, space_after=4)
            p.add_run(p_text)
    if "subsections" in sec:
        for subsec in sec["subsections"]:
            add_heading_3(doc, subsec["heading"])
            for p_text in subsec["paragraphs"]:
                p = doc.add_paragraph()
                format_body_paragraph(p, indent=True, line_spacing=1.5, space_after=4)
                p.add_run(p_text)

doc.add_page_break()

# -------------------------------------------------------------
# BAB II TINJAUAN PUSTAKA
# -------------------------------------------------------------
add_heading_1(doc, BAB2_TITLE)

for sec in SECTIONS_BAB2:
    add_heading_2(doc, sec["heading"])
    if "subsections" in sec:
        for subsec in sec["subsections"]:
            add_heading_3(doc, subsec["heading"])
            for p_text in subsec["paragraphs"]:
                p = doc.add_paragraph()
                format_body_paragraph(p, indent=True, line_spacing=1.5, space_after=4)
                p.add_run(p_text)

            # Insert Table 2.1 in subsection 2.2.4
            if subsec["heading"].startswith("2.2.4"):
                add_styled_table(doc, TABLE_2_1_HEADERS, TABLE_2_1_DATA,
                                 caption="Tabel 2.1 Matriks Perbandingan Penelitian Terdahulu (25 Studi Komparatif)",
                                 note="Sumber: Hasil sintesis literatur dan telaah kepustakaan peneliti (2026).")

            # Insert Figures in Section 2.3
            if subsec["heading"].startswith("2.3.2"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_02_dsrm_togaf_adm.png',
                                 caption="Gambar 2.1 Pemetaan Integrasi DSRM dan TOGAF ADM")
            elif subsec["heading"].startswith("2.3.3"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_03_model_konseptual.png',
                                 caption="Gambar 2.2 Model Konseptual Sistem Informasi Enterprise Sekolah")
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_04_ea_empat_domain.png',
                                 caption="Gambar 2.3 Arsitektur Enterprise Empat Domain (TOGAF 9.2)")
            elif subsec["heading"].startswith("2.3.4"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_01_kerangka_pemikiran.png',
                                 caption="Gambar 2.4 Kerangka Pemikiran Penelitian Sistem Informasi Enterprise")

doc.add_page_break()

# -------------------------------------------------------------
# BAB III METODOLOGI PENELITIAN
# -------------------------------------------------------------
add_heading_1(doc, BAB3_TITLE)

for sec in SECTIONS_BAB3:
    add_heading_2(doc, sec["heading"])
    if "paragraphs" in sec:
        for p_text in sec["paragraphs"]:
            p = doc.add_paragraph()
            format_body_paragraph(p, indent=True, line_spacing=1.5, space_after=4)
            p.add_run(p_text)

        # Handle specific tables in Section 3.5 & 3.6
        if sec["heading"].startswith("3.5"):
            add_styled_table(doc, TABLE_3_2_HEADERS, TABLE_3_2_DATA,
                             caption="Tabel 3.2 Jadwal dan Rencana Pelaksanaan Penelitian (Gantt Chart 6 Bulan)",
                             note="Sumber: Rancangan jadwal kerja operasional peneliti (2026).")
        elif sec["heading"].startswith("3.6"):
            add_styled_table(doc, TABLE_3_3_HEADERS, TABLE_3_3_DATA,
                             caption="Tabel 3.3 Matriks Pemetaan Rumusan Masalah, Metodologi, dan Luaran (Traceability Matrix)",
                             note="Sumber: Rancangan keterlacakan metodologi peneliti (2026).")

    if "subsections" in sec:
        for subsec in sec["subsections"]:
            add_heading_3(doc, subsec["heading"])
            for p_text in subsec["paragraphs"]:
                p = doc.add_paragraph()
                format_body_paragraph(p, indent=True, line_spacing=1.5, space_after=4)
                p.add_run(p_text)

            # Insert Figures and Tables in BAB III subsections
            if subsec["heading"].startswith("3.1.1"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_05_flowchart_dsrm.png',
                                 caption="Gambar 3.1 Flowchart Tahapan Penelitian Berbasis DSRM")
            elif subsec["heading"].startswith("3.1.2"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_06_stakeholder_map.png',
                                 caption="Gambar 3.2 Stakeholder Power/Interest Grid SMA Negeri 1 Bunut")
            elif subsec["heading"].startswith("3.1.3"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_07_use_case_sistem.png',
                                 caption="Gambar 3.3 Use Case Diagram Sistem Informasi Enterprise")
            elif subsec["heading"].startswith("3.1.5"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_08_bpmn_tobe_absensi.png',
                                 caption="Gambar 3.4 BPMN 2.0 To-Be: Proses Bisnis Presensi Kelas Massal")
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_09_bpmn_tobe_kesiswaan.png',
                                 caption="Gambar 3.5 BPMN 2.0 To-Be: Manajemen Kesiswaan & Konseling BK")
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_10_bpmn_tobe_persuratan.png',
                                 caption="Gambar 3.6 BPMN 2.0 To-Be: Pelayanan Persuratan & Disposisi Digital")
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_11_workflow_pelaporan.png',
                                 caption="Gambar 3.7 Workflow Pelaporan Eksekutif dan Administrasi Terpadu")
            elif subsec["heading"].startswith("3.1.6"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_12_erd_aktual.png',
                                 caption="Gambar 3.8 Entity Relationship Diagram (ERD) Aktual Basis Data (18 Tabel)")
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_17_integrasi_data_lintas_modul.png',
                                 caption="Gambar 3.9 Model Integrasi Data Enterprise Lintas Modul")
            elif subsec["heading"].startswith("3.1.7"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_13_arsitektur_aplikasi.png',
                                 caption="Gambar 3.10 Arsitektur Aplikasi Modular Monolith")
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_14_arsitektur_fe_be.png',
                                 caption="Gambar 3.11 Diagram Integrasi Frontend SPA dan Backend API")
            elif subsec["heading"].startswith("3.1.8"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_15_arsitektur_teknologi.png',
                                 caption="Gambar 3.12 Arsitektur Teknologi dan Infrastruktur Deployment")
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_16_sequence_diagram.png',
                                 caption="Gambar 3.13 Sequence Diagram: Pencatatan Presensi Kelas Massal")
            elif subsec["heading"].startswith("3.1.10"):
                add_figure_image(doc, 'docs/tesis/assets/diagrams/diagram_18_desain_evaluasi.png',
                                 caption="Gambar 3.14 Desain Metodologi Evaluasi Penelitian (DSRM Phase 5)")
            elif subsec["heading"].startswith("3.2.4"):
                add_styled_table(doc, TABLE_3_1_HEADERS, TABLE_3_1_DATA,
                                 caption="Tabel 3.1 Distribusi Populasi dan Sampel Responden Pengujian Berdasarkan Peran",
                                 note="Sumber: Data kepegawaian dan kesiswaan SMAN 1 Bunut diolah (2026).")

doc.add_page_break()

# -------------------------------------------------------------
# DAFTAR PUSTAKA
# -------------------------------------------------------------
add_heading_1(doc, REFERENCES_TITLE)

for ref in REFERENCES_LIST:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    # Hanging indent: first line 0, left indent 1.25 cm
    p.paragraph_format.left_indent = Cm(1.25)
    p.paragraph_format.first_line_indent = Cm(-1.25)
    run = p.add_run(ref)
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)

doc.add_page_break()

# -------------------------------------------------------------
# LAMPIRAN-LAMPIRAN
# -------------------------------------------------------------
for app in APPENDICES_DATA:
    add_heading_1(doc, f"LAMPIRAN {app['num']}\n{app['title'].upper()}")
    
    p_intro = doc.add_paragraph()
    format_body_paragraph(p_intro, indent=True, line_spacing=1.5, space_after=6)
    p_intro.add_run(app["intro"])

    if "tables" in app:
        for t_spec in app["tables"]:
            add_styled_table(doc, t_spec["headers"], t_spec["rows"], caption=t_spec["caption"])

    if "subsections" in app:
        for subsec in app["subsections"]:
            add_heading_2(doc, subsec["subtitle"])
            if "questions" in subsec:
                for q in subsec["questions"]:
                    p_q = doc.add_paragraph()
                    format_body_paragraph(p_q, indent=False, line_spacing=1.25, space_after=3)
                    p_q.add_run(q)
            if "text" in subsec:
                for t_line in subsec["text"].split("\n"):
                    p_t = doc.add_paragraph()
                    format_body_paragraph(p_t, indent=False, line_spacing=1.25, space_after=2)
                    p_t.add_run(t_line)

    doc.add_page_break()

# Save document
out_docx = 'docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.docx'
doc.save(out_docx)
print(f"Document saved successfully as: {out_docx}")
print(f"File size: {os.path.getsize(out_docx):,} bytes")
