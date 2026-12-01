import json
from pathlib import Path
from pypdf import PdfReader

META_DIR = Path("docs/tesis/jurnal/metadata")
PAPERS_DIR = Path("docs/tesis/jurnal/papers")
NOTES_DIR = Path("docs/tesis/jurnal/notes")
REJECTED_DIR = Path("docs/tesis/jurnal/rejected")
NOTES_DIR.mkdir(parents=True, exist_ok=True)

downloaded = json.loads((META_DIR / "screened_with_pdf.json").read_text(encoding="utf-8"))
rejected = json.loads((REJECTED_DIR / "rejected_candidates.json").read_text(encoding="utf-8"))

OFF_TOPIC_IDS = {"R020", "R021", "R022", "R023", "R024", "R025", "R027", "R028", "R029", "R030", "R031", "R032", "R033", "R034", "R035", "R036"}

kept = []
for p in downloaded:
    rid = p.get("ref_id")
    pdf_path = Path(p.get("local_pdf", ""))
    if rid in OFF_TOPIC_IDS:
        if pdf_path.exists():
            pdf_path.unlink()
        rejected.append({
            "tag": p.get("cluster_tag", ""),
            "title": p.get("title", ""),
            "doi": p.get("doi_clean", ""),
            "year": p.get("year_int", 0),
            "reason": "Excluded after screening: off-domain (astrophysics/control/sensor/unrelated web)"
        })
        continue

    # Extract text from pages 1-2 and last page for evidence verification
    if pdf_path.exists():
        try:
            reader = PdfReader(str(pdf_path))
            p1 = (reader.pages[0].extract_text() or "").strip()
            p2 = (reader.pages[1].extract_text() or "").strip() if len(reader.pages) > 1 else ""
            plast = (reader.pages[-1].extract_text() or "").strip()
            p["extracted_p1"] = p1[:1200]
            p["extracted_p2"] = p2[:1000]
            p["extracted_last"] = plast[:1000]
        except Exception as e:
            p["extracted_p1"] = f"Extract error: {e}"
    kept.append(p)

# Re-number kept PDFs sequentially R001..R0NN? Keep existing ref_id or assign clean sequential IDs + rename files?
# Keeping clean sequential R001..R025 makes LITERATURE_EVIDENCE_MATRIX super tidy!
final_kept = []
for idx, p in enumerate(kept, 1):
    old_id = p["ref_id"]
    new_id = f"R{idx:03d}"
    old_path = Path(p["local_pdf"])
    new_name = new_id + old_path.name[len(old_id):]
    new_path = old_path.parent / new_name
    if old_path.exists() and old_path != new_path:
        old_path.rename(new_path)
    p["ref_id"] = new_id
    p["local_pdf"] = str(new_path).replace("\\", "/")
    final_kept.append(p)
    print(f"{new_id} ({p.get('year_int')}) | {p.get('title', '')[:65]} | {p.get('doi_clean') or '-'} | {p.get('pdf_pages')}p")

(META_DIR / "verified_pdfs.json").write_text(json.dumps(final_kept, indent=2, ensure_ascii=False), encoding="utf-8")
(REJECTED_DIR / "rejected_candidates.json").write_text(json.dumps(rejected, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"\nKept verified on-topic PDFs: {len(final_kept)} | Total rejected: {len(rejected)}")
