---
name: pure-bold-output-gate
description: >-
  Enforces a Pure & Bold output gate for AI-generated text, headlines, theses,
  analysis, UX copy, UI copy, and critique workflows. Use before finalizing any
  important written artifact; when the user asks for a strong headline, thesis,
  positioning, critique, deslop, professional Russian copy, evidence-backed
  analysis, referenceable writing, UX/UI review, or when output risks starting
  with a negation instead of an affirmative claim. Prevents AI slop where a
  requested headline is replaced by a skeptical analysis paragraph. Orchestrates
  clear-writing, deslop-the-copy, writing-credibility-auditor, evidence-gate,
  critic-agent, reflect-critique-revise, plus optional review/UX/evidence skills.
version: 1.0.0
license: MIT-0
tags:
  - writing
  - critique
  - review
  - anti-slop
  - russian
  - ux-writing
  - evidence
  - style-gate
---

# Pure & Bold Output Gate

This skill prevents a common AI failure: the user asks for a **headline**,
**thesis**, or **positioning line**, and the model responds with a hedged,
negative, consultant-style analysis paragraph.

The rule is simple:

> **If the artifact is a headline, thesis, slogan, core message, hero line, UI
> line, or executive bullet, lead with the strongest affirmative statement. Do
> not start by denying the user's frame. Do not replace the artifact with a
> critique memo.**
>
> Rule phrase for validators: **Do not start by denying.**

## Prime Directive

Preserve the requested artifact type.

- If the user asks for a headline, produce headline candidates.
- If the user asks for a thesis, produce thesis candidates.
- If the user asks for a critique, critique the artifact without destroying the
  artifact's intended job.
- If the user asks for analysis, provide evidence-backed analysis.
- If the user asks for UX/UI review, inspect the screen/flow/copy as a product
  surface, not as generic prose.

**Review mode must not overwrite artifact mode.** A critic may improve a
headline, but must not turn it into a risk memo unless the user explicitly asks
for a risk memo.

## Mandatory Classification Step

Before drafting or reviewing, classify the artifact:

| Artifact type | Primary job | Gate behavior |
|---|---|---|
| `headline` | Make one memorable claim | Positive, short, no caveat lead |
| `thesis` | State the core idea | Affirmative claim, one main axis |
| `slogan` | Compress identity | Minimal words, high memorability |
| `executive-bullet` | Drive decision | BLUF, concrete, no throat-clearing |
| `analysis` | Explain and support | Claims labeled by evidence quality |
| `research-summary` | Synthesize sources | Citations/evidence behind claims |
| `UX-copy` | Help user act | Clear action, state-aware, low jargon |
| `UI-screen` | Enable task completion | UX gate, states, hierarchy, affordances |
| `design-critique` | Improve surface | Prioritized findings + fixes |
| `plan` | Sequence action | Risks, owners, verification, rollback |
| `critique` | Improve output | Findings + rewrite plan, not replacement slop |

If the artifact is mixed, split the answer into labeled sections. Never blend a
headline and its critique into the same paragraph.

## Non-Negotiable Rules for Headlines, Theses, Slogans, and Hero Copy

### 1. Start with affirmation

Good opening forms:

- `Наш продукт создаёт ...`
- `Мы превращаем ...`
- `Это ...`
- `Пользователь получает ...`
- `Система делает ...`

Forbidden opening forms for headline/thesis mode:

- `Не потому что ...`
- `Это не X, а Y ...`
- `Сильный кейс: ...`
- `Слабый кейс: ...`
- `Если это верно ...`
- `Прогноз: ...`
- `Возможно ...`
- `Стоит отметить ...`
- `Важно понимать ...`
- `Нельзя сказать, что ...`

### 2. One idea per line

A headline is not a paragraph. A thesis is not a mini-report.

Bad:

> Продукт полезен не потому, что создаёт новый язык мышления, а потому что
> снижает стоимость перехода от размытой цели к проверяемому агентному
> действию. Сильный кейс: пользователь формулирует намерение...

Good:

> Наш продукт создаёт новый язык взаимодействия человека и агента.
>
> Это не инструмент. Это операционная система мышления.

Better if the user wants sharper, less abstract:

> Мы превращаем намерение в проверяемое агентное действие.
>
> Пользователь говорит цель. Система строит план, запускает runtime и сохраняет
> доказательства.

### 3. No skeptical memo inside the artifact

Do not include retention forecasts, weak-case analysis, market caveats, or
kill-criteria inside a headline unless the requested artifact is explicitly a
strategy memo.

### 4. Positive form beats negative contrast

Avoid the crutch `не X, а Y`. It is allowed only when contrast is the user's
explicit rhetorical device and the line still remains short.

Weak:

> Это не чат, а workflow-runtime.

Stronger:

> Это runtime для проверяемых агентных действий.

### 5. Use Russian-first language

Keep product names, APIs, CLI names, and established technical terms in English.
For everything else, prefer Russian.

Avoid unnecessary anglicisms:

| Avoid | Prefer |
|---|---|
| workflow | сценарий / рабочий запуск / процесс |
| evidence trail | след доказательств / журнал доказательств |
| retention | удержание |
| frame | рамка / позиционирование |
| runtime | среда выполнения, if not a product/runtime term |
| generic | безликий / общий |
| slop | мусор / AI-слоп when naming the failure mode |

Use abbreviations only after first expansion unless the audience obviously knows
them. `UX`, `UI`, `API`, `CLI` are acceptable technical identifiers.

## Pure & Bold Style Definition

Pure & Bold means:

1. **Direct**: the sentence says the thing, not the preface to the thing.
2. **Affirmative**: lead with what is true, not what is not true.
3. **Concrete**: nouns and verbs beat abstractions.
4. **Short where it matters**: headlines are compressed; analysis can be longer.
5. **Evidence-aware**: strong claims either have backing or are labeled as
   positioning/hypothesis.
6. **Professionally human**: no fake gravitas, no empty jargon, no AI cadence.
7. **Russian-first**: English only when it is the exact term of art or name.

## AI-Slop Patterns to Block

Block or rewrite these patterns:

- `Не просто X, а Y`
- `Не потому что X, а потому что Y`
- `В современном мире...`
- `В эпоху стремительных изменений...`
- `Данный продукт является...`
- `Переосмысливает ландшафт...`
- `Уникальная синергия...`
- `Комплексное решение...`
- `Позволяет пользователям эффективно...`
- `Стоит отметить, что...`
- `Важно подчеркнуть, что...`
- `Сильный кейс / слабый кейс` inside copy requested as headline
- Forecasts inside taglines
- Hedging before the first useful claim
- Three-item lists where the third item is filler
- Vague authority: `эксперты считают`, `исследования показывают` without source
- Statistics without date, unit, denominator, source, and context

## Referenceability Gate

For analysis, research summaries, strategic conclusions, and professional
reports, each important claim must be classified:

| Label | Meaning | Required handling |
|---|---|---|
| `SOURCE` | Backed by a cited source | Include link/path/source id |
| `OBSERVED` | Seen in local file, UI, log, screenshot, dataset | Include exact evidence surface |
| `INFERENCE` | Reasoned from evidence | State assumptions and confidence |
| `HYPOTHESIS` | Plausible but not proven | Move to verification plan |
| `POSITIONING` | Deliberate brand claim | Do not pretend it is empirical fact |

Never convert positioning into fake factual proof. If a line is a brand claim,
label and polish it as a brand claim.

## Mandatory Six-Skill Chain

When the output is important and these skills are available, apply at least this
chain before final delivery:

1. **`clear-writing`**: make the prose direct, active, concise, and positive.
2. **`deslop-the-copy`**: remove AI tells, negative parallelisms, puffery, and
   generic ChatGPT cadence.
3. **`writing-credibility-auditor`**: flag unsupported claims, logical gaps,
   weasel words, and misleading statistics.
4. **`evidence-gate`**: decide whether strong claims have enough evidence or
   must be downgraded to hypothesis/positioning.
5. **`critic-agent`**: score the output for correctness, clarity,
   completeness, and safety; extract actionable improvements.
6. **`reflect-critique-revise`**: revise once using the findings, preserving
   the original artifact type.

If one of these skills is missing, continue with the gate logic and report the
missing skill as a degraded check only when the user asked for installation or
audit evidence. Do not interrupt ordinary writing with a dependency complaint.

## Optional Skill Routing Matrix

Use the broader installed pack when the artifact demands it:

| Need | Skill(s) to call | Expected result |
|---|---|---|
| Independent quality score | `critic-agent`, `self-review` | Numeric/structured output quality gate |
| Deep self-improvement loop | `self-critique`, `reflect-critique-revise` | Critique summary + revised artifact |
| Multi-model disagreement | `multi-model-critique`, `peer-review` | Blind-spot reduction and consensus flags |
| Code/PR critique | `critical-code-reviewer`, `iterative-code-review`, `task-review-workflow` | Blocking/required/suggestion findings |
| Design taste critique | `design-critique` | Prioritized visual/design fixes |
| AI-sounding copy | `deslop-the-copy`, `clear-writing` | Human, direct, non-generic text |
| User-specific voice | `writing-style-iterator`, `style-guide-generator` | Style memory / explicit style guide |
| Evidence sufficiency | `evidence-gate`, `evidence-gap-mapper` | PASS/BLOCK and missing-evidence list |
| Counterarguments | `counter-evidence-hunter` | Reversal conditions and conflicting evidence |
| Research grounding | `evidence-first-research`, `claim-verifier`, `evidence-url-verifier` | Source-backed claim verification |
| Credibility audit | `writing-credibility-auditor` | Fallacies, weak claims, citation gaps |
| UI completion | `ux-qa-gate`, `ux-baseline-check` | UX blockers/majors/minors |
| Screenshot critique | `screenshot-ux-auditor`, `steve-krug-ux-audit` | Screenshot-based UX findings |
| UX copy | `ux-writing` | Clear state-aware interface text |

## Workflow

### Step 1: Classify and lock the artifact

Write:

```text
Artifact type: headline / thesis / analysis / UX-copy / UI-screen / critique / ...
Audience: founder / investor / user / operator / engineer / public
Primary job: persuade / explain / decide / instruct / verify
Allowed length: one line / bullets / memo / report
Evidence requirement: none / light / strict
```

Keep this classification internally unless the user asked for a process report.

### Step 2: Draft in artifact mode

For headline/thesis/slogan:

- Generate 3-7 options.
- Each option must stand alone.
- Each option must start with the claim.
- No explanatory paragraph unless requested.

For analysis/report:

- Start with BLUF.
- Separate evidence, inference, risks, and next checks.
- Cite sources/paths/logs/screenshots where available.

For UX/UI:

- Start with user task and screen state.
- Check hierarchy, affordance, copy, empty/loading/error states, accessibility,
  and mobile/desktop behavior.

### Step 3: Run the gate

Use this checklist:

- [ ] Did I preserve the artifact type?
- [ ] Does the first sentence make an affirmative claim?
- [ ] Did I remove negative-lead framing?
- [ ] Did I remove AI-sounding transitions and inflated abstractions?
- [ ] Are strong claims source-backed or labeled as positioning/inference?
- [ ] Are abbreviations and jargon appropriate for the audience?
- [ ] Is every paragraph doing work?
- [ ] If this is UX/UI, did I inspect states and user action paths?
- [ ] If this is critique, did I produce a concrete improvement plan?

### Step 4: Rewrite once

Fix blockers first:

1. Wrong artifact type.
2. Negative opening.
3. Unsupported empirical claim.
4. AI-slop cadence.
5. Missing UX state or user action.
6. Weak, generic, or unprofessional wording.

### Step 5: Final answer shape

If user asked for output only, return output only.

If user asked for critique or improvement plan, use:

```markdown
## Verdict
PASS / REVISE / BLOCK

## Best revision
[rewritten artifact]

## Findings
| Severity | Issue | Fix |
|---|---|---|

## Follow-up plan
1. [next action]
2. [next action]
```

## Examples

### Example 1: Product thesis

User asks:

> Напиши заголовок: наш продукт создаёт новый язык взаимодействия человека и агента.

Bad:

> Продукт полезен не потому, что создаёт новый язык мышления, а потому что
> снижает стоимость перехода от размытой цели к проверяемому агентному действию.
> Сильный кейс: пользователь формулирует намерение...

Why it fails:

- It starts by negating the user's desired frame.
- It turns a headline into analysis.
- It introduces weak/strong case language where the user asked for copy.
- It buries the bold claim.

Good:

> Наш продукт создаёт новый язык взаимодействия человека и агента.
>
> Это не инструмент. Это операционная система мышления.

Alternative, more concrete:

> Мы превращаем намерение в проверяемое агентное действие.

Alternative, more product-operational:

> Пользователь говорит цель. Система строит план, запускает агента и сохраняет
> доказательства.

### Example 2: Investor-facing hero

Bad:

> В условиях стремительного развития AI-инструментов наш продукт представляет
> собой комплексную платформу, которая не просто помогает пользователям, а
> переосмысливает взаимодействие с агентами.

Good:

> Мы делаем агентные запуски управляемыми, проверяемыми и повторяемыми.

Sharper:

> Агент перестаёт быть чатом. Он становится рабочим контуром с планом,
> инструментами и доказательствами.

### Example 3: Evidence-backed analysis

Bad:

> Пользователи будут чаще возвращаться к workflow-запускам, чем к одноразовым
> чатам.

Good:

> Hypothesis: если позиционирование верно, повторные пользователи будут чаще
> возвращаться к сценариям с артефактами, чем к одноразовым чатам.
>
> Evidence needed: cohort retention by entry point, repeat workflow starts,
> artifact reopen rate, and chat-only return rate over 30/60/90 days.

### Example 4: UX copy

Bad:

> Произошла ошибка при выполнении комплексного процесса обработки вашего запроса.

Good:

> Не удалось запустить агента.
> Проверьте доступ к runtime и повторите запуск.

### Example 5: Critique output

Bad:

> Текст плохой, потому что слишком маркетинговый.

Good:

> Verdict: REVISE.
>
> Blocker: первая строка спорит с задачей вместо того, чтобы дать заголовок.
>
> Fix: начать с утверждения, затем вынести проверяемые риски в отдельный раздел.

## Completion Standard

The gate passes only when:

- The artifact type is preserved.
- The opening is affirmative unless the user explicitly requested negation.
- The text is Russian-first and free of unnecessary anglicisms.
- The tone is professional without corporate fog.
- Claims are evidence-backed, labeled, or consciously framed as positioning.
- Critique produces a rewrite plan, not just complaints.
- UX/UI review produces prioritized fixes and states checked.

## References

- `references/orchestration.md`: exact routing for the related skills pack.
- `references/examples.md`: expanded do/don't examples.
- `references/rubric.md`: scoring rubric for Pure & Bold output.
