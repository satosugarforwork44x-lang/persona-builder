# Handoff to persona-validation and persona-tech

`python3 scripts/export_spec.py personas.json --target validation|tech|both --out-dir out/ [--roster persona-tech/examples/roster.json]`

Writes `<target>.spec.json` and `<target>.edge.json`. Then run the sibling:

```bash
# persona-validation
python3 persona-validation/scripts/make_personas.py out/validation.spec.json --edge out/validation.edge.json -o personas.json
# persona-tech (run from its examples/ folder, or pass --roster)
python3 persona-tech/scripts/make_personas.py out/tech.spec.json --roster roster.json --edge out/tech.edge.json -o personas.json
```

## Mapping

| persona-builder | persona-validation | persona-tech |
|---|---|---|
| primary, secondary | `deep.roles[]` | `roles[]` |
| `share` | `weight` | `share` |
| `traits` (sourced only) | `offsets` | — |
| `weight`, `expertise`, `stage`, `motive` | — | same names (expertise and motive as one-value shares) |
| `context.device` | `context.mobile` (share of phone and tablet) | `context.device` shares |
| `context.lang`, `input` | `lang` shares | `lang`, `input` shares |
| `goals[].check` + `expect` | `expect` rule with `when: []` | same |
| `tech.tasks`, `tech.roster`, `has_data`, `max_steps` | — | same |
| negative | `profile.not_for`, `arrives_by_mistake` | (leave out of the roles) |
| edge | edge file, kind `deep` | edge file, kind `task` |
| character | edge file; `self_story.truth` → `truth`, `honesty` and `detectable` kept | edge file |
| `sources` | `sources` as text with n | same |

Unsourced traits are dropped with a warning: persona-validation allows role offsets only with a source.

## Checks must match the adapter

A `check` such as `[formula]` is only tested if the product adapter emits that marker. In the persona-tech demo, adding `[formula]` to a goal made 96 of 122 runs fail until the adapter was taught to look for the formula on the result screen; then all 122 passed. That failure is the point: the goal had never been tested. When a check fails, decide whether the product, the expectation, or the adapter is wrong, and record which (sibling rule: never silently loosen an expectation).

## Requirements to issues

persona-tech ranks issues K1–K27. Keep a short table that maps each persona requirement to the issue codes that would show it is not met (for example "R-03 result view with inputs and formula" → K12 exports lose assumptions, K21 not reproducible). This closes the loop from research to measured problems.
