# Pure & Bold Skill Orchestration

This wrapper skill coordinates a review stack. It does not replace specialist
skills; it chooses which ones to apply and in what order.

## Minimal mandatory chain

Use this when output quality matters and the artifact is text, thesis, heading,
analysis, or professional copy:

1. `clear-writing` — rewrite toward active voice, positive form, concrete words.
2. `deslop-the-copy` — remove AI tells and negative parallelisms.
3. `writing-credibility-auditor` — flag weak reasoning, fallacies, unsupported claims.
4. `evidence-gate` — decide whether strong claims can stand.
5. `critic-agent` — score correctness, clarity, completeness, safety.
6. `reflect-critique-revise` — revise while preserving artifact type.

Expected output: revised artifact + short findings if critique was requested.

## Full 20+ skill pack routing

| Scenario | Skills | Result |
|---|---|---|
| Any important output | critic-agent, self-critique, self-review | quality score and issue list |
| High-stakes answer | multi-model-critique, peer-review | competing model critiques |
| Code review | critical-code-reviewer, iterative-code-review, task-review-workflow | severity-classified code findings |
| Design/visual review | design-critique, screenshot-ux-auditor, steve-krug-ux-audit | prioritized visual/UX fixes |
| Copy cleanup | clear-writing, deslop-the-copy | concise non-AI prose |
| Style system | writing-style-iterator, style-guide-generator | learned voice and formal guide |
| Evidence checks | evidence-gate, evidence-gap-mapper, evidence-first-research, claim-verifier, evidence-url-verifier | grounded claims and source checks |
| Counterargument pass | counter-evidence-hunter | conflicting evidence and reversal conditions |
| Credibility pass | writing-credibility-auditor | fallacies, weasel words, unsupported claims |
| UX delivery gate | ux-qa-gate, ux-baseline-check, ux-writing | usable interface copy and state coverage |

## Do not over-call

Do not run every skill for every answer. Use the smallest chain that protects the artifact:

- Headline only: clear-writing + deslop-the-copy + pure-bold gate.
- Headline plus published claim: add writing-credibility-auditor + evidence-gate.
- Research report: evidence-first-research + evidence-gap-mapper + claim-verifier + writing-credibility-auditor.
- UI screen: ux-qa-gate + ux-writing + screenshot-ux-auditor if screenshots exist.
- Critical strategy: counter-evidence-hunter + critic-agent + reflect-critique-revise.
