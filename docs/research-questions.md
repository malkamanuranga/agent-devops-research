# Research questions

RQ1. Do secure-by-default templates raise the deployment success rate of LLM coding agents?
RQ2. Do they reduce misconfigurations reported by several independent scanners?
RQ3. Do they reduce agent effort (steps, tokens, time, config lines written)?
RQ4. Do the effects hold on held-out applications and held-out scanners?

## Conditions
- A: agent writes everything from scratch
- B: agent starts from a baseline template
- C: agent starts from the secure-by-default template

## Threats to validity (planned handling)
- Teaching to the test: tune on training apps, evaluate on held-out apps and scanners
- Randomness: many repeated runs per condition, with confidence intervals
- Weak baseline: add a "follow security best practices" prompt condition
- Agents are not humans: no claims about human cognitive load
