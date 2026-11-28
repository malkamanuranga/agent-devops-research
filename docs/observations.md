# Observations (first runs, task-01, qwen2.5-coder:7b)

- Condition A and B outputs scored 18-19 Trivy findings, matching the pilot baseline.
- Condition C (secure template) scored 1 finding, down from 18.
- Sample size is 1-2 runs per condition: a pipeline test, not a result.
- Check needed: whether A and B responses are identical (same token count, 498).

## Update (task-01 C run 1)
- A and B raw responses differ, so the matching token count was a coincidence.
- C run 1 had 1 finding (KSV-0013, image tag): the agent changed the template's pinned tag back to latest.
- Idea: add a "template adherence" metric (did the agent keep the template's security fields?).
