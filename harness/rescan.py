import csv, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from scan import scan

ROOT = pathlib.Path(__file__).resolve().parent.parent
csvp = ROOT / "results" / "runs.csv"
rows = list(csv.DictReader(open(csvp, encoding="utf-8-sig")))
for r in rows:
    tag = r["model"].replace(":", "-").replace("/", "-")
    d = ROOT / "results" / "runs" / f'{r["task"]}_{r["condition"]}_{tag}_{r["run"]}' / "k8s"
    if not d.exists():
        continue
    s = scan(d)
    r["total"], r["high"], r["medium"], r["low"] = s["total"], s["HIGH"], s["MEDIUM"], s["LOW"]
    print(r["task"], r["condition"], r["run"], "->", s["total"], "findings (H%d/M%d/L%d)" % (s["HIGH"], s["MEDIUM"], s["LOW"]))
with open(csvp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
