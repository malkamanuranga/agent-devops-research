# Experiment protocol (draft v1)

## Setup
- Agent: local LLM through Ollama (qwen2.5-coder:7b), temperature 0.7
- Conditions: A (from scratch), B (baseline template), C (secure template)
- Tasks: task-01 Node, task-02 Python (train); task-03 Go (held-out)
- Runs: at least 20 per task and condition

## Measures per run
- Trivy findings (total, HIGH, MEDIUM, LOW) and check IDs
- Template adherence (8 security fields, analysis/adherence.py)
- Config lines written, seconds, tokens
- Scan failure recorded separately from zero findings

## Rules
- Do not edit templates after seeing held-out results
- Record every prompt or harness change in docs/progress-log.md
- Keep failed runs in the data

## Planned analysis
- Mean and 95% confidence interval per condition
- Mann-Whitney U test, B vs C and A vs C, with effect size
- Report scan failures and agent format failures separately
