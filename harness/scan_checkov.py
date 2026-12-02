import json, subprocess, sys, pathlib

def scan_checkov(folder):
    p = pathlib.Path(folder).resolve()
    if not p.exists():
        raise SystemExit(f"Folder not found: {p}")
    cmd = ["docker", "run", "--rm", "-v", f"{p}:/src", "bridgecrew/checkov",
           "-d", "/src", "--framework", "kubernetes", "-o", "json", "--quiet"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    try:
        data = json.loads(out.stdout)
    except Exception:
        raise SystemExit("Checkov failed:\n" + out.stderr[-500:] + out.stdout[-500:])
    if isinstance(data, list):
        data = data[0]
    failed = data.get("results", {}).get("failed_checks", [])
    return {"total": len(failed), "check_ids": sorted(c["check_id"] for c in failed)}

if __name__ == "__main__":
    print(json.dumps(scan_checkov(sys.argv[1]), indent=2))
