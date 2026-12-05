# Audit

`python3 scripts/lint_personas.py personas.json -o AUDIT.md [--strict]`

Mechanical checks find missing links and known defects. They cannot tell whether a persona is **true**; have someone who knows the users read it.

## The four defects practitioners report (Matthews et al. 2012)

| Defect | Symptom | Fix | Lint |
|---|---|---|---|
| Abstract | Goals fit anyone ("wants convenience") | concrete goal with a check; scenario; decision criteria | L06, L07 |
| Impersonal | A list of attributes; no decisions visible | scenario (situation → action → outcome), decision criteria | L07 |
| Misleading | Photo, name, age or generation invite stereotypes | remove what changes no decision; continuous traits; cohort as context | L09, L18, L19 |
| Distracting | Hobbies, family, pets with no design use | delete or state `used_for` | L09 |

## Codes

| Code | Level | Check |
|---|---|---|
| L01 | error | Persona has no sources |
| L02 | warn | Source is not an object, or research source without n |
| L03 | error | Source id used but not defined |
| L04 | warn | Half or more of the cited sources are assumptions |
| L05 | warn | Goal without a source |
| L06 | warn / error | Goal looks abstract or too short; primary/secondary without goals |
| L07 | warn | No scenario or no decision criteria |
| L08 | error / warn | Trait not a z-score within ±2.5; traits without a source (not exported) |
| L09 | warn | Decorative field without `used_for` |
| L10 | error | Negative persona without `not_for_reason` |
| L11 | error | Based on a real person, or contact details present |
| L12 | warn | `decision_use` missing |
| L13 | warn | Not linked to a requirement |
| L14 | error | Quote without source |
| L15 | warn | Stale (`updated` older than `review_after_days`, default 365) |
| L16 | warn | No primary, or more than one |
| L17 | error | Duplicate id |
| L18 | error | MBTI-style type in any text |
| L19 | warn | Generation written as a trait ("Gen Z users are …") |
| L20 | warn | Goal without a `check`: it will never be tested |

Character codes C01–C08 are in `character.md`.

## What to do with a warning

Fix it, or write down why it stays (for example L04 on purpose for an assumption-based first draft, labelled as such in the title).
