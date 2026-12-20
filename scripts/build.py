#!/usr/bin/env python3
"""Build LLM Notes: a light, editorial-style static publication from data/posts.json."""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

from figures import FIGURES

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
NOTES = ROOT / "notes"

MATH_RE = re.compile(r"(\$\$.+?\$\$|\$[^$\n]+?\$)", re.S)


def load() -> dict:
    return json.loads((DATA / "posts.json").read_text(encoding="utf-8"))


def esc(s: str) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def inline(text: str) -> str:
    """Escape HTML, keep math verbatim, then apply **bold** and `code`."""
    parts = MATH_RE.split(text)
    out_parts = []
    for i, part in enumerate(parts):
        if i % 2 == 1:
            out_parts.append(part)  # math: leave untouched for KaTeX
            continue
        chunk = esc(part)
        chunk = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", chunk)
        chunk = re.sub(r"`(.+?)`", r"<code>\1</code>", chunk)
        out_parts.append(chunk)
    return "".join(out_parts)


def has_math(data: dict) -> bool:
    for p in data["posts"]:
        blob = " ".join(p["body"]) + " " + p.get("takeaway", "")
        if MATH_RE.search(blob):
            return True
    return False


def figure_html(key: str, override_caption: str = "") -> str:
    fig = FIGURES.get(key)
    if not fig:
        return ""
    caption = override_caption or fig["caption"]
    return (
        f'<figure class="essay-figure">\n'
        f'  <div class="figure-frame">{fig["svg"]}</div>\n'
        f'  <figcaption><span class="fig-caption">{esc(caption)}</span>'
        f'<span class="fig-credit">{esc(fig["credit"])}</span></figcaption>\n'
        f'</figure>'
    )


def fmt_date(iso: str) -> str:
    try:
        d = date.fromisoformat(iso)
        return f"{d.day} {d.strftime('%B %Y')}"
    except Exception:
        return iso


def fmt_date_short(iso: str) -> str:
    try:
        d = date.fromisoformat(iso)
        return f"{d.day} {d.strftime('%B')} {d.year}"
    except Exception:
        return iso


def first_letter_html(paragraph: str) -> str:
    out = inline(paragraph)
    if not out:
        return out
    # wrap the first visible character in a drop-cap span
    out = re.sub(r"^(<[^>]+>)*", lambda m: m.group(0), out)
    return re.sub(r"^(\s*)([A-Za-z“\"'(])", r'\1<span class="dropcap">\2</span>', out, count=1)


def reading_minutes(p: dict) -> int:
    """Reading time from body word count at ~200 wpm, minimum 1 minute."""
    words = len(" ".join(p.get("body", [])).split())
    return max(1, round(words / 200))


def track_label(posts_data: dict, tid: str) -> str:
    for t in posts_data["tracks"]:
        if t["id"] == tid:
            return t["label"]
    return tid


def page(title: str, body: str, root: str = "", description: str = "", katex: bool = False) -> str:
    katex_css = ""
    katex_js = ""
    if katex:
        katex_css = (
            '\n<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous" />'
        )
        katex_js = (
            '\n<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>'
            '\n<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous" '
            'onload="renderMathInElement(document.body, {delimiters: [{left: \'$$\', right: \'$$\', display: true}, {left: \'$\', right: \'$\', display: false}], throwOnError: false});"></script>'
        )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400;1,6..72,500&display=swap" rel="stylesheet" />{katex_css}
<link rel="stylesheet" href="{root}assets/style.css" />{katex_js}
</head>
<body>
{body}
</body>
</html>"""


def masthead(root: str = "") -> str:
    return f"""<header class="masthead">
  <div class="masthead-inner">
    <a class="wordmark" href="{root}index.html">LLM Notes</a>
    <p class="tagline">Short, plain-English essays on how large language models work, from attention to agent harnesses.</p>
    <nav class="masthead-nav"><a href="{root}index.html">Essays</a><a href="{root}topics.html">Topics</a><a href="{root}about.html">About</a></nav>
  </div>
</header>"""


def footer(root: str = "", author: str = "Atharva Patade", updated: str = "") -> str:
    return f"""<footer class="colophon">
  <div class="colophon-inner">
    <p class="colophon-mark">LLM Notes</p>
    <p>Written by {esc(author)}. Short, original essays on large language models, distilled from papers, code, and practice.</p>
    <p>Last revised {esc(fmt_date_short(updated) if updated else '')}. <a href="https://github.com/atharva-patade" target="_blank" rel="noopener">GitHub</a>.</p>
  </div>
</footer>"""


def write_notes(data: dict) -> None:
    NOTES.mkdir(parents=True, exist_ok=True)
    lines = [f"# {data['meta']['title']}", "", f"_{data['meta']['tagline']}_", ""]
    for track in data["tracks"]:
        posts = [p for p in data["posts"] if p["track"] == track["id"]]
        if not posts:
            continue
        lines.append(f"## {track['label']}")
        lines.append("")
        for p in posts:
            lines.append(f"### {p['number']}. {p['title']}")
            lines.append("")
            lines.append(f"*{fmt_date(p.get('date', ''))} · {p['hook']}*")
            lines.append("")
            for para in p["body"]:
                lines.append(para)
                lines.append("")
            lines.append(f"**Takeaway.** {p['takeaway']}")
            if p.get("deeper"):
                lines.append("")
                lines.append("Reference: " + ", ".join(f"[{d['title']}]({d['url']})" for d in p["deeper"]))
            lines.append("")
    (NOTES / "NOTES.md").write_text("\n".join(lines), encoding="utf-8")


def build_index(data: dict, featured: dict, rest: list[dict]) -> str:
    author = data["meta"]["author"]
    updated = data["meta"]["updated"]
    topics = [t for t in data["tracks"] if any(p["track"] == t["id"] for p in data["posts"])]

    featured_html = f"""<section class="featured">
  <p class="eyebrow">{esc(track_label(data, featured['track']))} · {fmt_date(featured['date'])}</p>
  <h2 class="featured-title"><a href="posts/{featured['id']}.html">{esc(featured['title'])}</a></h2>
  <p class="featured-standfirst">{esc(featured['hook'])}</p>
  <p class="featured-byline">By {esc(author)}</p>
</section>"""

    rows = []
    for p in rest:
        rows.append(f"""<article class="index-item">
  <time class="index-date" datetime="{esc(p['date'])}">{fmt_date(p['date'])}</time>
  <div class="index-main">
    <h3 class="index-title"><a href="posts/{p['id']}.html">{esc(p['title'])}</a></h3>
    <p class="index-hook">{esc(p['hook'])}</p>
    <p class="index-meta">{esc(track_label(data, p['track']))} · {reading_minutes(p)} min read</p>
  </div>
</article>""")

    topics_html = " · ".join(
        f'<a href="topics.html#{esc(t["id"])}">{esc(t["label"])}</a>' for t in topics
    )

    body = f"""{masthead()}
<main class="page">
  <section class="frontmatter">
    <h1 class="page-title">Notes on language models, plainly written.</h1>
    <p class="standfirst">{len(data['posts'])} short essays on attention, architectures, training, reasoning, serving, and the harnesses that turn models into agents.</p>
  </section>
  {featured_html}
  <section class="archive">
    <h2 class="section-label">The archive</h2>
    {''.join(rows)}
  </section>
  <p class="topics-line">Browse by topic: {topics_html}</p>
</main>
{footer('', author, updated)}"""
    return page("LLM Notes: essays on how language models work", body, "",
                "Short original essays on large language models: attention, architecture, training, reasoning, inference, and agents.")


def build_post(data: dict, p: dict, prev: dict | None, nxt: dict | None, katex: bool = False) -> str:
    author = data["meta"]["author"]
    figs_by_after: dict[int, list[dict]] = {}
    for f in p.get("figures", []) or []:
        figs_by_after.setdefault(int(f.get("after", 0)), []).append(f)
    body_paras = []
    for i, para in enumerate(p["body"]):
        text = first_letter_html(para) if i == 0 else inline(para)
        body_paras.append(f"    <p>{text}</p>")
        for f in figs_by_after.get(i, []):
            body_paras.append(figure_html(f["key"], f.get("caption", "")))
    for f in figs_by_after.get(-1, []):
        body_paras.insert(0, figure_html(f["key"], f.get("caption", "")))
    body_html = "\n".join(body_paras)

    ref_html = ""
    if p.get("deeper"):
        items = []
        for d in p["deeper"]:
            items.append(f'<a href="{esc(d["url"])}" target="_blank" rel="noopener">{esc(d["title"])}</a>')
        label = "Reference" if len(items) == 1 else "References"
        ref_html = f'<p class="reference"><span class="ref-label">{label}</span> ' + "; ".join(items) + '</p>'

    tags_html = ""
    if p.get("tags"):
        tags_html = '<p class="filed">Filed under ' + " · ".join(esc(t) for t in p["tags"]) + "</p>"

    nav_html = '<nav class="post-nav">'
    if prev:
        nav_html += f'<a class="nav-prev" href="{prev["id"]}.html"><span class="nav-dir">← Previous</span><span class="nav-title">{esc(prev["title"])}</span></a>'
    else:
        nav_html += '<span></span>'
    if nxt:
        nav_html += f'<a class="nav-next" href="{nxt["id"]}.html"><span class="nav-dir">Next →</span><span class="nav-title">{esc(nxt["title"])}</span></a>'
    nav_html += '</nav>'

    body = f"""{masthead('../')}
<main class="page essay">
  <header class="essay-header">
    <p class="eyebrow"><a href="../topics.html#{esc(p['track'])}">{esc(track_label(data, p['track']))}</a> · {fmt_date(p['date'])}</p>
    <h1 class="essay-title">{esc(p['title'])}</h1>
    <p class="essay-standfirst">{esc(p['hook'])}</p>
    <p class="essay-byline">By {esc(author)} · {reading_minutes(p)} min read</p>
  </header>
  <article class="essay-body">
{body_html}
    <blockquote class="pull-takeaway"><span class="takeaway-label">Takeaway</span>{inline(p['takeaway'])}</blockquote>
    {ref_html}
    {tags_html}
  </article>
  {nav_html}
  <p class="back-line"><a href="../index.html">← All essays</a></p>
</main>
{footer('../', author, data['meta']['updated'])}"""
    return page(f"{p['title']} | {data['meta']['title']}", body, "../", p["hook"], katex=katex)


def build_topics(data: dict) -> str:
    author = data["meta"]["author"]
    sections = []
    for t in data["tracks"]:
        posts = [p for p in data["posts"] if p["track"] == t["id"]]
        if not posts:
            continue
        posts = sorted(posts, key=lambda p: p.get("date", ""))
        items = "".join(
            f'<li><span class="topic-date">{fmt_date(p["date"])}</span><a href="posts/{p["id"]}.html">{esc(p["title"])}</a></li>'
            for p in posts
        )
        sections.append(f"""<section class="topic-section" id="{esc(t['id'])}">
  <h2 class="topic-heading">{esc(t['label'])}</h2>
  <ul class="topic-list">{items}</ul>
</section>""")
    body = f"""{masthead()}
<main class="page">
  <section class="frontmatter">
    <h1 class="page-title">Topics</h1>
    <p class="standfirst">Every essay, grouped by the part of the stack it explains.</p>
  </section>
  {''.join(sections)}
</main>
{footer('', author, data['meta']['updated'])}"""
    return page(f"Topics | {data['meta']['title']}", body, "", "All essay topics.")


def build_about(data: dict) -> str:
    author = data["meta"]["author"]
    body = f"""{masthead()}
<main class="page">
  <section class="frontmatter">
    <h1 class="page-title">About</h1>
  </section>
  <article class="essay-body about-body">
    <p><span class="dropcap">L</span>LM Notes is a small publication by {esc(author)}. It collects short, self-contained essays about how large language models work, from the attention matrix to the agent harness, written for engineers who want the idea without the noise.</p>
    <p>Each piece is an original note: a few paragraphs, one thing to remember, and a short reference list to read next. No link lists, no course scaffolding, no progress bars.</p>
    <p>If something here saves you a detour, that is the point.</p>
  </article>
  <p class="back-line"><a href="index.html">← All essays</a></p>
</main>
{footer('', author, data['meta']['updated'])}"""
    return page(f"About | {data['meta']['title']}", body, "", "About LLM Notes.")


INDEX_HTML_PLACEHOLDER = ""


STYLE_CSS = r"""/* ==========================================================================
   LLM Notes: light editorial theme
   Paper, ink, hairlines. Serif for reading, grotesque for structure.
   ========================================================================== */

:root{
  --paper:#fbfaf7;
  --paper-deep:#f4f1ea;
  --ink:#1d1d1f;
  --ink-soft:#4b4b52;
  --muted:#7d7a74;
  --rule:#e6e1d7;
  --rule-strong:#cfc8ba;
  --accent:#8b2f1f;
  --accent-soft:#b25a44;
  --serif:"Newsreader", Georgia, "Times New Roman", serif;
  --sans:"Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
  --measure: 668px;
}

*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0;
  background:var(--paper);
  color:var(--ink);
  font-family:var(--serif);
  font-size:19.5px;
  line-height:1.68;
  font-optical-sizing:auto;
  -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility;
}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
a:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:2px}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.85em;background:var(--paper-deep);padding:1px 5px;border-radius:3px}
img{max-width:100%;display:block}

/* ---------- Masthead ---------- */

.masthead{
  padding:38px 24px 0;
}
.masthead-inner{
  max-width:960px;
  margin:0 auto;
  text-align:center;
  padding-bottom:22px;
  border-bottom:1px solid var(--rule-strong);
  box-shadow:0 1px 0 var(--paper), 0 2px 0 var(--rule);
}
.wordmark{
  display:inline-block;
  font-family:var(--serif);
  font-size:30px;
  font-weight:600;
  letter-spacing:-.015em;
  color:var(--ink);
  line-height:1.1;
}
.wordmark:hover{text-decoration:none;color:var(--accent)}
.tagline{
  margin:8px 0 0;
  font-family:var(--sans);
  font-size:12px;
  color:var(--muted);
  letter-spacing:.01em;
}
.masthead-nav{
  margin-top:16px;
  font-family:var(--sans);
  font-size:12px;
  letter-spacing:.08em;
  text-transform:uppercase;
}
.masthead-nav a{
  color:var(--ink-soft);
  margin:0 12px;
  padding-bottom:3px;
}
.masthead-nav a:hover{color:var(--accent);text-decoration:none}

/* ---------- Page frame ---------- */

.page{
  max-width:var(--measure);
  margin:0 auto;
  padding:56px 24px 96px;
}
.page:has(.archive){max-width:820px}

/* ---------- Front matter ---------- */

.frontmatter{
  margin-bottom:56px;
  max-width:720px;
}
.page-title{
  font-family:var(--serif);
  font-size:clamp(34px, 5vw, 48px);
  font-weight:600;
  line-height:1.12;
  letter-spacing:-.02em;
  margin:0 0 18px;
}
.standfirst{
  font-family:var(--serif);
  font-style:italic;
  font-size:21px;
  line-height:1.5;
  color:var(--ink-soft);
  margin:0;
  max-width:56ch;
}

/* ---------- Eyebrows / labels ---------- */

.eyebrow{
  font-family:var(--sans);
  font-size:11px;
  font-weight:600;
  letter-spacing:.12em;
  text-transform:uppercase;
  color:var(--accent);
  margin:0 0 14px;
}
.eyebrow a{color:var(--accent)}
.section-label{
  font-family:var(--sans);
  font-size:11px;
  font-weight:600;
  letter-spacing:.14em;
  text-transform:uppercase;
  color:var(--muted);
  margin:0 0 8px;
  padding-bottom:12px;
  border-bottom:1px solid var(--rule-strong);
}

/* ---------- Featured essay ---------- */

.featured{
  padding:6px 0 44px;
  border-bottom:1px solid var(--rule);
  margin-bottom:44px;
}
.featured-title{
  font-family:var(--serif);
  font-size:clamp(30px, 4.4vw, 40px);
  font-weight:600;
  line-height:1.16;
  letter-spacing:-.018em;
  margin:0 0 16px;
  max-width:20ch;
}
.featured-title a{color:var(--ink)}
.featured-title a:hover{color:var(--accent);text-decoration:none}
.featured-standfirst{
  font-family:var(--serif);
  font-style:italic;
  font-size:21px;
  line-height:1.5;
  color:var(--ink-soft);
  margin:0 0 18px;
  max-width:54ch;
}
.featured-byline{
  font-family:var(--sans);
  font-size:12px;
  color:var(--muted);
  margin:0;
}

/* ---------- Archive index ---------- */

.index-item{
  display:grid;
  grid-template-columns:118px 1fr;
  gap:24px;
  padding:24px 0;
  border-bottom:1px solid var(--rule);
}
.index-date{
  font-family:var(--sans);
  font-size:11.5px;
  letter-spacing:.06em;
  text-transform:uppercase;
  color:var(--muted);
  padding-top:6px;
  white-space:nowrap;
}
.index-title{
  font-family:var(--serif);
  font-size:23px;
  font-weight:500;
  line-height:1.3;
  letter-spacing:-.01em;
  margin:0 0 6px;
}
.index-title a{color:var(--ink)}
.index-title a:hover{color:var(--accent);text-decoration:none}
.index-hook{
  font-family:var(--serif);
  font-style:italic;
  font-size:17px;
  line-height:1.5;
  color:var(--ink-soft);
  margin:0 0 8px;
}
.index-meta{
  font-family:var(--sans);
  font-size:11.5px;
  color:var(--muted);
  margin:0;
}
.topics-line{
  font-family:var(--sans);
  font-size:12.5px;
  color:var(--muted);
  margin-top:36px;
}
.topics-line a{color:var(--ink-soft)}

/* ---------- Essay page ---------- */

.essay-header{
  margin-bottom:34px;
  padding-bottom:26px;
  border-bottom:1px solid var(--rule-strong);
}
.essay-title{
  font-family:var(--serif);
  font-size:clamp(34px, 5.2vw, 48px);
  font-weight:600;
  line-height:1.12;
  letter-spacing:-.022em;
  margin:0 0 18px;
}
.essay-standfirst{
  font-family:var(--serif);
  font-style:italic;
  font-size:22px;
  line-height:1.46;
  color:var(--ink-soft);
  margin:0 0 18px;
  max-width:52ch;
}
.essay-byline{
  font-family:var(--sans);
  font-size:11.5px;
  letter-spacing:.04em;
  text-transform:uppercase;
  color:var(--muted);
  margin:0;
}
.essay-body{max-width:var(--measure)}
.essay-body p{margin:0 0 24px}
.essay-body a{text-decoration:underline;text-decoration-color:var(--accent-soft);text-underline-offset:3px;text-decoration-thickness:1px}
.essay-body a:hover{text-decoration-color:var(--accent)}
.essay-body strong{font-weight:600}
.dropcap{
  float:left;
  font-family:var(--serif);
  font-size:4.35em;
  line-height:.82;
  font-weight:600;
  margin:.075em .09em 0 0;
  color:var(--ink);
}
.about-body{margin-top:0}

.pull-takeaway{
  margin:40px 0;
  padding:22px 0;
  border-top:1px solid var(--rule-strong);
  border-bottom:1px solid var(--rule-strong);
  font-family:var(--serif);
  font-style:italic;
  font-size:19.5px;
  line-height:1.55;
  color:var(--ink);
}
.takeaway-label{
  display:block;
  font-family:var(--sans);
  font-style:normal;
  font-size:10.5px;
  font-weight:600;
  letter-spacing:.14em;
  text-transform:uppercase;
  color:var(--accent);
  margin-bottom:8px;
}
.reference{
  font-family:var(--sans);
  font-size:13px;
  color:var(--muted);
  margin:0 0 10px;
}
.ref-label{
  display:inline-block;
  font-size:10.5px;
  font-weight:600;
  letter-spacing:.12em;
  text-transform:uppercase;
  color:var(--muted);
  margin-right:8px;
}
.reference a{color:var(--ink-soft)}
.filed{
  font-family:var(--sans);
  font-size:12px;
  color:var(--muted);
  margin:18px 0 0;
}

/* ---------- Figures ---------- */

.essay-figure{
  margin:36px 0 40px;
  padding:0;
}
.figure-frame{
  border-top:1px solid var(--rule-strong);
  border-bottom:1px solid var(--rule-strong);
  padding:26px 6px 22px;
  background:transparent;
}
.figure-frame svg{
  display:block;
  width:100%;
  height:auto;
  max-width:660px;
  margin:0 auto;
  overflow:visible;
}
.figure-frame .f-stroke{fill:none;stroke:var(--ink);stroke-width:1.3}
.figure-frame .f-line{fill:none;stroke:#9b958a;stroke-width:1.1}
.figure-frame .f-accent-stroke{fill:none;stroke:var(--accent);stroke-width:1.6}
.figure-frame .f-accent-fill{fill:var(--accent);stroke:none}
.figure-frame .f-label text{font-family:var(--sans);font-size:12px;fill:var(--ink);letter-spacing:.01em}
.figure-frame .f-label.f-small text,.figure-frame .f-label .f-small,.figure-frame .f-small{font-size:11px;fill:var(--ink-soft)}
.figure-frame .f-label.f-mono text,.figure-frame .f-label .f-mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11.5px;fill:var(--ink-soft)}
.figure-frame .f-label .f-accent-fill{fill:var(--accent)}
.essay-figure figcaption{
  margin-top:12px;
  font-family:var(--sans);
  font-size:12px;
  line-height:1.6;
  color:var(--ink-soft);
}
.fig-caption{display:block;margin-bottom:4px}
.fig-credit{display:block;color:var(--ink-soft);font-size:11px;font-style:italic}

/* ---------- Math ---------- */

.katex{font-size:1.02em}
.essay-body .katex-display{
  margin:26px 0;
  padding:18px 0;
  border-top:1px solid var(--rule);
  border-bottom:1px solid var(--rule);
  overflow-x:auto;
  overflow-y:hidden;
}

/* ---------- Prev / next ---------- */

.post-nav{
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:24px;
  margin:56px 0 0;
  padding-top:24px;
  border-top:1px solid var(--rule-strong);
}
.nav-prev,.nav-next{display:block;color:var(--ink)}
.nav-next{text-align:right}
.nav-dir{
  display:block;
  font-family:var(--sans);
  font-size:10.5px;
  font-weight:600;
  letter-spacing:.12em;
  text-transform:uppercase;
  color:var(--muted);
  margin-bottom:6px;
}
.nav-title{
  font-family:var(--serif);
  font-size:18px;
  font-weight:500;
  line-height:1.3;
}
.nav-prev:hover .nav-title,.nav-next:hover .nav-title{color:var(--accent)}
.back-line{font-family:var(--sans);font-size:13px;margin-top:32px}
.back-line a{color:var(--muted)}

/* ---------- Topics ---------- */

.topic-section{margin-top:40px}
.topic-heading{
  font-family:var(--serif);
  font-size:26px;
  font-weight:600;
  letter-spacing:-.01em;
  margin:0 0 6px;
  padding-bottom:10px;
  border-bottom:1px solid var(--rule-strong);
}
.topic-list{list-style:none;margin:0;padding:0}
.topic-list li{
  display:flex;
  gap:20px;
  align-items:baseline;
  padding:12px 0;
  border-bottom:1px solid var(--rule);
}
.topic-date{
  font-family:var(--sans);
  font-size:11px;
  letter-spacing:.05em;
  text-transform:uppercase;
  color:var(--muted);
  min-width:112px;
  white-space:nowrap;
}
.topic-list a{
  font-family:var(--serif);
  font-size:19px;
  color:var(--ink);
  line-height:1.35;
}
.topic-list a:hover{color:var(--accent)}

/* ---------- Colophon ---------- */

.colophon{
  border-top:1px solid var(--rule-strong);
  padding:38px 24px 64px;
  margin-top:20px;
}
.colophon-inner{
  max-width:820px;
  margin:0 auto;
  font-family:var(--sans);
  font-size:12.5px;
  line-height:1.7;
  color:var(--muted);
}
.colophon-inner p{margin:0 0 6px}
.colophon-mark{
  font-family:var(--serif);
  font-size:17px;
  font-weight:600;
  color:var(--ink);
  margin-bottom:10px !important;
}

/* ---------- Responsive ---------- */

@media (max-width:720px){
  body{font-size:18px}
  .masthead{padding:28px 18px 0}
  .page{padding:36px 18px 72px}
  .index-item{grid-template-columns:1fr;gap:4px;padding:20px 0}
  .index-date{padding-top:0}
  .index-title{font-size:21px}
  .essay-title{font-size:32px}
  .essay-standfirst{font-size:19px}
  .featured-title{font-size:28px}
  .frontmatter{margin-bottom:36px}
  .dropcap{font-size:3.7em}
  .post-nav{grid-template-columns:1fr}
  .nav-next{text-align:left}
  .topic-list li{flex-direction:column;gap:2px}
  .topic-date{min-width:0}
}

@media (prefers-reduced-motion:reduce){
  *{scroll-behavior:auto !important;transition:none !important;animation:none !important}
}

@media print{
  .masthead-nav,.post-nav,.back-line,.colophon{display:none}
  body{background:#fff;font-size:11.5pt}
  .page{padding:0}
}
"""


def main() -> None:
    data = load()
    write_notes(data)

    DOCS.mkdir(parents=True, exist_ok=True)
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    (DOCS / "assets" / "style.css").write_text(STYLE_CSS, encoding="utf-8")

    posts = sorted(data["posts"], key=lambda p: p["number"])
    featured = next((p for p in posts if p.get("featured")), posts[-1])
    rest = [p for p in posts if p["id"] != featured["id"]]
    rest_sorted = sorted(rest, key=lambda p: p.get("date", ""), reverse=True)

    (DOCS / "index.html").write_text(build_index(data, featured, rest_sorted), encoding="utf-8")
    (DOCS / "topics.html").write_text(build_topics(data), encoding="utf-8")
    (DOCS / "about.html").write_text(build_about(data), encoding="utf-8")

    post_dir = DOCS / "posts"
    post_dir.mkdir(exist_ok=True)
    for i, p in enumerate(posts):
        prev_p = posts[i - 1] if i > 0 else None
        nxt_p = posts[i + 1] if i + 1 < len(posts) else None
        blob = " ".join(p["body"]) + " " + p.get("takeaway", "")
        post_katex = bool(MATH_RE.search(blob))
        post_dir.joinpath(f"{p['id']}.html").write_text(build_post(data, p, prev_p, nxt_p, katex=post_katex), encoding="utf-8")

    # clean up stale generated assets from previous builds
    for stale in ["assets/app.js", "assets/posts.json"]:
        f = DOCS / stale
        if f.exists():
            f.unlink()

    print(f"Built editorial site: {len(posts)} essays, featured='{featured['title']}'.")


if __name__ == "__main__":
    main()
