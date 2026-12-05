# Research inputs

| Method | Gives | Minimum to be useful (assumption) | Watch out for |
|---|---|---|---|
| Interviews | goals, reasons, pains, words people use | a handful per distinct goal cluster; stop when new interviews stop adding new goals | people describe themselves favourably (persona-validation `honesty.md`); ask about the last concrete occasion, not habits |
| Observation / contextual inquiry | what people actually do, workarounds, environment | one or two sessions per setting | the observer changes behaviour |
| Survey | shares (device, language, role), sizes | enough respondents to estimate the shares you will export as `share` | self-report; non-response |
| Logs / analytics | real paths, drop-off, device shares | the product must exist | shows what, not why |
| Papers and statistics | population facts, directions of effects | — | different population; keep n and context |
| User datasets (anthropometry, abilities) | inclusive design ranges | — | Marshall et al. 2015 used such datasets to make data-rich personas for vehicle design and inclusive design |

None of the minimums has a published threshold for persona work in the attached literature; they are **assumptions** and are labelled as such.

## Interview prompts that produce persona material

- "Tell me about the last time you had to …" (scenario: situation → action → outcome)
- "What did you do next? Why?" (behaviour and reason)
- "How did you decide it was good enough?" (decision criteria)
- "What would make you stop using it?" (pains, negative cases)
- "Who else sees the result?" (secondary and reviewer personas)

## Recording

```json
"sources": {
  "U01": {"type": "interview", "text": "Design engineers on hand calculations", "n": 6, "date": "2026-11"},
  "A01": {"type": "assumption", "text": "Role shares are a guess until usage logs exist"}
}
```

Never store names, contact details, sites or customer names in sources or quotes. Paraphrase quotes that could identify someone.
