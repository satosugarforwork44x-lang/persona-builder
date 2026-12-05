# Character mode: personality from a life history

Use for fiction, games, role-play and training cases, and for edge personas of sensitive products (self-checks, support services). The aim is a character whose behaviour follows believably from a history, not a character who is "damaged" by fate.

The sources in this file are **not** from the attached reading list of the other references; they are standard works in personality and clinical psychology. They describe populations and tendencies, not rules for any one person.

## The key idea: the loop fixes it, not the event

A hard event rarely sets personality by itself. What makes a pattern last is a **loop that stops the person's conclusion from being tested**.

| Finding | Use in a character | Source |
|---|---|---|
| After loss or a potentially traumatic event, resilience (stable functioning) is the most common trajectory; recovery, chronic and delayed reactions also occur | Most characters who live through something bad are not broken by it; a lasting pattern needs a reason | Bonanno 2004 |
| Personality traits change in mean level across the whole life course, including adulthood | Characters can still change; a fixed adult is a choice to justify | Roberts, Walton & Viechtbauer 2006 |
| Life events and neuroticism reinforce each other: events change neuroticism a little and lastingly, and neuroticism predicts later events (reciprocal causation over 16 years) | Keep trait shifts moderate; let the character's traits steer them into the next event | Jeronimus et al. 2014 |
| Persistent reactions after trauma are kept going by negative appraisals of the event and its consequences, by the way the memory is stored, and by strategies such as avoidance that prevent the appraisals from changing | The appraisal ("I am only safe when useful") and the avoidance are the engine of the character | Ehlers & Clark 2000 |
| Early maladaptive schemas arise when core childhood needs are repeatedly unmet; people cope by surrender, avoidance or overcompensation, and these coping styles maintain the schema | Chronic, relational, early adversity shapes more than a single adult event; coping styles give visible behaviour | Young, Klosko & Weishaar 2003 |
| Adult attachment can be described by a model of self and a model of others: secure, preoccupied, dismissing, fearful | How the character relates to partners, colleagues and help | Bartholomew & Horowitz 1991 |
| Adverse childhood experiences show a dose–response relation with adult health risks at population level | Several adversities matter more than one; use only as a population tendency, never as destiny | Felitti et al. 1998 |
| People build a life story; "contamination" sequences (good turns bad) and "redemption" sequences (bad leads to good) relate to well-being | The self-story is a character trait in its own right | McAdams 2001; McAdams & McLean 2013 |
| Growth after a struggle is reported in appreciation of life, relating to others, personal strength, new possibilities and spiritual change | What change looks like if it comes | Tedeschi & Calhoun 2004 |

### Why a pattern becomes fixed (checklist for the writer)

1. **Timing and duration**: early, repeated, relational adversity (no one to turn to) shapes more than a single impersonal event in adulthood.
2. **Unmet need**: name the core need that went unmet (safety, care, autonomy, limits, play, being allowed to be helpless).
3. **Appraisal**: the conclusion the person drew ("My needs are a burden").
4. **Coping**: surrender (accepts it as normal), avoidance (never risks the situation), overcompensation (does the opposite, too hard).
5. **Maintenance**: why the conclusion is never tested — avoidance, choosing confirming roles and partners, reading neutral events as proof, a self-story that hides the cost.
6. **Protective factors**: one person, one skill, one place that buffered. If none, say why.
7. **Change conditions**: what corrective experience, repeated, would loosen the loop.

Steps 3–5 are the character's personality "set point"; step 7 is the story's possible arc.

## Schemas (Young et al. 2003), grouped by domain

| Domain | Schemas |
|---|---|
| Disconnection and rejection | abandonment, mistrust/abuse, emotional deprivation, defectiveness/shame, social isolation |
| Impaired autonomy and performance | dependence/incompetence, vulnerability to harm, enmeshment, failure |
| Impaired limits | entitlement/grandiosity, insufficient self-control |
| Other-directedness | subjugation, self-sacrifice, approval-seeking |
| Overvigilance and inhibition | negativity/pessimism, emotional inhibition, unrelenting standards, punitiveness |

Use one to three per character. More reads as a case file, not a person.

## From the chain to Big Five

Describe a `baseline` and `traits_now` as z-scores. Keep shifts moderate (for example up to about half a standard deviation per dimension) unless the story needs more and says why; this size is an **assumption** guided by the finding that event-driven changes in neuroticism are small but lasting (Jeronimus et al. 2014). Typical directions (assumptions, not rules): chronic threat → N up; over-functioning → C up; withdrawal → E down; self-sacrifice → A up.

## Self-story versus truth

Write `self_story.tells_it_as` (how the character tells it) and `self_story.truth` (what happened), and pick an honesty style from persona-validation (`honest`, `social_desirable`, `self_deceived`, `self_blame`, `consistent_liar`, `inconsistent_liar`). This gives dialogue its subtext, and lets the export test whether a self-check product notices someone who is self-deceived.

## Guardrails

- Fictional only (`fictional: true`). Never model a real, identifiable person — not the user, not family, colleagues or public figures. If the user brings their own history, turn it into a general pattern with no names, places or dates, and do not analyse the user.
- Depiction is `off_page`, `referenced` or `summary`; never explicit. Sexual harm to minors is only `off_page`.
- Do not use diagnoses as labels (PTSD, personality disorders). Describe behaviour; if the story needs a diagnosis, it needs research and care.
- Avoid the "trauma made them evil" shortcut: give antagonists values and choices (`choices`), so the story does not teach that survivors are dangerous.
- A character is not a tool for judging real people. Do not use this mode to profile anyone.

## Lint codes

| Code | Level | Check |
|---|---|---|
| C01 | error | `fictional` is not `true` |
| C02 | warn | No events; event without appraisal; a link of the chain missing (coping, maintenance, behaviors, triggers, change_conditions) |
| C03 | warn | Deterministic wording ("never change", "forever", 「一生」) |
| C04 | warn | Diagnostic label in text |
| C05 | error | Depiction not off_page/referenced/summary; sexual harm to a minor not off_page |
| C06 | warn | No protective factors |
| C07 | warn | No baseline |
| C08 | warn | Antagonist explained only by trauma, no choices |
