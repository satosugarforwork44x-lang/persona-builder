#!/usr/bin/env python3
"""Audit design personas and fictional characters before anyone uses them.

Usage:
    python3 lint_personas.py personas.json [-o AUDIT.md] [--today 2026-12-05] [--strict]

Checks come from references/audit.md (design personas) and references/character.md
(characters). Standard library only. Exit code 1 if any error (or any warning with --strict).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

BIG5 = ("O", "C", "E", "A", "N")
MBTI = re.compile(r"\b[EI][NS][TF][JP]\b")
GEN_STEREOTYPE = re.compile(
    r"(gen(eration)?\s*[zxy]|millennials?|boomers?|z世代|ゆとり世代|団塊|generation\s*z)\s*(users?|people|members)?\s*(are|is|tend to be|は|って)",
    re.I)
CONTACT = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+|\b0\d{1,4}-\d{1,4}-\d{3,4}\b|\+\d{6,}")
DECORATIVE = ("photo", "hobbies", "hobby", "family", "pets", "favourite_food", "favorite_food", "car", "real_name")
ABSTRACT_GOALS = re.compile(r"^(convenien|easy|simple|便利|簡単|使いやすい|効率)", re.I)
DETERMINISM = re.compile(r"(never (change|recover|trust)|forever|always will|cannot change|決して変わら|一生|運命的に|必ず.*になる)", re.I)
DIAGNOSIS = re.compile(r"\b(PTSD|C-PTSD|BPD|borderline|psychopath|sociopath|narcissistic personality disorder|NPD)\b|境界性|サイコパス|自己愛性パーソナリティ", re.I)
DEPICTION_OK = {"off_page", "referenced", "summary"}
CHAIN_FIELDS = ("coping", "maintenance", "behaviors", "triggers", "change_conditions")


class Report:
    def __init__(self) -> None:
        self.rows: list[tuple[str, str, str, str]] = []

    def add(self, level: str, code: str, where: str, msg: str) -> None:
        self.rows.append((level, code, where, msg))

    def count(self, level: str) -> int:
        return sum(1 for r in self.rows if r[0] == level)


def texts(obj) -> list[str]:
    """All string values inside obj, recursively."""
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, dict):
        return [s for v in obj.values() for s in texts(v)]
    if isinstance(obj, list):
        return [s for v in obj for s in texts(v)]
    return []


def src_ids(item) -> list[str]:
    return list(item.get("sources", [])) if isinstance(item, dict) else []


def check_sources(doc: dict, rep: Report) -> dict:
    sources = doc.get("sources", {})
    for sid, s in sources.items():
        if not isinstance(s, dict):
            rep.add("warn", "L02", f"sources.{sid}", "write sources as objects with type, text and n")
            continue
        if s.get("type") != "assumption" and s.get("type") in ("interview", "survey", "log", "observation") and not s.get("n"):
            rep.add("warn", "L02", f"sources.{sid}", "user research source without sample size n")
    return sources


def check_refs(where: str, ids: list[str], sources: dict, rep: Report) -> None:
    for sid in ids:
        if sid not in sources:
            rep.add("error", "L03", where, f"source id {sid} is not defined in sources")


def assumption_share(p: dict, sources: dict) -> float:
    ids = [i for item in [p, *p.get("goals", []), *p.get("scenarios", []), p.get("traits", {})] for i in src_ids(item)]
    if not ids:
        return 1.0
    return sum(1 for i in ids if (sources.get(i) or {}).get("type") == "assumption") / len(ids)


def lint_design(p: dict, sources: dict, rep: Report) -> None:
    pid = p.get("id", "?")
    kind = p.get("kind")
    if not src_ids(p) and kind != "negative":
        rep.add("error", "L01", pid, "persona has no sources; data-rich personas beat assumption-based ones")
    check_refs(pid, src_ids(p), sources, rep)
    share = assumption_share(p, sources)
    if share >= 0.5 and kind != "negative":
        rep.add("warn", "L04", pid, f"{share:.0%} of cited sources are assumptions; label the persona 'assumption-based' or collect data")
    for g in p.get("goals", []):
        g = g if isinstance(g, dict) else {"text": g}
        if not src_ids(g):
            rep.add("warn", "L05", pid, f"goal without source: '{g.get('text', '')[:40]}'")
        check_refs(pid, src_ids(g), sources, rep)
        if kind in ("primary", "secondary") and not g.get("check"):
            rep.add("warn", "L20", pid, f"goal has no check (expectation marker); it will never be tested: '{g.get('text', '')[:40]}'")
        if ABSTRACT_GOALS.search(g.get("text", "").strip()) or len(g.get("text", "")) < 12:
            rep.add("warn", "L06", pid, f"goal looks abstract (fits anyone): '{g.get('text', '')[:40]}'")
    if kind in ("primary", "secondary"):
        if not p.get("goals"):
            rep.add("error", "L06", pid, "no goals")
        if not p.get("scenarios"):
            rep.add("warn", "L07", pid, "no scenario (situation → action → outcome); persona will read as impersonal")
        if not p.get("decision_criteria"):
            rep.add("warn", "L07", pid, "no decision criteria; designers cannot use it to decide")
        if not p.get("requirements"):
            rep.add("warn", "L13", pid, "not linked to any requirement id")
    t = p.get("traits")
    if t:
        for k in BIG5:
            v = t.get(k)
            if v is not None and (not isinstance(v, (int, float)) or abs(v) > 2.5):
                rep.add("error", "L08", pid, f"trait {k}={v!r}: use z-scores within ±2.5")
        if not src_ids(t):
            rep.add("warn", "L08", pid, "traits without source: export drops them as role offsets (sibling rule)")
    for k in DECORATIVE:
        if k in p and not p.get("used_for", {}).get(k):
            rep.add("warn", "L09", pid, f"decorative field '{k}' with no stated design use (misleading/distracting)")
    if kind == "negative" and not p.get("not_for_reason"):
        rep.add("error", "L10", pid, "negative persona without not_for_reason")
    for q in p.get("quotes", []):
        if not (isinstance(q, dict) and q.get("source")):
            rep.add("error", "L14", pid, "quote without source id")


def lint_character(p: dict, rep: Report) -> None:
    pid = p.get("id", "?")
    if p.get("fictional") is not True:
        rep.add("error", "C01", pid, "characters must set fictional: true and must not depict an identifiable real person")
    events = p.get("events", [])
    if not events:
        rep.add("warn", "C02", pid, "no formative events; personality will lack a history")
    for e in events:
        w = f"{pid}.{e.get('id', '?')}"
        if e.get("depiction") not in DEPICTION_OK:
            rep.add("error", "C05", w, f"depiction must be one of {sorted(DEPICTION_OK)}; never explicit")
        if isinstance(e.get("age"), (int, float)) and e["age"] < 18 and e.get("category") == "sexual" and e.get("depiction") != "off_page":
            rep.add("error", "C05", w, "sexual harm to a minor may only be off_page, never described")
        if not e.get("appraisal"):
            rep.add("warn", "C02", w, "no appraisal/core belief: events shape people through what they come to believe")
    for f in CHAIN_FIELDS:
        if not p.get(f):
            rep.add("warn", "C02", pid, f"missing '{f}' in the mechanism chain (references/character.md)")
    if not p.get("protective_factors"):
        rep.add("warn", "C06", pid, "no protective factors: resilience is the most common outcome after adversity; say why it is absent")
    if not p.get("baseline"):
        rep.add("warn", "C07", pid, "no baseline before the events; trait change cannot be judged")
    for s in texts(p):
        if DETERMINISM.search(s):
            rep.add("warn", "C03", pid, f"deterministic wording: '{s[:50]}' — describe a loop that keeps it going, not fate")
            break
    for s in texts(p):
        if DIAGNOSIS.search(s):
            rep.add("warn", "C04", pid, f"clinical label used: '{s[:50]}' — describe behaviour; a diagnosis needs research and care")
            break
    if p.get("role") == "antagonist" and p.get("events") and not p.get("choices"):
        rep.add("warn", "C08", pid, "antagonist whose harm is explained only by trauma: add choices/values (stigma risk)")


def lint(doc: dict, today: dt.date) -> Report:
    rep = Report()
    sources = check_sources(doc, rep)
    personas = doc.get("personas", [])
    meta = doc.get("meta", {})
    if meta.get("based_on_real_person"):
        rep.add("error", "L11", "meta", "personas must not be based on an identifiable real person")
    if not meta.get("decision_use") and any(p.get("kind") != "character" for p in personas):
        rep.add("warn", "L12", "meta", "decision_use missing: say which decisions these personas inform")
    upd = meta.get("updated")
    if upd:
        try:
            age = (today - dt.date.fromisoformat(upd)).days
            if age > meta.get("review_after_days", 365):
                rep.add("warn", "L15", "meta", f"last updated {age} days ago; review or mark as expired")
        except ValueError:
            rep.add("warn", "L15", "meta", "updated is not an ISO date")
    primaries = [p for p in personas if p.get("kind") == "primary"]
    if personas and not primaries and any(p.get("kind") in ("secondary",) for p in personas):
        rep.add("warn", "L16", "personas", "no primary persona")
    if len(primaries) > 1:
        rep.add("warn", "L16", "personas", f"{len(primaries)} primary personas; one primary per interface keeps decisions sharp")
    ids = [p.get("id") for p in personas]
    for d in {i for i in ids if ids.count(i) > 1}:
        rep.add("error", "L17", d, "duplicate id")
    for p in personas:
        pid = p.get("id", "?")
        blob = texts(p)
        for s in blob:
            if MBTI.search(s):
                rep.add("error", "L18", pid, f"MBTI-style type '{MBTI.search(s).group(0)}': use continuous Big Five")
                break
        for s in blob:
            if GEN_STEREOTYPE.search(s):
                rep.add("warn", "L19", pid, f"generation stated as a trait: '{s[:50]}' — use cohort context with spread")
                break
        for s in blob:
            if CONTACT.search(s):
                rep.add("error", "L11", pid, "contact detail found; never put real personal data in a persona")
                break
        if p.get("kind") == "character":
            lint_character(p, rep)
        else:
            lint_design(p, sources, rep)
    return rep


def to_md(doc: dict, rep: Report) -> str:
    out = ["# Persona audit", "",
           f"Errors: {rep.count('error')} · Warnings: {rep.count('warn')} · Personas: {len(doc.get('personas', []))}", ""]
    if not rep.rows:
        out.append("No findings. Mechanical checks passed; still have someone who knows the users read the personas.")
        return "\n".join(out) + "\n"
    out += ["| Level | Code | Where | Finding |", "|---|---|---|---|"]
    order = {"error": 0, "warn": 1}
    for lv, code, where, msg in sorted(rep.rows, key=lambda r: (order[r[0]], r[1], r[2])):
        out.append(f"| {lv} | {code} | {where} | {msg.replace('|', '/')} |")
    out += ["", "Codes are explained in references/audit.md and references/character.md."]
    return "\n".join(out) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("personas", type=Path)
    ap.add_argument("-o", "--out", type=Path)
    ap.add_argument("--today", default=None, help="ISO date for the staleness check (default: today)")
    ap.add_argument("--strict", action="store_true", help="fail on warnings too")
    a = ap.parse_args()
    doc = json.loads(a.personas.read_text(encoding="utf-8"))
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    rep = lint(doc, today)
    md = to_md(doc, rep)
    if a.out:
        a.out.write_text(md, encoding="utf-8")
    print(md if not a.out else f"{a.out}: {rep.count('error')} errors, {rep.count('warn')} warnings")
    sys.exit(1 if rep.count("error") or (a.strict and rep.count("warn")) else 0)


if __name__ == "__main__":
    main()
