#!/usr/bin/env python3
"""Turn design personas (and characters) into specs for persona-validation and persona-tech.

Usage:
    python3 export_spec.py personas.json --target validation --out-dir out/
    python3 export_spec.py personas.json --target tech --out-dir out/ [--roster path/to/roster.json]
    python3 export_spec.py personas.json --target both --out-dir out/

Writes <target>.spec.json and <target>.edge.json. Design personas become roles (the
sibling generators then sample many people around them); characters and personas with
kind "edge" become hand-written edge personas. Standard library only.
Mapping rules: references/handoff.md.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

BIG5 = ("O", "C", "E", "A", "N")
HANDHELD = ("phone", "phone_small", "phone_large", "tablet", "mobile")


def warn(msg: str) -> None:
    print(f"warning: {msg}", file=sys.stderr)


def src_text(s) -> str:
    if isinstance(s, str):
        return s
    n = f" (n={s['n']})" if s.get("n") else ""
    kind = "Assumption: " if s.get("type") == "assumption" else ""
    return f"{kind}{s.get('text', '')}{n}"


def title_of(p: dict, lang: str) -> str:
    t = p.get("title", p.get("role", p.get("id")))
    if isinstance(t, dict):
        return t.get(lang) or t.get("en") or next(iter(t.values()))
    return t


def sourced_offsets(p: dict) -> dict:
    t = p.get("traits") or {}
    if not t.get("sources"):
        if any(k in t for k in BIG5):
            warn(f"{p.get('id')}: traits have no source, not exported as offsets (sibling rule: offsets only with a source)")
        return {}
    return {k: t[k] for k in BIG5 if k in t}


def all_sources(p: dict) -> list[str]:
    ids = list(p.get("sources", []))
    for part in ("goals", "scenarios"):
        for it in p.get(part, []):
            if isinstance(it, dict):
                ids += it.get("sources", [])
    ids += (p.get("traits") or {}).get("sources", [])
    return sorted(set(ids))


def goal_checks(p: dict) -> list[str]:
    """Expectation markers written per goal (goals[].check). They join expect.must."""
    out = []
    for g in p.get("goals", []):
        if isinstance(g, dict):
            out += g.get("check", [])
    return sorted(set(out))


def with_goal_checks(expect: list, p: dict) -> list:
    checks = goal_checks(p)
    if not checks:
        return expect
    return [*expect, {"when": [], "must": checks, "from": "goals[].check (persona-builder)"}]


def ctx_validation(c: dict) -> dict:
    out = {}
    dev = c.get("device")
    if isinstance(dev, dict):
        out["mobile"] = round(sum(v for k, v in dev.items() if k in HANDHELD), 3)
    elif isinstance(dev, str):
        out["mobile"] = 1.0 if dev in HANDHELD else 0.0
    for k in ("lang", "patience_s", "translate", "read_share", "entry", "stake"):
        if k in c:
            out[k] = c[k] if k != "lang" or isinstance(c[k], dict) else {c[k]: 1.0}
    return out


def ctx_tech(c: dict) -> dict:
    out = {}
    dev = c.get("device")
    if isinstance(dev, dict):
        out["device"] = {("phone" if k in HANDHELD else k): v for k, v in dev.items()}
    elif isinstance(dev, str):
        out["device"] = {("phone" if dev in HANDHELD else dev): 1.0}
    for k in ("lang", "input"):  # sampled by persona-tech: always a share dict
        if k in c:
            out[k] = c[k] if isinstance(c[k], dict) else {c[k]: 1.0}
    for k in ("l2", "translate"):  # probabilities
        if k in c:
            out[k] = float(c[k]) if not isinstance(c[k], bool) else (1.0 if c[k] else 0.0)
    if "patience_s" in c:
        out["patience_s"] = c["patience_s"]
    return out


def profile(doc: dict) -> dict:
    meta = doc.get("meta", {})
    prof = dict(meta.get("profile", {}))
    ps = doc.get("personas", [])
    prof.setdefault("purpose", meta.get("purpose"))
    prof.setdefault("for", [p["role"] for p in ps if p.get("kind") in ("primary", "secondary")])
    prof.setdefault("not_for", [p["role"] for p in ps if p.get("kind") == "negative"])
    arr = [{"role": p["role"], "must": p["on_arrival"]} for p in ps if p.get("kind") == "negative" and p.get("on_arrival")]
    if arr:
        prof.setdefault("arrives_by_mistake", arr)
    return {k: v for k, v in prof.items() if v is not None}


def concrete_context(c: dict, device: str) -> dict:
    """Edge personas are single people: every context value is one value, never a share."""
    out = {}
    for k, v in c.items():
        out[k] = max(v, key=v.get) if isinstance(v, dict) else v
    out.setdefault("device", device)
    out.setdefault("lang", "en")
    return out


def character_edge(p: dict, target: str, n: int) -> dict:
    story = p.get("self_story", {})
    traits = {k: (p.get("traits_now") or {}).get(k, 0) for k in BIG5}
    title = p.get("title") or p.get("summary") or p.get("id")
    base = {"id": f"BC{n:03d}", "role": "edge", "sources": [], "truth": story.get("truth", ""),
            "note": f"fictional character {p.get('id')} from persona-builder; expectations must be written for the product under test"}
    if target == "validation":
        base.update({"kind": "deep", "title": title if isinstance(title, str) else title_of(p, "en"),
                     "traits": traits, "honesty": story.get("honesty", "honest"),
                     "detectable": story.get("honesty", "honest") not in ("consistent_liar", "self_deceived"),
                     "generation": None, "context": concrete_context(p.get("context", {}), "mobile"),
                     "online": {}, "extra": {"character": True}, "answers": story.get("answers", {}),
                     "expect": p.get("expect", {"must": [], "must_not": []})})
    else:
        base.update({"kind": "task", "title": title if isinstance(title, dict) else {"en": title},
                     "weight": 1, "expertise": "intermediate", "tool_familiarity": 0, "stage": [], "motive": "affiliation",
                     "has_data": False, "context": concrete_context(p.get("context", {}), "laptop"), "tasks": [],
                     "expect": p.get("expect", {"must": [], "must_not": []})})
    return base


def design_edge(p: dict, target: str) -> dict:
    """A design persona with kind 'edge': hand-written single person, passed as is."""
    e = dict(p.get("edge", {}))
    e.setdefault("id", p["id"])
    e.setdefault("role", "edge")
    e.setdefault("sources", all_sources(p))
    if target == "validation":
        e.setdefault("kind", "deep")
        e.setdefault("title", title_of(p, "en"))
        e.setdefault("traits", {k: (p.get("traits") or {}).get(k, 0) for k in BIG5})
        for k, v in (("honesty", "honest"), ("detectable", True), ("generation", None), ("online", {}), ("extra", {}),
                     ("answers", {}), ("truth", ""), ("expect", {"must": [], "must_not": []})):
            e.setdefault(k, v)
        e.setdefault("context", {"device": "mobile", "lang": "en"})
    else:
        e.setdefault("kind", "task")
        e.setdefault("title", p.get("title") if isinstance(p.get("title"), dict) else {"en": title_of(p, "en")})
        for k, v in (("weight", 2), ("expertise", "intermediate"), ("tool_familiarity", 0), ("stage", []),
                     ("motive", "achievement"), ("has_data", True), ("tasks", []),
                     ("context", {"lang": "en", "device": "laptop"}), ("expect", {"must": [], "must_not": []})):
            e.setdefault(k, v)
    return e


def to_validation(doc: dict) -> tuple[dict, list]:
    meta = doc.get("meta", {})
    lang = meta.get("title_lang", "en")
    roles, edges = [], []
    for p in doc.get("personas", []):
        k = p.get("kind")
        if k in ("primary", "secondary"):
            if not p.get("share"):
                warn(f"{p['id']}: no share; using 1.0 (assumption)")
            exp = with_goal_checks((p.get("validation") or {}).get("expect") or p.get("expect") or [], p)
            if not exp:
                warn(f"{p['id']}: no expectations; persona-validation needs them before the test runs")
            roles.append({"role": p["role"], "title": title_of(p, lang), "weight": p.get("share", 1.0),
                          "offsets": sourced_offsets(p), "sources": all_sources(p),
                          "context": ctx_validation(p.get("context", {})), "expect": exp,
                          **({"ui": p["validation"]["ui"]} if (p.get("validation") or {}).get("ui") else {})})
        elif k == "edge":
            edges.append(design_edge(p, "validation"))
        elif k == "character":
            edges.append(character_edge(p, "validation", len(edges) + 1))
    spec = {"seed": meta.get("seed", "persona-builder"),
            "note": "Exported by persona-builder. Roles are design personas; the generator samples people around them.",
            "sources": {i: src_text(s) for i, s in doc.get("sources", {}).items()},
            "profile": profile(doc), "layers": meta.get("layers", ["online"])}
    if roles:
        spec["deep"] = {"count": meta.get("count", 100), "roles": roles}
    return spec, edges


def to_tech(doc: dict, roster_ids: set[str] | None) -> tuple[dict, list]:
    meta = doc.get("meta", {})
    roles, edges = [], []
    for p in doc.get("personas", []):
        k = p.get("kind")
        tech = p.get("tech") or {}
        if k in ("primary", "secondary"):
            rid = tech.get("roster")
            if rid and roster_ids is not None and rid not in roster_ids:
                warn(f"{p['id']}: roster id {rid} not in roster; dropped")
                rid = None
            title = p.get("title")
            r = {"role": p["role"], "share": p.get("share", 1.0), "sources": all_sources(p),
                 "context": ctx_tech(p.get("context", {})), "tasks": tech.get("tasks", []),
                 "expect": with_goal_checks(tech.get("expect") or p.get("expect") or [], p),
                 "has_data": tech.get("has_data", 0.5)}
            if rid:
                r["roster"] = rid
            if isinstance(title, dict):
                r["title"] = title
            if p.get("weight"):
                r["weight"] = p["weight"]
            if p.get("expertise"):
                r["expertise"] = {p["expertise"]: 1.0}
            if p.get("stage"):
                r["stage"] = p["stage"]
            if p.get("motive"):
                r["motive"] = {p["motive"]: 1.0}
            if tech.get("max_steps"):
                r["max_steps"] = tech["max_steps"]
            if not r["tasks"]:
                warn(f"{p['id']}: no tech.tasks; persona-tech needs tasks to run")
            roles.append(r)
        elif k == "edge":
            edges.append(design_edge(p, "tech"))
        elif k == "character":
            edges.append(character_edge(p, "tech", len(edges) + 1))
    spec = {"seed": meta.get("seed", "persona-builder"),
            "note": "Exported by persona-builder. Roles are design personas; shares are as stated in the source file.",
            "count": meta.get("count", 60),
            "sources": {i: src_text(s) for i, s in doc.get("sources", {}).items()}, "roles": roles}
    if meta.get("roster"):
        spec["roster"] = meta["roster"]
    return spec, edges


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("personas", type=Path)
    ap.add_argument("--target", choices=["validation", "tech", "both"], default="both")
    ap.add_argument("--out-dir", type=Path, default=Path("."))
    ap.add_argument("--roster", type=Path, help="persona-tech examples/roster.json to check roster ids")
    a = ap.parse_args()
    doc = json.loads(a.personas.read_text(encoding="utf-8"))
    a.out_dir.mkdir(parents=True, exist_ok=True)
    roster_ids = None
    if a.roster:
        roster_ids = {p["id"] for p in json.loads(a.roster.read_text(encoding="utf-8")).get("personas", [])}
    targets = ["validation", "tech"] if a.target == "both" else [a.target]
    for t in targets:
        spec, edges = to_validation(doc) if t == "validation" else to_tech(doc, roster_ids)
        (a.out_dir / f"{t}.spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
        (a.out_dir / f"{t}.edge.json").write_text(json.dumps(edges, ensure_ascii=False, indent=1), encoding="utf-8")
        n_roles = len(spec.get("deep", {}).get("roles", [])) if t == "validation" else len(spec["roles"])
        print(f"{t}: {n_roles} roles, {len(edges)} edge personas → {a.out_dir}/{t}.spec.json, {t}.edge.json")


if __name__ == "__main__":
    main()
