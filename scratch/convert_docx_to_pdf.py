import os
import win32com.client

abs_docx = os.path.abspath('docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.docx')
abs_pdf = os.path.abspath('docs/tesis/PROPOSAL_TESIS_SIE_SMAN1_BUNUT_REVISI_FINAL.pdf')

print(f"Opening Word document: {abs_docx}")
word = win32com.client.Dispatch('Word.Application')
word.Visible = False

try:
    doc = word.Documents.Open(abs_docx)
    print("Updating document fields and Table of Contents...")
    
    # Update fields
    doc.Fields.Update()
    for toc in doc.TablesOfContents:
        toc.Update()
    for tof in doc.TablesOfFigures:
        tof.Update()
        
    print("Saving updated docx...")
    doc.Save()
    
    print(f"Exporting to PDF: {abs_pdf}...")
    # wdExportFormatPDF = 17
    # wdExportOptimizeForPrint = 0
    doc.ExportAsFixedFormat(
        OutputFileName=abs_pdf,
        ExportFormat=17,
        OpenAfterExport=False,
        OptimizeFor=0,
        CreateBookmarks=1, # wdExportCreateHeadingBookmarks
        DocStructureTags=True
    )
    print(f"PDF exported successfully! Size: {os.path.getsize(abs_pdf):,} bytes")
    
    # Also count pages in doc
    page_count = doc.ComputeStatistics(2) # wdStatisticPages = 2
    print(f"Total pages in final revised document: {page_count}")
    
finally:
    doc.Close(False)
    word.Quit()

print("Word automation completed successfully!")
