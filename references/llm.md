# Drafting with an LLM

LLM output is plausible text, not data. Use it to draft and to find gaps, then tie every attribute to a source or label it an assumption.

## Patterns that help (White et al. 2023, prompt pattern catalog)

| Pattern | Use here |
|---|---|
| Template | Give the model `schema.md` and ask it to fill only the fields it has evidence for, leaving others empty |
| Persona | Ask it to read the material as a specific consumer (developer, design review) and say what is missing for them |
| Fact check list | Ask for a list of every claim in the draft that needs a source |
| Reflection | Ask it to explain which notes led to each goal and what would contradict it |

## Procedure

1. Paste anonymised notes with source ids.
2. Ask for clusters by goal, each with the note ids that support it.
3. Ask for persona drafts in the schema, with source ids per goal and scenario; forbid invented numbers.
4. Run `lint_personas.py`. Anything an LLM added without a source shows up as L01/L05.
5. A person who did the research decides what stays. Keep human judgement in the loop; tool-generated personas need it to stay relevant (Karolita et al., CRAFTER).

Never paste names, contact details, customer names or internal identifiers into an LLM for persona work.
