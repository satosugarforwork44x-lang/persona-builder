---
name: persona-builder
description: Build a few deep, source-grounded design personas from user research (interviews, observation, surveys, logs), audit them for the known persona defects, link them to requirements, and export them as specs for persona-validation and persona-tech. Also builds believable fictional characters whose personality comes from a traceable life history (formative events, beliefs, coping, the loop that keeps it going). Use when asked to create or review personas for a product, turn research notes into personas, check whether existing personas are any good, prepare personas for testing, or design a realistic character with a backstory or trauma.
---

# Persona builder

Make a **small number of deep personas** that a team can decide with, keep every attribute traceable to data, and hand them to the testing skills. Personas here are design tools and test inputs, not marketing portraits.

Reply in the user's language. Keep every number traceable to a source, or label it **assumption**.

## How this skill relates to its siblings

| Skill | Makes | Typical count | Question it answers |
|---|---|---|---|
| **persona-builder** (this) | design personas from research; fictional characters | 3–7 personas (assumption: enough to cover distinct goals) | Who are we designing for, and what must they be able to do? |
| persona-validation | test populations sampled around roles | 100+ | Does the consumer product get each person to their goal? |
| persona-tech | task personas for technical tools, from a 188-archetype roster | 50+ | Which usability problems hurt which engineers, ranked? |

The builder writes **roles**; the siblings sample many people around each role and test the product. `scripts/export_spec.py` does the handoff (`references/handoff.md`). If the user only needs a test run and already has roles, go straight to a sibling.

## When this works, and when it does not

- It works when there is some user research, even small, and the personas must inform concrete decisions (what is on the first screen, which feature ships first, what wording reviewers see).
- Personas do **not** replace contact with real users; practitioners use them mainly to communicate, and abstract, impersonal, misleading or distracting personas are ignored (Matthews et al. 2012). Data-rich personas beat assumption-based ones (Marshall et al. 2015). Say this in every output.
- Without any data, say so, label the personas **assumption-based**, and plan the research that would replace them.

## Procedure (design personas)

Track these as a task list.

0. **Decide what the personas are for** (`references/method.md`): which decisions they inform (`meta.decision_use`) and who reads them (`meta.consumers`). In RE practice, persona information and format must match their consumers (Karolita et al. 2024). Write the product profile in the persona-validation format (`meta.profile`) so the export can refuse roles in `not_for`.
1. **Collect sources** (`references/research.md`): interviews, observation, surveys, logs, papers. Record each as a source with type, n and date. Anything without one is an assumption.
2. **Cluster by goals and behaviour, not demographics** (`references/method.md`). Personas are archetypes of patterns, not real or average users (Blomkvist 2002). Expect variety inside one job title (Ferguson et al. 2017).
3. **Choose the cast**: one primary per interface, secondaries only when their needs differ, and **negative personas** with the reason they are out of scope.
4. **Write each persona** in the schema (`references/schema.md`): goals with sources and a **check** (an expectation marker a test can see), scenarios (situation → action → outcome), pains, decision criteria, context, quotes with source ids, requirement ids. Big Five only as z-scores and only with a source; motives (achievement, power, affiliation) when they change design.
5. **Audit** (`references/audit.md`): `python3 scripts/lint_personas.py personas.json -o AUDIT.md`. Fix errors; decide on each warning. Then have someone who knows the users read the personas; mechanical checks do not catch a wrong persona.
6. **Hand off to testing**: `python3 scripts/export_spec.py personas.json --target validation|tech|both --out-dir out/`, then run the sibling's generator and tests. Goals whose checks fail are either product problems or a missing adapter marker; decide which and record it (`references/handoff.md`).
7. **Keep them alive**: set `meta.updated` and `review_after_days`; the lint flags stale personas. Update when research or the product changes.

If personas are drafted with an LLM, follow `references/llm.md`: draft from the data, then tie each attribute to a source or mark it as an assumption (White et al. 2023; Karolita et al., CRAFTER).

## Character mode (fictional people with a history)

For novels, games, role-play scenarios, training cases, or edge personas for sensitive products. Read `references/character.md` first.

- Build personality as a **chain**: baseline temperament → formative events (age, chronic or single, relational or not) → appraisal and core beliefs → schemas and attachment → coping → **the loop that keeps it going** → observable behaviour and triggers → today's traits → what could change it.
- What "fixes" a personality is rarely the event alone; it is the loop that stops the belief from being tested (avoidance, choosing confirming situations, the story the person tells). Life events move traits only a little, and traits also shape which events happen (Jeronimus et al. 2014). Resilience is the most common outcome after a single adverse event (Bonanno 2004). Use these to keep characters believable rather than fated.
- Separate the character's **self-story** from the **truth** (same idea as `truth` / `answers` in persona-validation). The export turns a character into an edge persona with that gap intact.
- Audit with the same lint (codes C01–C08).

## Rules

- **Never base a persona or character on an identifiable real person** (the user, family, colleagues, customers, public figures). If the user offers their own story, turn it into a general pattern with no names, places or dates.
- Do not use MBTI-style types; use continuous dimensions (McCrae & Costa 1989). Do not describe a generation as a trait.
- Leave out attributes that change no design decision (photo, hobbies, family) unless `used_for` says what they change; they mislead and distract (Matthews et al. 2012).
- Every behaviour size derived from personality is an assumption unless a source gives it.
- Characters: no explicit depiction of violence or abuse (`depiction` is `off_page`, `referenced` or `summary`); harm to minors is never described sexually or in detail. No diagnosis as a label; describe behaviour. Characters are not tools to analyse real people.
- Never put real internal data, customer names or personal contact details in personas.

## Files

- `scripts/lint_personas.py` — audit design personas (L01–L20) and characters (C01–C08); Markdown report (stdlib only).
- `scripts/export_spec.py` — write `validation.spec.json` / `tech.spec.json` and edge files for the sibling skills (stdlib only).
- `examples/personas.example.json` — three design personas, one negative and one edge persona for the persona-tech demo calculator.
- `examples/character.example.json` — two fictional characters: one whose personality was fixed by a chronic relational history, one who recovered after a single accident (contrast).
- `examples/selftest.sh` — lint, export, and (if the sibling repositories are next to this one) run their generators.
- `references/` — method, research, schema, audit codes, LLM drafting, handoff, character mode, bibliography.

## Packaging

`scripts/build_skill.py` checks this file's front matter against Claude's skill limits and writes `dist/persona-builder.skill` for upload; `--check` validates only.
