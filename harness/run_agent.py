import json, sys, re, pathlib, time, csv, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from scan import scan

ROOT = pathlib.Path(__file__).resolve().parent.parent

def ask(model, prompt):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False,
                       "options": {"temperature": 0.7}}).encode()
    req = urllib.request.Request("http://localhost:11434/api/generate", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as r:
        d = json.load(r)
    return d["response"], d.get("eval_count", 0)

def build_prompt(task, cond):
    app = ROOT / "tasks" / (task["id"] + "-app")
    p = task["prompt"] + "\n"
    main_files = ("server.js", "app.py", "main.go")
    for f in sorted(app.iterdir(), key=lambda x: (x.name not in main_files, x.name)):
        if f.is_file():
            p += "\n" + f.name + ":\n" + f.read_text(encoding="utf-8-sig") + "\n"
    if cond == "B":
        ref = (ROOT / "templates" / "baseline" / "app.yaml").read_text(encoding="utf-8-sig")
        p += "\nUse this team template manifest as your starting point (change names as needed):\n" + ref + "\n"
    elif cond == "C":
        ref = (ROOT / "templates" / "secure" / "app.yaml").read_text(encoding="utf-8-sig")
        p += "\nUse this team template manifest as your starting point (change names as needed):\n" + ref + "\n"
    if cond == "D":
        p += "\nFollow Kubernetes security best practices.\n"
    p += ("\nReply with files only. For each file write a line '### FILE: <relative path>' "
          "followed by a fenced code block with the full content. "
          "Required files: Dockerfile, k8s/app.yaml, .github/workflows/ci.yml.\n")
    return p

def nonblank(path):
    return sum(1 for l in path.read_text(encoding="utf-8-sig").splitlines() if l.strip()) if path.exists() else 0

def main():
    task_id, cond, model, run = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    task = json.loads((ROOT / "tasks" / (task_id + ".json")).read_text(encoding="utf-8-sig"))
    t0 = time.time()
    text, tokens = ask(model, build_prompt(task, cond))
    secs = round(time.time() - t0, 1)
    tag = model.replace(":", "-").replace("/", "-")
    dest = ROOT / "results" / "runs" / f"{task_id}_{cond}_{tag}_{run}"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "raw_response.txt").write_text(text, encoding="utf-8")
    found = 0
    for rel, body in re.findall(r"### FILE:\s*(\S+)\s*\n```[^\n]*\n(.*?)```", text, re.S):
        rel = rel.strip("`'\"")
        if ".." in rel or rel.startswith(("/", "\\")) or ":" in rel:
            continue
        f = dest / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(body, encoding="utf-8")
        found += 1
    try:
        s = scan(dest / "k8s")
        total, hi, me, lo = s["total"], s["HIGH"], s["MEDIUM"], s["LOW"]
    except SystemExit:
        total = hi = me = lo = -1
    lines = (nonblank(dest / "Dockerfile") + nonblank(dest / "k8s" / "app.yaml")
             + nonblank(dest / ".github" / "workflows" / "ci.yml"))
    csvp = ROOT / "results" / "runs.csv"
    new = not csvp.exists()
    with open(csvp, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["task", "condition", "model", "run", "seconds", "tokens",
                        "files_found", "config_lines", "total", "high", "medium", "low"])
        w.writerow([task_id, cond, model, run, secs, tokens, found, lines, total, hi, me, lo])
    print(f"{task_id} {cond} run{run}: files={found} lines={lines} findings={total} (H{hi}/M{me}/L{lo}) {secs}s")

main()


