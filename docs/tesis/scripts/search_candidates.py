import subprocess
import json
import sys
from pathlib import Path

PAPER_SEARCH = r"backend\.venv\Scripts\paper-search.exe"
OUT_DIR = Path("docs/tesis/jurnal/metadata")
OUT_DIR.mkdir(parents=True, exist_ok=True)

QUERIES = [
    ("A1_school_mis", "school management information system administration", "crossref,doaj,arxiv"),
    ("A2_edu_eis", "enterprise information system education school", "crossref,doaj"),
    ("B1_togaf_edu", "TOGAF ADM enterprise architecture school university", "crossref,doaj"),
    ("B2_ea_blueprint", "enterprise architecture blueprint academic information system", "crossref,doaj"),
    ("C1_dsrm_is", "design science research methodology information systems artifact", "crossref,arxiv,doaj"),
    ("D1_is_integration", "information systems integration data consistency interoperability", "crossref,doaj,arxiv"),
    ("E1_admin_efficiency", "workflow automation administrative efficiency business process", "crossref,doaj"),
    ("F1_sus_uat", "System Usability Scale User Acceptance Testing information system", "crossref,doaj"),
    ("G1_ea_prototype_eval", "enterprise architecture TOGAF prototype evaluation Indonesia", "crossref,doaj"),
]

all_results = {}
for tag, query, sources in QUERIES:
    print(f"Searching [{tag}]: {query} ({sources})...")
    cmd = [PAPER_SEARCH, "search", query, "-n", "6", "-s", sources]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    raw = res.stdout.strip()
    # Find JSON start '{'
    idx = raw.find("{")
    if idx != -1:
        try:
            data = json.loads(raw[idx:])
            papers = data.get("papers", [])
            all_results[tag] = papers
            print(f"  -> Found {len(papers)} papers")
        except Exception as e:
            print(f"  -> JSON parse error: {e}")
    else:
        print(f"  -> No JSON output. Stderr: {res.stderr[:200]}")

out_file = OUT_DIR / "raw_candidates.json"
out_file.write_text(json.dumps(all_results, indent=2, ensure_ascii=False), encoding="utf-8")
total = sum(len(v) for v in all_results.values())
print(f"\nSaved {total} raw candidate entries to {out_file}")
