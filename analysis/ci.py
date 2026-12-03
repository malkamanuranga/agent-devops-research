import csv, random, pathlib, statistics as st
random.seed(42)
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "runs.csv", encoding="utf-8-sig")))
out = ["| Condition | n | Mean findings | 95% bootstrap CI |", "|---|---|---|---|"]
for c in sorted({r["condition"] for r in rows}):
    v = [float(r["total"]) for r in rows if r["condition"] == c and int(r["total"]) >= 0]
    if not v:
        continue
    means = sorted(st.mean(random.choices(v, k=len(v))) for _ in range(2000))
    lo, hi = means[int(0.025 * 2000)], means[int(0.975 * 2000)]
    out.append(f"| {c} | {len(v)} | {st.mean(v):.2f} | [{lo:.2f}, {hi:.2f}] |")
text = "\n".join(out)
print(text)
(ROOT / "results" / "ci.md").write_text(text + "\n", encoding="utf-8")
