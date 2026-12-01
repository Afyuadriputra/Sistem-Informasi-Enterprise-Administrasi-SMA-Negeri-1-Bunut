import json, os
from pathlib import Path
from PIL import Image as PILImage
from reportlab.lib.pagesizes import letter, landscape, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak, KeepTogether

base = Path('docs/tesis/ouput_screenshot')
manifest_file = base / '00_INDEX' / 'SCREENSHOT_MANIFEST.json'
manifest = json.loads(manifest_file.read_text(encoding='utf-8'))

pdf_path = base / '00_INDEX' / 'SCREENSHOT_CONTACT_SHEET.pdf'

# Setup document in Landscape A4
doc = SimpleDocTemplate(
    str(pdf_path),
    pagesize=landscape(A4),
    leftMargin=25,
    rightMargin=25,
    topMargin=25,
    bottomMargin=25,
)

styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'DocTitle',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=14,
    leading=18,
    textColor=colors.HexColor('#0F172A'),
    alignment=1, # Center
)
subtitle_style = ParagraphStyle(
    'DocSubtitle',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=9,
    leading=12,
    textColor=colors.HexColor('#475569'),
    alignment=1,
)
cat_header_style = ParagraphStyle(
    'CatHeader',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=14,
    textColor=colors.HexColor('#0369A1'),
    spaceBefore=4,
    spaceAfter=4,
)
card_title_style = ParagraphStyle(
    'CardTitle',
    fontName='Helvetica-Bold',
    fontSize=8,
    leading=10,
    textColor=colors.HexColor('#0F172A'),
)
card_meta_style = ParagraphStyle(
    'CardMeta',
    fontName='Helvetica',
    fontSize=6.5,
    leading=8.5,
    textColor=colors.HexColor('#334155'),
)

story = []

# Title banner
story.append(Paragraph("SISTEM INFORMASI ENTERPRISE ADMINISTRASI SMA NEGERI 1 BUNUT", title_style))
story.append(Paragraph("LEMBAR KONTAK VISUAL SISTEM (SCREENSHOT CONTACT SHEET) — INVENTARIS BUKTI IMPLEMENTASI", subtitle_style))
story.append(Paragraph(f"Total Artefak Visual: {len(manifest)} Screenshots | Standar Resolusi: 2x HiDPI | Engine: Playwright Chromium", subtitle_style))
story.append(Spacer(1, 10))

# Group by category folder
categories = {}
for item in manifest:
    cat = item['relative_path'].split('/')[0]
    categories.setdefault(cat, []).append(item)

# Grid layout: 2 columns per row, max 4 items per page
THUMB_WIDTH = 370
THUMB_HEIGHT = 208

temp_thumb_dir = base / '14_AUTOMATION' / 'temp_thumbs'
temp_thumb_dir.mkdir(parents=True, exist_ok=True)

for cat_name, items in categories.items():
    story.append(Paragraph(f"Kategori: {cat_name} ({len(items)} artefak)", cat_header_style))
    story.append(Spacer(1, 4))

    # Process items in pairs of 2
    for i in range(0, len(items), 2):
        pair = items[i:i+2]
        row_cells = []

        for it in pair:
            img_path = base / it['relative_path']
            
            # Generate cached thumbnail
            thumb_name = f"thumb_{it['screenshot_id']}.jpg"
            thumb_path = temp_thumb_dir / thumb_name
            
            if not thumb_path.exists():
                try:
                    with PILImage.open(img_path) as im:
                        im_rgb = im.convert('RGB')
                        im_rgb.thumbnail((600, 350))
                        im_rgb.save(thumb_path, 'JPEG', quality=75)
                except Exception as e:
                    print(f"Error creating thumbnail for {img_path}: {e}")

            meta_text = (
                f"<b>ID:</b> {it['screenshot_id']} | <b>Viewport:</b> {it['viewport']}<br/>"
                f"<b>Berkas:</b> {it['filename'][:45]}...<br/>"
                f"<b>Peran:</b> {it['role']} | <b>Modul:</b> {it['module']}<br/>"
                f"<b>Rute:</b> {it['route']} | <b>Ukuran:</b> {it['file_size_bytes']/1024:.1f} KB<br/>"
                f"<b>Keterangan:</b> {it['caption_id_text'][:60]}..."
            )

            cell_content = [
                RLImage(str(thumb_path), width=THUMB_WIDTH, height=THUMB_HEIGHT),
                Spacer(1, 2),
                Paragraph(meta_text, card_meta_style)
            ]
            row_cells.append(cell_content)

        # If odd number in row, add empty placeholder
        if len(row_cells) == 1:
            row_cells.append([])

        table = Table([row_cells], colWidths=[THUMB_WIDTH + 10, THUMB_WIDTH + 10])
        table.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LEFTPADDING', (0,0), (-1,-1), 4),
            ('RIGHTPADDING', (0,0), (-1,-1), 4),
            ('TOPPADDING', (0,0), (-1,-1), 2),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('BOX', (0,0), (0,0), 0.5, colors.HexColor('#CBD5E1')),
            ('BOX', (1,0), (1,0), 0.5, colors.HexColor('#CBD5E1') if row_cells[1] else colors.transparent),
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ]))
        story.append(table)
        story.append(Spacer(1, 6))

    story.append(PageBreak())

# Remove trailing page break if needed
if story and isinstance(story[-1], PageBreak):
    story.pop()

doc.build(story)
print(f"Successfully generated Contact Sheet PDF: {pdf_path} (Pages built)")

# Clean up temp thumbs
for f in temp_thumb_dir.glob('*.jpg'):
    try: f.unlink()
    except: pass
try: temp_thumb_dir.rmdir()
except: pass
print("Cleaned up temporary thumbnails.")
