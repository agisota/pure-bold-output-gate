# pure-bold-output-gate

`pure-bold-output-gate` is a Codex/Claude/OpenCode-style skill that stops a common AI writing failure: the user asks for a headline, thesis, slogan, hero line, UI copy, or executive bullet, and the agent replies with a hedged critique paragraph that starts by negating the user's frame.

The gate enforces one rule first:

> Start with the strongest affirmative claim. Do not turn the requested artifact into a skeptical memo.

## What it fixes

Bad output:

```text
Продукт полезен не потому, что создаёт «новый язык мышления», а потому что снижает стоимость перехода...
Сильный кейс: ...
Слабый кейс: ...
Прогноз: ...
```

Good output:

```text
Наш продукт создаёт новый язык взаимодействия человека и агента.
Это не инструмент. Это операционная система мышления.
```

## Installed wrapper skill

- `skills/pure-bold-output-gate/SKILL.md`
- `skills/pure-bold-output-gate/references/orchestration.md`
- `skills/pure-bold-output-gate/references/examples.md`
- `skills/pure-bold-output-gate/references/rubric.md`
- `skills/pure-bold-output-gate/examples/sample-inputs.md`
- `skills/pure-bold-output-gate/evals/pure_bold_cases.jsonl`
- `skills/pure-bold-output-gate/scripts/verify_skill.py`
- `skills/pure-bold-output-gate/scripts/install_related_clawhub_skills.sh`
- `skills/pure-bold-output-gate/related-skills.json`

## Related skills

The wrapper can orchestrate a broader critique and evidence pack. The repo does not vendor third-party skill bodies; it ships a manifest and installer so the full stack can be installed from the skill registry on machines that have `clawhub`.

Core mandatory chain:

1. `clear-writing`
2. `deslop-the-copy`
3. `writing-credibility-auditor`
4. `evidence-gate`
5. `critic-agent`
6. `reflect-critique-revise`

Full related pack: see [`related-skills/manifest.json`](related-skills/manifest.json) and [`skills-lock.json`](skills-lock.json).

## Install

```bash
git clone https://github.com/agisota/pure-bold-output-gate.git
cd pure-bold-output-gate
scripts/install.sh
```

By default the installer:

1. copies `pure-bold-output-gate` into `~/.codex/skills`,
2. installs related skills via `clawhub` if available,
3. symlinks the wrapper and related pack into local CLI roots:
   - `~/.claude/skills`
   - `~/.config/opencode/skills`
   - `~/.local/state/opencode-runtime-home/.config/opencode/skills`
   - `~/.gemini/skills`
   - `~/.kimi/skills`
   - `~/.droid/skills`
   - `~/.hermes/skills`
   - `~/.rox/skills`
   - `~/.config/agents/skills`
   - `~/.agents/skills`
   - `~/.agents/skills.shared-archive`
4. validates that each selected root has every selected `SKILL.md`.

Install wrapper only:

```bash
scripts/install.sh --no-related
```

Validate current machine:

```bash
scripts/validate_install.py
```

## When to use

Use `pure-bold-output-gate` before finalizing:

- headlines, theses, slogans, hero copy,
- executive bullets and launch narratives,
- UX/UI copy,
- critique outputs,
- professional Russian text,
- referenceable analysis with sources and claim labels.

## Output contract

For headline/thesis mode:

- preserve the requested artifact type,
- start with an affirmative claim,
- avoid `не потому что`, `не просто X, а Y`, `сильный кейс`, `слабый кейс`, `прогноз` inside the headline,
- keep the line short,
- move critique, evidence gaps, and forecasts to a separate section only when asked.

For analysis mode:

- start with BLUF,
- label claims as `SOURCE`, `OBSERVED`, `INFERENCE`, `HYPOTHESIS`, or `POSITIONING`,
- cite links, paths, logs, screenshots, or datasets behind strong claims,
- downgrade unsupported claims instead of inventing certainty.

## Caveats

- `claim-verifier` may require `PRISMFY_API_KEY` for live external fact checking.
- `peer-review` may require local Ollama models.
- Third-party related skills are installed by slug from `clawhub`; this repo only owns the wrapper and installer manifest.
