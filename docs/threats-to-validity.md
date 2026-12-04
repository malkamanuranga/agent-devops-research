# Threats to validity (draft)

## Internal
- Template tuned on one scanner (Trivy) still fails Checkov checks, so tuning must use train tasks only
- Agent randomness: temperature 0.7, so many runs per condition are needed
- Prompt or harness changes between batches: every change is logged in progress-log.md

## External
- One small local model (7B); results may not transfer to stronger models
- Three small HTTP services in three languages; no databases, secrets or state
- Local Kubernetes cluster only, not a managed cloud cluster

## Construct
- Agents are not humans: no claims about human cognitive load
- Scanner findings are a proxy for security, not proof of it
- Template adherence uses simple text checks, not a full policy engine

## Conclusion validity
- Small samples early on: report confidence intervals, not only means
- Report scan failures and agent format failures separately from zero findings
