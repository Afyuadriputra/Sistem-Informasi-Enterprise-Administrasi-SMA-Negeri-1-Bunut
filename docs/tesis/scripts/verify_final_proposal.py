# -*- coding: utf-8 -*-
"""
M12.7 Acceptance Test, M13 Fields Audit & M15 Technical/PDF QA
"""
import shutil
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from pypdf import PdfReader
import win32com.client

FINAL_DOCX = Path(r"D:\Kuliah\joki\radit\PROJEK istri bg givo\docs\tesis\final\PROPOSAL_TESIS_SIE_SMAN1_BUNUT_FINAL.docx")
FINAL_PDF = Path(r"D:\Kuliah\joki\radit\PROJEK istri bg givo\docs\tesis\final\PROPOSAL_TESIS_SIE_SMAN1_BUNUT_FINAL.pdf")
TEST_COPY = Path(r"D:\Kuliah\joki\radit\PROJEK istri bg givo\docs\tesis\final\_temp_acceptance_test.docx")

print("=== 1. DOCX OPENXML INTEGRITY CHECK ===")
with zipfile.ZipFile(FINAL_DOCX) as z:
    names = z.namelist()
    media = [n for n in names if n.startswith("word/media/")]
    cxml = [n for n in names if n.startswith("customXml/") and n.endswith(".xml") and "itemProps" not in n]
    doc_root = ET.fromstring(z.read("word/document.xml"))
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    sects = doc_root.findall(".//w:sectPr", ns)
    omaths = doc_root.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
    print(f"DOCX ZIP OK | Media: {len(media)} | CustomXml: {cxml} | Sections: {len(sects)} | OMML Equations: {len(omaths)}")

print("\n=== 2. WORD COM CITATION & BIBLIOGRAPHY ACCEPTANCE TEST (ON COPY) ===")
shutil.copy2(FINAL_DOCX, TEST_COPY)
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
word.DisplayAlerts = 0
doc = word.Documents.Open(str(TEST_COPY))
try:
    src_tags = set()
    b_ns = {"b": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"}
    for i in range(1, doc.Bibliography.Sources.Count + 1):
        s_xml = doc.Bibliography.Sources(i).XML
        el = ET.fromstring(s_xml)
        t = el.find("b:Tag", b_ns)
        if t is not None:
            src_tags.add(t.text)

    cit_fields = []
    bib_fields = []
    toc_fields = []
    page_fields = []
    errors_found = []
    for f in doc.Fields:
        code = f.Code.Text.strip()
        res = f.Result.Text.strip()
        if "Error!" in res or "no sources" in res.lower():
            errors_found.append((code, res[:80]))
        if code.startswith("CITATION"):
            tag = code.split()[1]
            cit_fields.append((tag, res))
        elif code.startswith("BIBLIOGRAPHY"):
            bib_fields.append(res)
        elif code.startswith("TOC"):
            toc_fields.append((code, len(res.splitlines())))
        elif code.startswith("PAGE"):
            page_fields.append(res)

    cited_tags = {t for t, _ in cit_fields}
    orphan_cits = cited_tags - src_tags
    uncited_srcs = src_tags - cited_tags

    print(f"Current List Sources: {len(src_tags)}")
    print(f"Native CITATION fields: {len(cit_fields)} (unique tags: {len(cited_tags)})")
    print(f"Orphan citations: {len(orphan_cits)} | Uncited sources: {len(uncited_srcs)}")
    print(f"Native BIBLIOGRAPHY fields: {len(bib_fields)} (chars: {len(bib_fields[0]) if bib_fields else 0})")
    print(f"Native TOC/TOF fields: {toc_fields}")
    print(f"Field errors: {len(errors_found)} {errors_found[:5]}")

    # M12.7 Step 12-14: Add temporary test source, update bibliography, verify it appears
    temp_xml = '<b:Source xmlns:b="http://schemas.openxmlformats.org/officeDocument/2006/bibliography"><b:Tag>TestTemp2026</b:Tag><b:SourceType>JournalArticle</b:SourceType><b:Author><b:Author><b:NameList><b:Person><b:Last>Tester</b:Last><b:First>Temp</b:First></b:Person></b:NameList></b:Author></b:Author><b:Title>Temporary Acceptance Verification Source</b:Title><b:Year>2026</b:Year><b:JournalName>Verification Journal</b:JournalName></b:Source>'
    doc.Bibliography.Sources.Add(temp_xml)
    r_end = doc.Content; r_end.Collapse(0)
    doc.Fields.Add(r_end, -1, "CITATION TestTemp2026 \\l 1033", True)
    doc.Fields.Update()
    updated_bib = ""
    for f in doc.Fields:
        if f.Code.Text.strip().startswith("BIBLIOGRAPHY"):
            updated_bib = f.Result.Text
    print("Temporary source appeared in updated BIBLIOGRAPHY:", "Tester" in updated_bib)
finally:
    doc.Close(False)
    word.Quit()
    TEST_COPY.unlink(missing_ok=True)

print("\n=== 3. EXPORTED PDF VERIFICATION ===")
reader = PdfReader(str(FINAL_PDF))
print(f"PDF Pages: {len(reader.pages)} | File size: {FINAL_PDF.stat().st_size} bytes")
for idx in [0, 1, 2, 4, 8, 9, len(reader.pages)-1]:
    if idx < len(reader.pages):
        txt = (reader.pages[idx].extract_text() or "").strip().replace("\n", " ")
        print(f"  Page {idx+1}: {txt[:130]}...")
