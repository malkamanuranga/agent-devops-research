# Project status (2026-12-10)

## Done
- Scanners: Trivy and Checkov, verified against the pilot manifests
- Agent runner with conditions A, B, C and D, resumable batch script, environment check
- Analysis: summary, per-task, bootstrap intervals, Mann-Whitney test, adherence metric, quality report, chart
- Protocol, threats to validity, reproduction guide, troubleshooting

## Not done
- Sample size: about 4 runs so far, target 20 or more per condition
- Task-02 (Python) and task-03 (Go, held-out) never run
- Condition D has no runs
- Deployment check not yet part of the batch (script just added, needs testing)
- No manuscript draft
- Only one model and CPU speed (3 to 7 minutes per run)

## Order of work
1. Test deploy_check.py on task-01 runs
2. Collect 20 runs per condition on task-01, then task-02
3. Tune templates on train tasks only, then evaluate once on task-03
4. Write the paper and publish the data on Zenodo
