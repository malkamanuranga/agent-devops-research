# agent-devops-research

Evaluating secure-by-default deployment templates with LLM coding agents acting as simulated developers.
Follow-up to a published pilot: https://doi.org/10.5281/zenodo.24526784

## Design
- Conditions: A (from scratch), B (baseline template), C (secure template)
- Tasks: Node and Python (train), Go (held-out)
- Scanners: Trivy and Checkov
- Measures: scanner findings, template adherence, config lines, time, tokens

## Layout
- tasks/      task specs and application code, train and held-out split
- templates/  baseline and secure starting manifests
- harness/    scanners, agent runner, resumable batch script
- analysis/   summary table, adherence metric, bootstrap confidence intervals
- results/    raw run outputs, runs.csv and summary tables
- docs/       research questions, protocol, threats to validity, progress log

## Status
Pipeline works end to end. First pilot runs show Trivy findings of about 18 for A and B and 1 for C.
Checkov still reports 5 failures on the pilot hardened manifest, so a single scanner is not enough.
Next: 20 or more runs per condition and a held-out evaluation.

## Current result (pilot runs, small n)
![Mean Trivy findings per condition](results/findings_by_condition.svg)

Regenerate with: python analysis\plot.py. More tables are in results/ (summary, by task, intervals, stats, quality).
