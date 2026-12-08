import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "runs.csv", encoding="utf-8-sig")))
out = ["| Condition | Runs | Format failures (files_found != 3) | Scan not run (-1) |", "|---|---|---|---|"]
for c in sorted({r["condition"] for r in rows}):
    g = [r for r in rows if r["condition"] == c]
    ff = sum(1 for r in g if int(r["files_found"]) != 3)
    sn = sum(1 for r in g if int(r["total"]) < 0)
    out.append(f"| {c} | {len(g)} | {ff} | {sn} |")
text = "\n".join(out)
print(text)
(ROOT / "results" / "quality.md").write_text(text + "\n", encoding="utf-8")
