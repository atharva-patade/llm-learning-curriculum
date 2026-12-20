#!/usr/bin/env python3
"""Content review gate for LLM Notes.

Checks every essay and doc against the content review standard in DESIGN.md.
Exits non-zero if any rule is broken.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "posts.json"
FIGURES = ROOT / "scripts" / "figures.py"
DOCS = [ROOT / "DESIGN.md", ROOT / "README.md"]

EM_DASH = "\u2014"
EN_DASH = "\u2013"
VAGUE_CITE = re.compile(r"\b(research shows|studies show|a paper found|scientists say|experts agree)\b", re.I)
ARXIV_URL = re.compile(r"^https://arxiv\.org/abs/\d{4}\.\d{4,5}$")
URL_RE = re.compile(r"^https?://")


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def check_posts() -> list[str]:
    errors: list[str] = []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    posts = data["posts"]
    seen: set[str] = set()

    for p in posts:
        pid = p.get("id", "?")
        if pid in seen:
            fail(errors, f"[{pid}] duplicate id")
        seen.add(pid)

        fields = {
            "title": p.get("title", ""),
            "hook": p.get("hook", ""),
            "takeaway": p.get("takeaway", ""),
        }
        for i, para in enumerate(p.get("body", [])):
            fields[f"body[{i}]"] = para

        # 1. no em/en dashes
        for where, text in fields.items():
            if EM_DASH in text:
                fail(errors, f"[{pid}] em dash in {where}")
            if EN_DASH in text:
                fail(errors, f"[{pid}] en dash in {where}")

        # 2. citations: at least one well-formed reference
        refs = p.get("deeper") or []
        if not refs:
            fail(errors, f"[{pid}] missing primary reference (deeper)")
        for r in refs:
            title = r.get("title", "")
            url = r.get("url", "")
            if not title or not url:
                fail(errors, f"[{pid}] reference missing title or url")
                continue
            if not ARXIV_URL.match(url) and not URL_RE.match(url):
                fail(errors, f"[{pid}] reference url not arXiv/canonical: {url}")
            year = re.search(r"\b(?:19|20)\d{2}\b", title)
            if not year:
                fail(errors, f"[{pid}] reference title missing year: {title!r}")

        # 3. vague attribution in prose
        blob = " ".join(fields.values())
        for m in VAGUE_CITE.finditer(blob):
            fail(errors, f"[{pid}] vague attribution {m.group(0)!r}; cite the source instead")

        # 4. required structure / length
        if not p.get("body"):
            fail(errors, f"[{pid}] empty body")
        words = len(blob.split())
        if words > 900:
            fail(errors, f"[{pid}] too long ({words} words); keep to a 5 minute read")
        if not p.get("date") or not re.match(r"^\d{4}-\d{2}-\d{2}$", p["date"]):
            fail(errors, f"[{pid}] missing or malformed ISO date")
        if not p.get("track"):
            fail(errors, f"[{pid}] missing track")
        if not p.get("tags"):
            fail(errors, f"[{pid}] missing tags")

        # 5. figures referenced must exist and caption/credit must not be empty
        from figures import FIGURES as FIG  # local import to avoid path issues
        for f in p.get("figures", []) or []:
            key = f.get("key")
            if key not in FIG:
                fail(errors, f"[{pid}] unknown figure key {key!r}")
            elif not FIG[key].get("credit"):
                fail(errors, f"[{pid}] figure {key!r} missing credit")
            elif not FIG[key].get("caption"):
                fail(errors, f"[{pid}] figure {key!r} missing caption")

    return errors


def check_docs() -> list[str]:
    errors: list[str] = []
    for doc in DOCS:
        if not doc.exists():
            continue
        text = doc.read_text(encoding="utf-8")
        if EM_DASH in text:
            fail(errors, f"[{doc.name}] em dash found")
        if EN_DASH in text:
            fail(errors, f"[{doc.name}] en dash found")
    design = ROOT / "DESIGN.md"
    if design.exists():
        body = design.read_text(encoding="utf-8")
        for phrase in ("No em dashes", "Proper citations", "Figure credits"):
            if phrase not in body:
                fail(errors, f"[DESIGN.md] content review standard missing {phrase!r}")
    return errors


def check_figures() -> list[str]:
    errors: list[str] = []
    from figures import FIGURES
    for key, fig in FIGURES.items():
        if not fig.get("credit"):
            fail(errors, f"[figure {key!r}] missing credit")
        if not fig.get("caption"):
            fail(errors, f"[figure {key!r}] missing caption")
        if "Original" not in fig.get("credit", ""):
            fail(errors, f"[figure {key!r}] credit must mark the diagram as original")
        if "<svg" not in fig.get("svg", ""):
            fail(errors, f"[figure {key!r}] missing svg")
        for fld in ("caption", "credit"):
            text = fig.get(fld, "")
            if EM_DASH in text:
                fail(errors, f"[figure {key!r}] em dash in {fld}")
            if EN_DASH in text:
                fail(errors, f"[figure {key!r}] en dash in {fld}")
            if VAGUE_CITE.search(text):
                fail(errors, f"[figure {key!r}] vague attribution in {fld}")
    return errors


def check_notes() -> list[str]:
    errors: list[str] = []
    notes = ROOT / "notes" / "NOTES.md"
    if notes.exists():
        text = notes.read_text(encoding="utf-8")
        if EM_DASH in text:
            fail(errors, "[notes/NOTES.md] em dash found (was it rebuilt after edits?)")
        if EN_DASH in text:
            fail(errors, "[notes/NOTES.md] en dash found")
    return errors


def main() -> int:
    sys.path.insert(0, str(ROOT / "scripts"))
    errors: list[str] = []
    errors += check_posts()
    errors += check_figures()
    errors += check_docs()
    errors += check_notes()
    if errors:
        print(f"Content check failed with {len(errors)} issue(s):")
        for e in errors:
            print(" -", e)
        return 1
    data = json.loads(DATA.read_text(encoding="utf-8"))
    print(f"Content check passed: {len(data['posts'])} essays, no em dashes, citations present, figure credits complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
