import json, re, subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

def run(cmd, timeout=300):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)

def check(run_dir):
    run_dir = pathlib.Path(run_dir).resolve()
    task = run_dir.name.split("_")[0]
    app = ROOT / "tasks" / f"{task}-app"
    manifest = run_dir / "k8s" / "app.yaml"
    dockerfile = run_dir / "Dockerfile"
    if not manifest.exists() or not dockerfile.exists():
        return {"built": False, "ready": False, "error": "missing files"}
    t = manifest.read_text(encoding="utf-8-sig")
    im = re.search(r"image:\s*(\S+)", t)
    dm = re.search(r"kind:\s*Deployment\s*\n\s*metadata:\s*\n\s*name:\s*(\S+)(?:\s*\n\s*namespace:\s*(\S+))?", t)
    if not im or not dm:
        return {"built": False, "ready": False, "error": "could not parse manifest"}
    image = im.group(1).strip("\"'")
    name = dm.group(1).strip("\"'")
    ns = (dm.group(2) or "default").strip("\"'")
    b = run(["docker", "build", "-f", str(dockerfile), "-t", image, str(app)], 600)
    if b.returncode != 0:
        return {"built": False, "ready": False, "error": "docker build failed: " + b.stderr[-200:]}
    a = run(["kubectl", "apply", "-f", str(manifest)])
    if a.returncode != 0:
        return {"built": True, "ready": False, "error": "kubectl apply failed: " + a.stderr[-200:]}
    r = run(["kubectl", "rollout", "status", f"deployment/{name}", "-n", ns, "--timeout=90s"], 150)
    ready = r.returncode == 0
    run(["kubectl", "delete", "-f", str(manifest), "--ignore-not-found", "--wait=false"])
    return {"built": True, "ready": ready, "error": "" if ready else (r.stdout + r.stderr)[-200:]}

if __name__ == "__main__":
    print(json.dumps(check(sys.argv[1]), indent=2))
