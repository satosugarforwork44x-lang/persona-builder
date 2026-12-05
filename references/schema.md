# Schema

One JSON file: `meta`, `sources`, `personas`. Fields marked → are exported to a sibling skill.

## meta

| Field | Meaning |
|---|---|
| `product`, `purpose` | What and why (→ `profile.purpose`) |
| `decision_use`, `consumers` | What the personas are for and who reads them |
| `profile` | persona-validation profile (→ `profile`); `for` / `not_for` are filled from the cast if missing |
| `updated`, `review_after_days` | Staleness check |
| `seed`, `count`, `layers`, `title_lang`, `roster` | Passed to the sibling generators |
| `mode` | `"character"` for character files |

## Design persona (`kind`: primary, secondary, negative, edge)

| Field | Meaning | Example |
|---|---|---|
| `id` | Stable id | `D01` |
| `role` | Role name (→ role) | `design_novice` |
| `title` | One line, string or `{ja, en, de}` (→ title) | "New design engineer checking a hand calculation" |
| `summary` | One sentence | |
| `sources` | Source ids for the persona as a whole | `["U01", "U03"]` |
| `share` | Share of users (→ weight / share) | `0.4` |
| `weight` | 3 primary, 2 secondary, 1 peripheral (persona-tech scale) | `3` |
| `expertise`, `stage`, `motive` | persona-tech fields: novice/intermediate/expert; Cross design stages 1–6; achievement/power/affiliation | |
| `goals[]` | `{text, sources, check}`; `check` lists expectation markers that a test can see (→ `expect.must`) | `{"text": "…", "sources": ["U01"], "check": ["[formula]"]}` |
| `scenarios[]` | `{situation, action, outcome, sources}` | |
| `pains`, `decision_criteria` | Lists of short sentences | |
| `context` | `device` (string or shares), `lang` (string or shares), `patience_s` [lo, hi], `input`, `translate`, `l2` (→ context) | |
| `traits` | Big Five z-scores with `sources`; exported as offsets only when sourced | `{"C": 0.4, "N": 0.5, "sources": ["U01"]}` |
| `quotes[]` | `{text, source}` | |
| `requirements` | Requirement ids | `["R-01 units beside every input"]` |
| `expect` | Extra expectation rules in the sibling format | `[{"when": [], "must": ["[result]"]}]` |
| `tech` | persona-tech only: `roster`, `tasks`, `has_data`, `max_steps`, `expect` | |
| `validation` | persona-validation only: `expect`, `ui` | |
| `used_for` | Why a decorative field is there, per field | `{"family": "decides whether shared devices matter"}` |
| `not_for_reason`, `on_arrival` | Negative personas only | |
| `edge` | Edge personas only: fields copied into the sibling edge format | |

## Character (`kind`: character)

See `character.md` for meaning and sources.

| Field | Meaning |
|---|---|
| `fictional` | Must be `true` |
| `role` | protagonist, antagonist, supporting, test |
| `baseline` | `{age, traits, note}` before formative events |
| `events[]` | `{id, age, until_age, category, chronicity, relational, depiction, summary, unmet_needs, appraisal, schemas, attachment}` |
| `coping` | `{surrender, avoidance, overcompensation, approach}` |
| `maintenance[]` | The loops that keep the pattern going |
| `traits_now`, `trait_shift_note` | Today's Big Five and why it moved this much |
| `behaviors`, `triggers` | What others can see; what sets it off |
| `self_story` | `{tells_it_as, truth, honesty, answers}`; `honesty` uses the persona-validation styles |
| `narrative` | redemption, contamination, or a mix (McAdams) |
| `protective_factors`, `choices`, `change_conditions`, `growth` | What buffers, what they chose, what could change them |
| `content_notes`, `uses` | Content warnings; where the character will be used |
