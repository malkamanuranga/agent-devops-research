# Progress log

## 2026-11-26 to 2026-11-28
- Built the Trivy scan harness and verified it reproduces the pilot (18 vs 0 findings)
- Built the agent runner (local Ollama model qwen2.5-coder:7b, conditions A, B and C)
- First runs for task-01 saved with outputs and logs
- Found and fixed two infrastructure issues: UTF-8 BOM in task files, and a paused Docker daemon recorded as a failed scan
- Added rescan and summary scripts

## Next
- Run at least 20 repeats per condition for task-01
- Add application code for task-02 (Python) and task-03 (Go)
- Add more scanners (Checkov, KICS) and a held-out evaluation set

## 2026-12-04 to 2026-12-06
- Added Checkov as a second scanner: pilot hardened manifest fails 5 Checkov checks while Trivy reports 0
- Added train and held-out task split, adherence metric, bootstrap intervals and Mann-Whitney test
- Added resumable batch runner with Docker and Ollama environment check
- Added condition D (best-practice prompt) to the runner; no D runs yet
- Added Python and Go task apps, protocol, threats to validity and troubleshooting notes
- Next: collect 20 or more runs per condition for task-01, then task-02, keep task-03 held out
