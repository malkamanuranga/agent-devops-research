# How to reproduce

Requirements: Windows, PowerShell, Python 3.12, Docker Desktop (running, not paused), Ollama with qwen2.5-coder:7b.

1. Check the environment:   .\harness\check_env.ps1
2. Verify the scanner:      python harness\scan.py templates\baseline   (expect 18 Trivy findings)
3. One run:                 python harness\run_agent.py task-01 C qwen2.5-coder:7b 1
4. A batch (resumable):     .\harness\batch.ps1 -Task task-01 -From 1 -To 20
5. Re-scan all runs:        python harness\rescan.py
6. Analysis:                python analysis\summarize.py ; python analysis\by_task.py ; python analysis\ci.py ; python analysis\stats.py ; python analysis\adherence.py

Notes:
- Each run takes about 3 to 7 minutes on CPU.
- Runs already present are skipped, so a stopped batch can be restarted.
- See docs/troubleshooting.md for common problems.
