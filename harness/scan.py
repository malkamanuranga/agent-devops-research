import json, subprocess, sys, pathlib

def scan(folder):
    p = pathlib.Path(folder).resolve()
    if not p.exists():
        raise SystemExit(f"Folder not found: {p}")
    files = [f.name for f in p.iterdir() if f.is_file()]
    if not files:
        raise SystemExit(f"No files in: {p}")
    cmd = ["docker", "run", "--rm", "-v", f"{p}:/src",
           "aquasec/trivy", "config", "--format", "json", "/src"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit("Trivy failed:\n" + out.stderr)
    data = json.loads(out.stdout)
    counts = {"HIGH": 0, "MEDIUM": 0, "LOW": 0, "CRITICAL": 0, "UNKNOWN": 0}
    ids = []
    for res in data.get("Results", []) or []:
        for m in res.get("Misconfigurations", []) or []:
            counts[m["Severity"]] += 1
            ids.append(m["ID"])
    return {"files_scanned": files, "total": sum(counts.values()), **counts, "check_ids": sorted(ids)}

if __name__ == "__main__":
    print(json.dumps(scan(sys.argv[1]), indent=2))
