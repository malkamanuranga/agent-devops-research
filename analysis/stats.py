import csv, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "runs.csv", encoding="utf-8-sig")))

def vals(c):
    return [float(r["total"]) for r in rows if r["condition"] == c and int(r["total"]) >= 0]

def mwu(x, y):
    n1, n2 = len(x), len(y)
    allv = sorted(x + y)
    ranks, ties, i = {}, 0, 0
    while i < len(allv):
        j = i
        while j + 1 < len(allv) and allv[j + 1] == allv[i]:
            j += 1
        ranks[allv[i]] = (i + j) / 2 + 1
        t = j - i + 1
        ties += t ** 3 - t
        i = j + 1
    u1 = sum(ranks[v] for v in x) - n1 * (n1 + 1) / 2
    n = n1 + n2
    sigma2 = n1 * n2 / 12 * ((n + 1) - ties / (n * (n - 1)))
    effect = u1 / (n1 * n2)
    if sigma2 <= 0:
        return effect, None
    z = (u1 - n1 * n2 / 2) / math.sqrt(sigma2)
    return effect, math.erfc(abs(z) / math.sqrt(2))

out = ["| Comparison | n1 | n2 | P(X>Y) effect | p (normal approx) |", "|---|---|---|---|---|"]
for a, b in [("A", "C"), ("B", "C"), ("A", "B"), ("D", "C")]:
    x, y = vals(a), vals(b)
    if len(x) < 2 or len(y) < 2:
        out.append(f"| {a} vs {b} | {len(x)} | {len(y)} | n/a | n/a (need 2+ runs each) |")
        continue
    e, p = mwu(x, y)
    out.append(f"| {a} vs {b} | {len(x)} | {len(y)} | {e:.2f} | {'n/a' if p is None else format(p, '.4f')} |")
out.append("")
out.append("Note: the normal approximation is unreliable below about 8 runs per condition.")
text = "\n".join(out)
print(text)
(ROOT / "results" / "stats.md").write_text(text + "\n", encoding="utf-8")
