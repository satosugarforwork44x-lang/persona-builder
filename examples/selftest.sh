#!/usr/bin/env bash
# Self-test: audit the examples, export them, and run the sibling generators if they sit next to this repository.
set -euo pipefail
cd "$(dirname "$0")"
OUT=${OUT:-/tmp/pb-selftest}; mkdir -p "$OUT"
PV=${PV:-../../persona-validation}
PT=${PT:-../../persona-tech}

python3 ../scripts/lint_personas.py personas.example.json -o "$OUT/AUDIT.md"
python3 ../scripts/lint_personas.py character.example.json -o "$OUT/AUDIT.character.md"
ROSTER=()
[ -f "$PT/examples/roster.json" ] && ROSTER=(--roster "$PT/examples/roster.json")
python3 ../scripts/export_spec.py personas.example.json --target both --out-dir "$OUT" "${ROSTER[@]}"
python3 ../scripts/export_spec.py character.example.json --target both --out-dir "$OUT/character"

if [ -f "$PV/scripts/make_personas.py" ]; then
  python3 "$PV/scripts/make_personas.py" "$OUT/validation.spec.json" --edge "$OUT/validation.edge.json" -o "$OUT/validation.personas.json"
  python3 "$PV/scripts/make_personas.py" "$OUT/validation.spec.json" --edge "$OUT/character/validation.edge.json" -o "$OUT/validation.character.json"
else
  echo "persona-validation not found at $PV (set PV=...); skipped"
fi
if [ -f "$PT/scripts/make_personas.py" ]; then
  python3 "$PT/scripts/make_personas.py" "$OUT/tech.spec.json" --roster "$PT/examples/roster.json" --edge "$OUT/tech.edge.json" -o "$OUT/tech.personas.json"
else
  echo "persona-tech not found at $PT (set PT=...); skipped"
fi
echo "reports in $OUT"

python3 ../scripts/check_docs.py
