import csv, pathlib, statistics as st
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "runs.csv", encoding="utf-8-sig")))
out = ["| Task | Condition | Runs | Mean findings | Mean config lines |", "|---|---|---|---|---|"]
for key in sorted({(r["task"], r["condition"]) for r in rows}):
    g = [r for r in rows if (r["task"], r["condition"]) == key]
    ok = [float(r["total"]) for r in g if int(r["total"]) >= 0]
    lines = [float(r["config_lines"]) for r in g]
    mf = f"{st.mean(ok):.1f}" if ok else "n/a"
    out.append(f"| {key[0]} | {key[1]} | {len(g)} | {mf} | {st.mean(lines):.1f} |")
text = "\n".join(out)
print(text)
(ROOT / "results" / "by_task.md").write_text(text + "\n", encoding="utf-8")
