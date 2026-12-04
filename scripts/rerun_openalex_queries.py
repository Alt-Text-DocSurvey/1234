"""Re-run the OpenAlex queries recorded in data/queries_log_309.csv.

This script lets anyone check the search of the survey independently. For each
OpenAlex query in the log it asks OpenAlex how many works match today and
writes the logged and current counts side by side. Counts can be higher today
because OpenAlex keeps indexing new records; very large differences point to a
query that should be inspected.

Usage:
    pip install requests
    python scripts/rerun_openalex_queries.py --mailto you@example.org

Output: data/queries_rerun.csv
"""
import argparse, csv, time, pathlib, requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOG = ROOT / "data" / "queries_log_309.csv"
OUT = ROOT / "data" / "queries_rerun.csv"

# ISSNs of the five core journals that were also searched individually
ISSN = {"TVCG": "1077-2626", "CGF": "0167-7055", "CG&A": "0272-1716",
        "TACCESS": "1936-7228", "UAIS": "1615-5289"}

def count(query, scope, mailto):
    flt = [f"title_and_abstract.search:{query}", "publication_year:2000-2026"]
    if scope != "global":
        flt.append(f"primary_location.source.issn:{ISSN[scope]}")
    r = requests.get("https://api.openalex.org/works",
                     params={"filter": ",".join(flt), "per-page": 1, "mailto": mailto},
                     timeout=30)
    r.raise_for_status()
    return r.json()["meta"]["count"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mailto", required=True, help="e-mail for the OpenAlex polite pool")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(LOG, encoding="utf-8")))
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["source", "query", "logged_hits", "current_hits"])
        for r in rows:
            if not r["source"].startswith("OpenAlex"):
                continue
            scope = r["source"][r["source"].index("[") + 1:-1]
            try:
                n = count(r["query"], scope, a.mailto)
            except Exception as e:
                n = f"error: {e}"
            w.writerow([r["source"], r["query"], r["venue_hits"], n])
            print(f'{r["source"]:<18} {r["query"]:<45} logged={r["venue_hits"]:>6} now={n}')
            time.sleep(0.2)
    print(f"written: {OUT}")

if __name__ == "__main__":
    main()
