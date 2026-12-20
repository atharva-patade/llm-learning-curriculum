#!/usr/bin/env python3
"""Merge rewrite outputs from work/rewrites/*.json and work/new/*.json into data/posts.json and scripts/figures.py.

Validates each file against the rewrite spec before merging. Backs up the old files first.
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "posts.json"
FIGURES = ROOT / "scripts" / "figures.py"
BACKUP = ROOT / "work" / "backup"
REWRITES = ROOT / "work" / "rewrites"
NEW = ROOT / "work" / "new"

EM = "\u2014"
EN = "\u2013"
VL = re.compile(r"\b(research shows|studies show|a paper found|scientists say|experts agree)\b", re.I)
YEAR = re.compile(r"\b(?:19|20)\d{2}\b")


def slugify(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s


def validate_essay(path: Path, expected_id: str | None = None) -> tuple[dict, list[str]]:
    errors: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))
    pid = data.get("id") or expected_id
    if not pid:
        errors.append(f"{path.name}: missing id")
    for field in ("title", "hook", "body", "takeaway", "deeper"):
        if not data.get(field):
            errors.append(f"{pid}: missing {field}")
    body = data.get("body") or []
    if isinstance(body, str):
        errors.append(f"{pid}: body must be a list of paragraphs")
        body = [body]
    words = len(" ".join(body).split())
    if words < 250:
        errors.append(f"{pid}: body only {words} words (need >= 250)")
    if words > 950:
        errors.append(f"{pid}: body {words} words (need <= 950)")
    texts = [data.get("title", ""), data.get("hook", ""), data.get("takeaway", "")] + body
    for i, t in enumerate(texts):
        if EM in t or EN in t:
            errors.append(f"{pid}: em/en dash in text {i}")
        if VL.search(t):
            errors.append(f"{pid}: vague attribution in text {i}")
    for ref in data.get("deeper") or []:
        if not ref.get("url") or not ref.get("title"):
            errors.append(f"{pid}: malformed reference {ref!r}")
            continue
        if not YEAR.search(ref["title"]):
            errors.append(f"{pid}: reference missing year: {ref['title']!r}")
        if not re.match(r"^https?://", ref["url"]):
            errors.append(f"{pid}: reference url not http: {ref['url']!r}")
    for k, fig in (data.get("new_figures") or {}).items():
        if "<svg" not in fig.get("svg", ""):
            errors.append(f"{pid}: new figure {k} has no svg")
        for fld in ("caption", "credit"):
            if not fig.get(fld):
                errors.append(f"{pid}: new figure {k} missing {fld}")
            elif EM in fig[fld] or EN in fig[fld]:
                errors.append(f"{pid}: new figure {k} {fld} has em/en dash")
        if "Original" not in fig.get("credit", ""):
            errors.append(f"{pid}: new figure {k} credit must contain 'Original'")
    return data, errors


def merge_figures(new_figures: dict[str, dict]) -> int:
    src = FIGURES.read_text(encoding="utf-8")
    added = 0
    for key, fig in new_figures.items():
        if f'"{key}":' in src:
            continue
        # Append a new entry at the end of the FIGURES dict (before the final closing brace)
        caption = json.dumps(fig["caption"], ensure_ascii=False)
        credit = json.dumps(fig["credit"], ensure_ascii=False)
        svg = fig["svg"].strip()
        svg_block = svg.replace('"""', '\\"\\"\\"')
        entry = (
            f'    "{key}": {{\n'
            f'        "caption": {caption},\n'
            f'        "credit": {credit},\n'
            f'        "svg": """{svg_block}""",\n'
            f'    }},\n'
        )
        idx = src.rfind("\n}")
        if idx == -1:
            raise SystemExit("figures.py structure not recognized")
        src = src[:idx] + "\n" + entry.rstrip(",\n") + "\n" + src[idx:]
        added += 1
    if added:
        FIGURES.write_text(src, encoding="utf-8")
    return added


def main() -> int:
    BACKUP.mkdir(parents=True, exist_ok=True)
    if not (BACKUP / "posts.json").exists():
        shutil.copy2(DATA, BACKUP / "posts.json")
        shutil.copy2(FIGURES, BACKUP / "figures.py")

    data = json.loads(DATA.read_text(encoding="utf-8"))
    by_id = {p["id"]: p for p in data["posts"]}
    all_errors: list[str] = []
    new_figures: dict[str, dict] = {}
    merged = 0

    for path in sorted(REWRITES.glob("*.json")):
        essay, errors = validate_essay(path)
        all_errors += errors
        pid = essay.get("id") or path.stem
        if pid not in by_id:
            all_errors.append(f"{path.name}: id {pid!r} not in posts.json")
            continue
        if not errors:
            target = by_id[pid]
            for field in ("title", "hook", "body", "takeaway", "tags", "figures", "deeper"):
                if field in essay:
                    target[field] = essay[field]
            new_figures.update(essay.get("new_figures") or {})
            merged += 1

    for path in sorted(NEW.glob("*.json")):
        essay, errors = validate_essay(path)
        all_errors += errors
        pid = essay.get("id") or path.stem
        if not errors:
            if pid in by_id:
                all_errors.append(f"{path.name}: new id {pid!r} already exists")
                continue
            by_id[pid] = {
                "id": pid,
                "number": essay.get("number", len(data["posts"]) + 1),
                "title": essay["title"],
                "hook": essay["hook"],
                "track": essay.get("track", "frontier"),
                "tags": essay.get("tags", []),
                "minutes": 3,
                "body": essay["body"],
                "takeaway": essay["takeaway"],
                "deeper": essay.get("deeper", []),
                "date": essay.get("date", "2026-12-20"),
                "featured": essay.get("featured", False),
                "figures": essay.get("figures", []),
            }
            new_figures.update(essay.get("new_figures") or {})
            data["posts"].append(by_id[pid])
            merged += 1

    if all_errors:
        print(f"Validation failed with {len(all_errors)} issue(s):")
        for e in all_errors:
            print(" -", e)
        return 1

    data["posts"].sort(key=lambda p: p.get("number", 999))
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    added = merge_figures(new_figures)
    print(f"Merged {merged} essays and {added} new figures.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
