# Troubleshooting (problems met so far)

| Problem | Cause | Fix |
|---|---|---|
| Unexpected UTF-8 BOM reading JSON | Windows PowerShell adds a BOM with -Encoding utf8 | Write files with -Encoding ascii, or read with utf-8-sig |
| Scan result -1 | Docker Desktop paused, so Trivy could not run | Resume Docker, run harness/rescan.py |
| Connection refused on port 11434 | Ollama not running | Open the Ollama app, then run harness/check_env.ps1 |
| Prompt looks stuck for minutes | Local 7B model on CPU is slow (3 to 7 minutes per run) | Wait, do not press Ctrl+C |
| ollama command not found | PATH not refreshed after install | Open a new PowerShell window or use the full path |
| Commands fail with "-replace was unexpected" | Accidentally inside cmd.exe | Type exit to return to PowerShell |
