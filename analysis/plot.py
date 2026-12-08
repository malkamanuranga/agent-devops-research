import csv, pathlib, statistics as st
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "runs.csv", encoding="utf-8-sig")))
conds, means, ns = [], [], []
for c in sorted({r["condition"] for r in rows}):
    v = [float(r["total"]) for r in rows if r["condition"] == c and int(r["total"]) >= 0]
    if v:
        conds.append(c); means.append(st.mean(v)); ns.append(len(v))
W, H = 480, 300
top = max(means) or 1
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif">',
     '<rect width="100%" height="100%" fill="white"/>',
     f'<text x="{W/2}" y="24" text-anchor="middle" font-size="15" font-weight="bold">Mean Trivy findings per condition</text>',
     f'<line x1="50" y1="{H-50}" x2="{W-20}" y2="{H-50}" stroke="#444"/>']
for i, (c, m, n) in enumerate(zip(conds, means, ns)):
    h = (H - 110) * m / top
    x = 70 + i * 100
    y = H - 50 - h
    s.append(f'<rect x="{x}" y="{y:.1f}" width="60" height="{h:.1f}" fill="#2c6fa8"/>')
    s.append(f'<text x="{x+30}" y="{y-6:.1f}" text-anchor="middle" font-size="13">{m:.1f}</text>')
    s.append(f'<text x="{x+30}" y="{H-32}" text-anchor="middle" font-size="13">{c} (n={n})</text>')
s.append('</svg>')
out = ROOT / "results" / "findings_by_condition.svg"
out.write_text("\n".join(s), encoding="utf-8")
print("wrote", out)
