import csv, pathlib, statistics as st
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "runs.csv", encoding="utf-8-sig")))
out = ["| Condition | Runs | Scan failed | Mean findings | Mean HIGH | Mean config lines | Mean seconds |", "|---|---|---|---|---|---|---|"]
for c in sorted({r["condition"] for r in rows}):
    g = [r for r in rows if r["condition"] == c]
    ok = [r for r in g if int(r["total"]) >= 0]
    m = lambda k, L: round(st.mean(float(r[k]) for r in L), 1) if L else "n/a"
    out.append(f'| {c} | {len(g)} | {len(g)-len(ok)} | {m("total", ok)} | {m("high", ok)} | {m("config_lines", g)} | {m("seconds", g)} |')
text = "\n".join(out)
print(text)
(ROOT / "results" / "summary.md").write_text(text + "\n", encoding="utf-8")
