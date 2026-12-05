# Method: from research to a cast of personas

## 0. Purpose and consumers

Write down, before collecting anything:

| Field | Question | Example |
|---|---|---|
| `meta.decision_use` | Which decisions will these personas inform? | "which inputs are on the first screen", "whether export ships in release 1" |
| `meta.consumers` | Who reads them, and in what format? | product owner (one page), developers (requirements table), design review (scenarios) |
| `meta.profile` | Product profile in the persona-validation format (type, purpose, for, not_for, minors, devices, sensitive, interacts, stakes) | see persona-validation `references/profile.md` |

Persona information and presentation must fit the people who consume them; direct human involvement in creation, organisational awareness and the requirement engineer's interpersonal skills mattered in practice (Karolita et al. 2024, interviews with 22 RE experts).

## 1. Collect (see `research.md`)

Record each source with `type` (`interview`, `observation`, `survey`, `log`, `paper`, `statistic`, `assumption`), `text`, `n` and `date`.

## 2. Cluster by goals and behaviour

1. Turn notes into single observations (one goal, behaviour, pain or quote per note), each tagged with its source id.
2. Group by **what people are trying to achieve and how they go about it**. Demographics are a weak first cut; they come in later only if they change behaviour.
3. Name each cluster by its goal ("checks a hand calculation before a senior sees it"), not by a type ("the careful one").
4. Check spread inside clusters: one job title can hold very different innovators and workers (Ferguson et al. 2017: 53 engineering innovators, 10 personas).

Personas are archetypes of goals and behaviour patterns, not real or average users (Blomkvist 2002). Personas engaged teams more than scenario-only design at Microsoft and carried quantitative and qualitative data into decisions (Pruitt & Grudin 2003).

## 3. Choose the cast

| Kind | Rule |
|---|---|
| `primary` | The person whose needs win when needs conflict. One per interface (assumption, following common persona practice; the lint warns at more than one). |
| `secondary` | Needs that differ enough to change the design; satisfied without hurting the primary. |
| `negative` | Who the product is not for, with `not_for_reason`; becomes `profile.not_for` in the export. Add `on_arrival` for what they must see if they land there by mistake. |
| `edge` | A single hand-written person the samplers would not produce (decimal comma, screen reader, only sees an export). |
| `character` | Fictional person with a history (`character.md`). |

## 4. Write

Use `schema.md`. Order of effort: goals with checks → scenarios → decision criteria → pains → context → traits and motives → quotes. Stop when more detail would not change a decision.

## 5. Link to requirements

Every primary and secondary persona lists the requirement ids it motivates (`requirements`), and every goal has a `check`. This is what lets a later test say "this goal of this persona is not met".

## 6. Audit, hand off, maintain

`audit.md`, `handoff.md`. Review cadence is an assumption; 180–365 days or at each major release is a reasonable default.
