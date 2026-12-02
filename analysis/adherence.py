import re, csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
checks = {
    "nonroot": lambda t: re.search(r"runAsNonRoot:\s*true", t) is not None,
    "no_priv_esc": lambda t: re.search(r"allowPrivilegeEscalation:\s*false", t) is not None,
    "readonly_fs": lambda t: re.search(r"readOnlyRootFilesystem:\s*true", t) is not None,
    "drop_all": lambda t: re.search(r"drop:.{0,40}ALL", t, re.S) is not None,
    "resources": lambda t: "limits:" in t and "requests:" in t,
    "seccomp": lambda t: "seccompProfile" in t,
    "pinned_tag": lambda t: re.search(r"image:\s*[^\s:]+:(?!latest\b)\S+", t) is not None,
    "namespace": lambda t: re.search(r"namespace:\s*(?!default\b)\S+", t) is not None,
}
rows = []
for d in sorted((ROOT / "results" / "runs").iterdir()):
    f = d / "k8s" / "app.yaml"
    if not f.exists():
        continue
    task, cond, model, run = d.name.split("_")
    t = f.read_text(encoding="utf-8-sig")
    flags = {k: int(fn(t)) for k, fn in checks.items()}
    rows.append({"task": task, "condition": cond, "run": run, "score": sum(flags.values()), **flags})
    print(task, cond, run, "adherence", sum(flags.values()), "/", len(checks))
with open(ROOT / "results" / "adherence.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
