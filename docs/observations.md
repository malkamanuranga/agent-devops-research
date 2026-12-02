# Observations (first runs, task-01, qwen2.5-coder:7b)

- Condition A and B outputs scored 18-19 Trivy findings, matching the pilot baseline.
- Condition C (secure template) scored 1 finding, down from 18.
- Sample size is 1-2 runs per condition: a pipeline test, not a result.
- Check needed: whether A and B responses are identical (same token count, 498).

## Update (task-01 C run 1)
- A and B raw responses differ, so the matching token count was a coincidence.
- C run 1 had 1 finding (KSV-0013, image tag): the agent changed the template's pinned tag back to latest.
- Idea: add a "template adherence" metric (did the agent keep the template's security fields?).

## Second scanner (Checkov), manifests from the pilot
- Baseline manifest: 21 failed Checkov checks (Trivy: 18)
- Hardened manifest (Template v2): 5 failed Checkov checks (Trivy: 0)
- Remaining Checkov IDs on v2: CKV2_K8S_6, CKV_K8S_8, CKV_K8S_15, CKV_K8S_38, CKV_K8S_43
- Interpretation: Trivy 0 does not mean secure. The template was tuned to Trivy and still fails other checks.
- Next: look up each ID in Checkov docs, improve template on train tasks only, re-evaluate on held-out task.
