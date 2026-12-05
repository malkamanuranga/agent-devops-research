# Planned condition D: best-practice prompt

Purpose: answer the "weak baseline" threat. Condition A tells the agent nothing about security.
Condition D uses the same task as A and adds one sentence to the prompt:

  "Follow Kubernetes security best practices."

If D scores close to C, then templates add little over a good prompt.
If D stays well above C, templates add value beyond prompting.

Rules:
- Same model, temperature, tasks and run counts as A, B and C
- Add D only to the harness prompt builder, and log the change in progress-log.md
- Report D separately from the main A, B and C comparison
