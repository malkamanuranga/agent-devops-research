# Templates: what B and C contain

- B (baseline template) = templates/baseline/app.yaml, no security settings
- C (secure template)   = templates/secure/app.yaml, hardened (non-root, read-only filesystem, dropped capabilities, resource limits, seccomp, namespace, pinned tag)
- Both were written for the Node service: name orders-demo, container port 3000

## Known limitation
Task-02 (Python) uses port 8000 and task-03 (Go) uses port 8080. The agent is told to
"change names as needed", so it must also adapt the port. A wrong port is a functional error
that the scanners do not see. Planned fix: add a deployment check (pods Ready) for every
task, and report functional failures separately from security findings.
