import json
import hashlib
import re
import time
import requests
from pathlib import Path
from pypdf import PdfReader

META_DIR = Path("docs/tesis/jurnal/metadata")
PAPERS_DIR = Path("docs/tesis/jurnal/papers")
REJECTED_DIR = Path("docs/tesis/jurnal/rejected")
PAPERS_DIR.mkdir(parents=True, exist_ok=True)
REJECTED_DIR.mkdir(parents=True, exist_ok=True)

raw = json.loads((META_DIR / "raw_candidates.json").read_text(encoding="utf-8"))
extra = json.loads((META_DIR / "extra_candidates.json").read_text(encoding="utf-8"))
foundational = json.loads((META_DIR / "foundational_verified.json").read_text(encoding="utf-8"))

# Keywords to include vs exclude
INCLUDE_KW = [
    "school", "sekolah", "education", "pendidikan", "academic", "akademik",
    "enterprise architecture", "arsitektur enterprise", "togaf", "design science",
    "dsrm", "information system", "sistem informasi", "usability", "system usability scale",
    "user acceptance", "black box", "workflow", "administrative", "administrasi",
    "data integration", "interoperability", "data consistency", "rbac", "role-based",
    "role based", "presensi", "persuratan", "dapodik", "blueprint"
]
EXCLUDE_KW = [
    "broiler", "carfilzomib", "haematol", "cancer", "clinical", "snomed", "geobim",
    "dark energy", "byzantine", "remote sensing", "carbon budget", "library", "perpus",
    "tourism", "medical", "health", "drug stock", "brain-it", "threads application",
    "es kristal", "water billing", "cultural heritage", "cidoc", "parahita"
]

seen_keys = set()
screened = []
rejected_list = []

def add_candidate(tag, p):
    title = (p.get("title") or "").replace("\n", " ").strip()
    if not title:
        return
    t_low = title.lower()
    doi = (p.get("doi") or "").strip().lower()
    if doi.startswith("https://doi.org/"):
        doi = doi.replace("https://doi.org/", "")
    key = doi or t_low[:60]
    if key in seen_keys:
        return
    seen_keys.add(key)

    yr_str = (p.get("published_date") or "")[:4]
    try:
        yr = int(yr_str)
    except Exception:
        yr = 0

    if any(ex in t_low for ex in EXCLUDE_KW):
        rejected_list.append({"tag": tag, "title": title, "doi": doi, "year": yr, "reason": "Off-domain topic"})
        return

    if not any(inc in t_low for inc in INCLUDE_KW):
        rejected_list.append({"tag": tag, "title": title, "doi": doi, "year": yr, "reason": "Insufficient keyword relevance"})
        return

    # Year filter: prioritize >= 2019 for empirical, or foundational
    if yr > 0 and yr < 2018 and not tag.startswith("F_"):
        rejected_list.append({"tag": tag, "title": title, "doi": doi, "year": yr, "reason": f"Published before 2018 ({yr})"})
        return

    p_copy = dict(p)
    p_copy["cluster_tag"] = tag
    p_copy["year_int"] = yr
    p_copy["doi_clean"] = doi
    screened.append(p_copy)

for tag, papers in list(raw.items()) + list(extra.items()):
    for p in papers:
        add_candidate(tag, p)

print(f"Total unique screened candidates: {len(screened)} | Rejected during screening: {len(rejected_list)}")

# Try downloading PDFs for screened candidates that have pdf_url or arXiv/DOAJ links
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AcademicThesisResearch/1.0"}
downloaded = []
no_pdf = []

def sanitize_slug(s, max_len=32):
    s = re.sub(r"[^a-zA-Z0-9]+", "_", s).strip("_")
    return s[:max_len]

def try_download_pdf(url, dest_path):
    if not url:
        return False, "No URL"
    try:
        r = requests.get(url, headers=HEADERS, timeout=20, allow_redirects=True)
        if r.status_code != 200:
            return False, f"HTTP {r.status_code}"
        content = r.content
        if not content.startswith(b"%PDF-"):
            return False, f"Not PDF magic bytes (starts with {content[:20]!r})"
        dest_path.write_bytes(content)
        reader = PdfReader(str(dest_path))
        num_pages = len(reader.pages)
        if num_pages < 2:
            dest_path.unlink(missing_ok=True)
            return False, f"Too few pages ({num_pages})"
        first_text = (reader.pages[0].extract_text() or "").strip()
        return True, {"pages": num_pages, "sha256": hashlib.sha256(content).hexdigest(), "snippet": first_text[:300]}
    except Exception as e:
        if dest_path.exists():
            dest_path.unlink(missing_ok=True)
        return False, str(e)[:120]

idx_counter = 1
for p in screened:
    pdf_url = (p.get("pdf_url") or "").strip()
    url = (p.get("url") or "").strip()
    # If arXiv abs URL, convert to pdf
    if "arxiv.org/abs/" in url and not pdf_url:
        pdf_url = url.replace("arxiv.org/abs/", "arxiv.org/pdf/") + ".pdf"
    if "arxiv.org/abs/" in pdf_url:
        pdf_url = pdf_url.replace("arxiv.org/abs/", "arxiv.org/pdf/") + ".pdf"

    authors = p.get("authors") or "Unknown"
    first_author = authors.split(",")[0].split(";")[0].strip().split()[-1] if authors else "Anon"
    yr = p["year_int"] or "ND"
    short_title = sanitize_slug(p.get("title", "Paper"), 28)
    ref_id = f"R{idx_counter:03d}"
    fname = f"{ref_id}_{yr}_{sanitize_slug(first_author, 15)}_{short_title}.pdf"
    dest = PAPERS_DIR / fname

    ok, info = try_download_pdf(pdf_url, dest)
    if ok:
        p["ref_id"] = ref_id
        p["local_pdf"] = str(dest).replace("\\", "/")
        p["pdf_pages"] = info["pages"]
        p["sha256"] = info["sha256"]
        p["first_page_snippet"] = info["snippet"]
        downloaded.append(p)
        idx_counter += 1
        print(f"[OK] {ref_id} ({yr}) {p['title'][:55]} -> {info['pages']}p")
    else:
        p["pdf_fail_reason"] = info
        no_pdf.append(p)
        print(f"[NO_PDF] ({yr}) {p['title'][:55]} -> {info}")

(META_DIR / "screened_with_pdf.json").write_text(json.dumps(downloaded, indent=2, ensure_ascii=False), encoding="utf-8")
(META_DIR / "screened_no_pdf.json").write_text(json.dumps(no_pdf, indent=2, ensure_ascii=False), encoding="utf-8")
(REJECTED_DIR / "rejected_candidates.json").write_text(json.dumps(rejected_list, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"\nSUMMARY: Downloaded & verified PDFs: {len(downloaded)} | Screened without direct PDF: {len(no_pdf)} | Rejected: {len(rejected_list)}")
