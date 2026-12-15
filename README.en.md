# persona-builder

[日本語](README.md) · **English** · [Deutsch](README.de.md)

Build a few deep, source-grounded **design personas** from user research (interviews, observation, surveys, logs), audit them, link them to requirements, and export them for [persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation) and [persona-tech](https://github.com/satosugarforwork44x-lang/persona-tech). It also builds fictional characters whose personality follows from a traceable life history.

## How the four skills split the work

| Skill | Makes | Count | Question |
|---|---|---|---|
| **persona-builder** (this) | design personas from research; fictional characters | 3–7 (assumption) | Who are we designing for, and what must they be able to do? |
| persona-validation | test populations sampled around roles | 100+ | Does the consumer product get each person to their goal? |
| persona-tech | task personas for technical tools (188-archetype roster) | 50+ | Which usability problems hurt which engineers, ranked? |
| [persona-biz](https://github.com/satosugarforwork44x-lang/persona-biz) | business archetypes chosen per case to review a business case | 10–20 per case | Who decides, buys, resists or misuses it, and does the business hold up? |

The builder writes the roles; validation and tech sample many people around each role and test the product. biz reviews business cases rather than products, with archetypes chosen per case (it does not take builder exports).

## What it does

| Step | Content |
|---|---|
| Purpose first | Which decisions the personas inform, who reads them, product profile (validation format) |
| Sources | type, n, date; anything else is an assumption |
| Cluster | by goals and behaviour, not demographics |
| Cast | one primary, secondaries, negative personas with reasons, edge personas |
| Write | goals with sources and checks, scenarios, decision criteria, pains, context, Big Five z-scores only when sourced, motives, quotes with sources, requirement ids |
| Audit | the four defects (abstract, impersonal, misleading, distracting), broken sources, MBTI, generation stereotypes, personal data, staleness, untestable goals (L01–L20) |
| Export | validation and tech specs plus edge files; goal checks join the expectations |
| Characters | baseline → events → appraisal → schemas and attachment → coping → the maintaining loop → behaviour and triggers → today's traits → change conditions (C01–C08) |

## Character mode in one paragraph

What usually fixes a personality is not the event itself but a loop that keeps the person's conclusion from being tested: avoidance, choosing situations that confirm it, a story that hides the cost. Resilience is the most common outcome after adversity, event-driven trait change is small but lasting, and traits also steer which events happen. The mode uses this to write characters with reasons rather than fates, and keeps the character's self-story apart from the truth, which gives dialogue subtext and lets a self-check product be tested against self-deception. Example: `examples/character.example.json` (one character shaped by years of adult duties in childhood, and a contrast character who recovered after an accident).

## Use

Add this folder as a Claude skill (`SKILL.md` is the entry point), or run the scripts (standard library only):

```bash
python3 scripts/lint_personas.py examples/personas.example.json -o AUDIT.md
python3 scripts/export_spec.py examples/personas.example.json --target both --out-dir out/
python3 scripts/check_docs.py      # README and SKILL match the repository (paths, counts)
cd examples && ./selftest.sh   # also runs the sibling generators if their repositories sit next to this one
```

## Layout

| Path | Content |
|---|---|
| `SKILL.md` | Procedure and rules |
| `references/method.md` | From research to a cast |
| `references/research.md` | Research inputs, minimums (assumptions), interview prompts |
| `references/schema.md` | Fields for design personas and characters |
| `references/audit.md` | Defects and lint codes |
| `references/llm.md` | Drafting with an LLM |
| `references/handoff.md` | Mapping to validation and tech; markers and adapters |
| `references/character.md` | Character mode: how patterns become fixed, schemas, attachment, narrative, guardrails |
| `references/bibliography.md` | Bibliography (PDFs not included, copyright) |
| `scripts/` | Audit and export |
| `examples/` | Design personas for the persona-tech demo calculator, characters, self-test |

## Install as a Claude skill

```bash
python3 scripts/build_skill.py          # checks SKILL.md and writes dist/persona-builder.skill
python3 scripts/build_skill.py --check  # check only
```

- **Claude (app)**: add `dist/persona-builder.skill` as a skill, where your organisation allows uploads. A skill with the same name is replaced as a whole.
- **Claude Code**: unzip it and put the `persona-builder/` folder in `~/.claude/skills/` (personal) or a project's `.claude/skills/`.
- Checked: `name` in lowercase letters, digits and hyphens, at most 64 characters; `description` at most 1,024 characters, no angle brackets. `.git`, `dist` and caches are left out.

## Limits

- Personas do not replace real users; data-rich personas beat assumption-based ones.
- Mechanical checks cannot tell whether a persona is true; have someone who knows the users read it.
- Character-mode findings are population tendencies; never use them to diagnose or analyse a real person.

## Licence

MIT (see `LICENSE`). The works in `references/bibliography.md` are not included.
