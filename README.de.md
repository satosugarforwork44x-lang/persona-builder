# persona-builder

[日本語](README.md) · [English](README.en.md) · **Deutsch**

Erstellt aus Nutzerforschung (Interviews, Beobachtung, Umfragen, Logs) wenige, tiefe und quellenbasierte **Design-Personas**, prüft sie, verknüpft sie mit Anforderungen und exportiert sie für [persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation) und [persona-tech](https://github.com/satosugarforwork44x-lang/persona-tech). Außerdem entstehen fiktive Figuren, deren Persönlichkeit sich nachvollziehbar aus ihrer Lebensgeschichte ergibt.

## Aufgabenteilung der vier Skills

| Skill | Erzeugt | Anzahl | Frage |
|---|---|---|---|
| **persona-builder** (dieser) | Design-Personas aus Forschung; fiktive Figuren | 3–7 (Annahme) | Für wen entwerfen wir, und was muss diese Person tun können? |
| persona-validation | Testpopulationen rund um Rollen | 100+ | Erreicht jede Person im Endkundenprodukt ihr Ziel? |
| persona-tech | Aufgaben-Personas für technische Werkzeuge (188 Archetypen) | 50+ | Welche Bedienprobleme treffen welche Ingenieure, nach Gewicht? |
| [persona-biz](https://github.com/satosugarforwork44x-lang/persona-biz) | Geschäfts-Archetypen, je Fall ausgewählt, zur Prüfung eines Business Case | 10–20 je Fall | Wer entscheidet, kauft, widersetzt sich oder missbraucht – und trägt das Geschäft? |

Der Builder schreibt die Rollen; validation und tech erzeugen viele Personen um jede Rolle und testen das Produkt. biz prüft Business Cases statt Produkte, mit je Fall ausgewählten Archetypen (ohne Builder-Export).

## Funktionen

| Schritt | Inhalt |
|---|---|
| Zweck zuerst | Welche Entscheidungen die Personas stützen, wer sie liest, Produktprofil (Format von persona-validation) |
| Quellen | Art, n, Datum; alles andere ist eine Annahme |
| Clustern | nach Zielen und Verhalten, nicht nach Demografie |
| Besetzung | eine primäre Persona, sekundäre, negative mit Begründung, Randfälle |
| Schreiben | Ziele mit Quelle und Prüfmarke, Szenarien, Entscheidungskriterien, Probleme, Kontext, Big Five als z-Werte nur mit Quelle, Motive, Zitate mit Quelle, Anforderungs-IDs |
| Prüfen | die vier Mängel (abstrakt, unpersönlich, irreführend, ablenkend), fehlende Quellen, MBTI, Generationsklischees, personenbezogene Daten, Veralterung, nicht prüfbare Ziele (L01–L20) |
| Export | Specs und Randfall-Dateien für validation und tech; Prüfmarken der Ziele werden zu Erwartungen |
| Figuren | Ausgangstemperament → Ereignisse → Bewertung → Schemata und Bindung → Bewältigung → aufrechterhaltender Kreislauf → Verhalten und Auslöser → heutige Merkmale → Bedingungen für Veränderung (C01–C08) |

## Figuren-Modus in einem Absatz

Eine Persönlichkeit wird meist nicht durch das Ereignis selbst festgelegt, sondern durch einen Kreislauf, der verhindert, dass die Schlussfolgerung der Person überprüft wird: Vermeidung, die Wahl bestätigender Situationen, eine Erzählung, die den Preis verbirgt. Resilienz ist nach Belastungen der häufigste Verlauf; ereignisbedingte Merkmalsänderungen sind klein, aber dauerhaft, und Merkmale beeinflussen ihrerseits, welche Ereignisse eintreten. Der Modus schreibt damit Figuren mit Gründen statt mit Schicksal und trennt die Selbsterzählung von der Wahrheit. Das gibt Dialogen einen Subtext und erlaubt es, Selbsttests auf Selbsttäuschung zu prüfen. Beispiel: `examples/character.example.json`.

## Verwendung

Den Ordner als Claude-Skill hinzufügen (`SKILL.md` ist der Einstieg) oder die Skripte nutzen (nur Standardbibliothek):

```bash
python3 scripts/lint_personas.py examples/personas.example.json -o AUDIT.md
python3 scripts/export_spec.py examples/personas.example.json --target both --out-dir out/
python3 scripts/check_docs.py      # README und SKILL stimmen mit dem Repository überein (Pfade, Anzahlen)
cd examples && ./selftest.sh   # startet auch die Generatoren der Geschwister-Repositories, wenn sie daneben liegen
```

## Aufbau

| Pfad | Inhalt |
|---|---|
| `SKILL.md` | Vorgehen und Regeln |
| `references/method.md` | Von der Forschung zur Besetzung |
| `references/research.md` | Forschungsquellen, Mindestmengen (Annahmen), Interviewfragen |
| `references/schema.md` | Felder für Design-Personas und Figuren |
| `references/audit.md` | Mängel und Prüfcodes |
| `references/llm.md` | Entwürfe mit einem LLM |
| `references/handoff.md` | Zuordnung zu validation und tech; Marken und Adapter |
| `references/character.md` | Figuren-Modus: wie Muster fest werden, Schemata, Bindung, Narrative, Grenzen |
| `references/bibliography.md` | Literatur (PDFs aus Urheberrechtsgründen nicht enthalten) |
| `scripts/` | Prüfung und Export |
| `examples/` | Design-Personas für den Demo-Rechner von persona-tech, Figuren, Selbsttest |

## Als Claude-Skill installieren

```bash
python3 scripts/build_skill.py          # prüft SKILL.md und schreibt dist/persona-builder.skill
python3 scripts/build_skill.py --check  # nur prüfen
```

- **Claude (App)**: `dist/persona-builder.skill` als Skill hinzufügen, sofern Ihre Organisation Uploads erlaubt. Ein Skill gleichen Namens wird vollständig ersetzt.
- **Claude Code**: entpacken und den Ordner `persona-builder/` nach `~/.claude/skills/` (persönlich) oder in `.claude/skills/` eines Projekts legen.
- Geprüft wird: `name` aus Kleinbuchstaben, Ziffern und Bindestrichen, höchstens 64 Zeichen; `description` höchstens 1.024 Zeichen, ohne spitze Klammern. `.git`, `dist` und Caches werden nicht gepackt.

## Grenzen

- Personas ersetzen keine echten Nutzer; datenreiche Personas sind verlässlicher als annahmebasierte.
- Mechanische Prüfungen sagen nicht, ob eine Persona stimmt; lassen Sie sie von jemandem lesen, der die Nutzer kennt.
- Die Befunde des Figuren-Modus sind Tendenzen in Populationen; nie zur Diagnose oder Analyse realer Personen verwenden.

## Lizenz

MIT (siehe `LICENSE`). Die Werke in `references/bibliography.md` sind nicht enthalten.
