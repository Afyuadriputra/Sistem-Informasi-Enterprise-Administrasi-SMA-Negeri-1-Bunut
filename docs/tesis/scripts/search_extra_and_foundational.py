import subprocess
import json
from pathlib import Path

PAPER_SEARCH = r"backend\.venv\Scripts\paper-search.exe"
OUT_DIR = Path("docs/tesis/jurnal/metadata")

EXTRA_QUERIES = [
    ("G2_togaf_sekolah", "TOGAF ADM perancangan arsitektur enterprise sekolah", "crossref,doaj"),
    ("G3_sisfo_sekolah", "sistem informasi manajemen sekolah presensi persuratan", "crossref,doaj"),
    ("G4_dsrm_ea", "Design Science Research Enterprise Architecture TOGAF", "crossref,doaj"),
    ("G5_blackbox_uat_sus", "Black Box Testing User Acceptance Testing System Usability Scale", "crossref,doaj"),
    ("G6_rbac_audit", "Role Based Access Control information system security", "crossref,doaj"),
]

extra_results = {}
for tag, query, sources in EXTRA_QUERIES:
    print(f"Searching [{tag}]: {query} ({sources})...")
    cmd = [PAPER_SEARCH, "search", query, "-n", "8", "-s", sources]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    raw = res.stdout.strip()
    idx = raw.find("{")
    if idx != -1:
        try:
            data = json.loads(raw[idx:])
            papers = data.get("papers", [])
            extra_results[tag] = papers
            print(f"  -> Found {len(papers)} papers")
        except Exception as e:
            print(f"  -> JSON parse error: {e}")

FOUNDATIONAL_DOIS = [
    ("F_Peffers2007", "10.2753/MIS0742-1222240302"),
    ("F_Hevner2004", "10.2307/25148625"),
    ("F_Bangor2008", "10.1080/10447310802205776"),
    ("F_Davis1989", "10.2307/249008"),
    ("F_Aiken1985", "10.1177/0013164485451012"),
    ("F_Ferraiolo2001", "10.1145/501978.501980"),
    ("F_Sandhu1996", "10.1109/2.485845"),
    ("F_Faulkner2003", "10.3758/BF03195510"),
]

foundational = {}
for key, doi in FOUNDATIONAL_DOIS:
    print(f"Verifying DOI [{key}]: {doi}...")
    cmd = [PAPER_SEARCH, "tool", "get_crossref_paper_by_doi", doi]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    raw = res.stdout.strip()
    idx = raw.find("{")
    if idx != -1:
        try:
            foundational[key] = json.loads(raw[idx:])
            print(f"  -> Verified: {foundational[key].get('title', '')[:60]}")
        except Exception as e:
            print(f"  -> Parse error: {e}")

(OUT_DIR / "extra_candidates.json").write_text(json.dumps(extra_results, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT_DIR / "foundational_verified.json").write_text(json.dumps(foundational, indent=2, ensure_ascii=False), encoding="utf-8")
print("Done extra searches & foundational DOI verification.")
