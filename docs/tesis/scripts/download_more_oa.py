import subprocess
import json
import hashlib
import re
import requests
from pathlib import Path
from pypdf import PdfReader

PAPER_SEARCH = r"backend\.venv\Scripts\paper-search.exe"
META_DIR = Path("docs/tesis/jurnal/metadata")
PAPERS_DIR = Path("docs/tesis/jurnal/papers")

downloaded = json.loads((META_DIR / "screened_with_pdf.json").read_text(encoding="utf-8"))
seen_titles = {(p.get("title") or "").lower()[:60] for p in downloaded}
idx_counter = len(downloaded) + 1

EXTRA_SEARCHES = [
    ("C2_dsrm_core", "Design Science Research Methodology Peffers information systems", "core,arxiv"),
    ("D2_rbac_core", "Role-Based Access Control enterprise information system", "core,arxiv"),
    ("E2_school_is_core", "school administration information system attendance efficiency", "core,doaj"),
    ("F2_sus_core", "System Usability Scale evaluation web application", "core,arxiv"),
    ("G7_togaf_ojs", "TOGAF ADM sistem informasi akademik sekolah", "crossref"),
    ("G8_presensi_ojs", "sistem informasi presensi siswa berbasis web black box", "crossref"),
]

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AcademicThesisResearch/1.0"}

def sanitize_slug(s, max_len=28):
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
            return False, "Not PDF"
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
        return False, str(e)[:100]

EXCLUDE_KW = ["broiler", "cancer", "clinical", "medical", "covid", "palm oil", "es kristal", "water billing", "gaming", "robot", "astronomy", "solar"]

new_count = 0
for tag, query, sources in EXTRA_SEARCHES:
    print(f"Searching [{tag}]...")
    cmd = [PAPER_SEARCH, "search", query, "-n", "6", "-s", sources]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    raw = res.stdout.strip()
    idx = raw.find("{")
    if idx == -1:
        continue
    try:
        papers = json.loads(raw[idx:]).get("papers", [])
    except Exception:
        continue
    for p in papers:
        title = (p.get("title") or "").replace("\n", " ").strip()
        if not title or title.lower()[:60] in seen_titles:
            continue
        if any(ex in title.lower() for ex in EXCLUDE_KW):
            continue
        pdf_url = (p.get("pdf_url") or "").strip()
        url = (p.get("url") or "").strip()
        if "arxiv.org/abs/" in url and not pdf_url:
            pdf_url = url.replace("arxiv.org/abs/", "arxiv.org/pdf/") + ".pdf"
        if not pdf_url:
            continue

        authors = p.get("authors") or "Unknown"
        first_author = authors.split(",")[0].split(";")[0].strip().split()[-1] if authors else "Anon"
        yr = (p.get("published_date") or "")[:4] or "ND"
        ref_id = f"R{idx_counter:03d}"
        fname = f"{ref_id}_{yr}_{sanitize_slug(first_author, 15)}_{sanitize_slug(title, 28)}.pdf"
        dest = PAPERS_DIR / fname
        ok, info = try_download_pdf(pdf_url, dest)
        if ok:
            seen_titles.add(title.lower()[:60])
            p["ref_id"] = ref_id
            p["cluster_tag"] = tag
            p["year_int"] = int(yr) if yr.isdigit() else 0
            p["doi_clean"] = (p.get("doi") or "").replace("https://doi.org/", "").strip().lower()
            p["local_pdf"] = str(dest).replace("\\", "/")
            p["pdf_pages"] = info["pages"]
            p["sha256"] = info["sha256"]
            p["first_page_snippet"] = info["snippet"]
            downloaded.append(p)
            idx_counter += 1
            new_count += 1
            print(f"  [OK] {ref_id} ({yr}) {title[:55]} -> {info['pages']}p")

(META_DIR / "screened_with_pdf.json").write_text(json.dumps(downloaded, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"\nAdded {new_count} new verified PDFs. Total verified PDFs: {len(downloaded)}")
