#!/usr/bin/env python3
"""Build the LLM Notes static site from data/posts.json."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
NOTES = ROOT / "notes"


def load(name: str) -> dict:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def inline(text: str) -> str:
    """Escape HTML, then apply **bold** and `code`."""
    out = esc(text)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"`(.+?)`", r"<code>\1</code>", out)
    return out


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
            lines.append(f"> {p['hook']}")
            lines.append("")
            for para in p["body"]:
                lines.append(para)
                lines.append("")
            lines.append(f"**Takeaway:** {p['takeaway']}")
            if p.get("deeper"):
                lines.append("")
                lines.append("Go deeper: " + ", ".join(f"[{d['title']}]({d['url']})" for d in p["deeper"]))
            lines.append("")
    (NOTES / "NOTES.md").write_text("\n".join(lines), encoding="utf-8")


def write_site(data: dict) -> None:
    assets = DOCS / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "index.html").write_text(INDEX_HTML, encoding="utf-8")
    (assets / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (assets / "app.js").write_text(APP_JS, encoding="utf-8")

    posts_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    (assets / "posts.json").write_text(posts_json, encoding="utf-8")

    post_dir = DOCS / "posts"
    post_dir.mkdir(parents=True, exist_ok=True)
    for p in data["posts"]:
        post_dir.joinpath(f"{p['id']}.html").write_text(render_post_page(data, p), encoding="utf-8")

    track_dir = DOCS / "tracks"
    track_dir.mkdir(parents=True, exist_ok=True)
    for t in data["tracks"]:
        track_dir.joinpath(f"{t['id']}.html").write_text(render_track_page(data, t), encoding="utf-8")


def render_post_page(data: dict, p: dict) -> str:
    track = next(t for t in data["tracks"] if t["id"] == p["track"])
    body = "\n".join(f"    <p>{inline(para)}</p>" for para in p["body"])
    deeper = ""
    if p.get("deeper"):
        items = "".join(
            f'<li><a href="{esc(d["url"])}" target="_blank" rel="noopener">{esc(d["title"])}</a></li>'
            for d in p["deeper"]
        )
        deeper = f'<aside class="deeper"><h4>Go deeper</h4><ul>{items}</ul></aside>'
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in p.get("tags", []))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(p['title'])} — {esc(data['meta']['title'])}</title>
<meta name="description" content="{esc(p['hook'])}" />
<link rel="stylesheet" href="../assets/style.css" />
</head>
<body>
<header class="site-header"><a class="wordmark" href="../index.html">{esc(data['meta']['title'])}</a><span class="byline">{esc(data['meta']['author'])}</span></header>
<main class="post-page">
  <p class="post-kicker"><a href="../tracks/{track['id']}.html" class="pill" style="--pill:{track['color']}">{esc(track['label'])}</a> · {p['minutes']} min read</p>
  <h1 class="post-title">{esc(p['title'])}</h1>
  <p class="post-hook">{esc(p['hook'])}</p>
  <article class="post-body">
{body}
    <blockquote class="takeaway"><strong>Takeaway.</strong> {inline(p['takeaway'])}</blockquote>
    {deeper}
    <div class="post-tags">{tags}</div>
  </article>
  <hr />
  <nav class="post-nav"><a href="../index.html">← All notes</a></nav>
</main>
<footer class="site-footer">Written by {esc(data['meta']['author'])}. Last updated {esc(data['meta']['updated'])}.</footer>
</body>
</html>"""


def render_track_page(data: dict, t: dict) -> str:
    posts = [p for p in data["posts"] if p["track"] == t["id"]]
    cards = "".join(
        f'<a class="note-card" href="../posts/{p["id"]}.html"><span class="note-num">{p["number"]:02d}</span>'
        f'<span class="note-main"><strong>{esc(p["title"])}</strong><br><span class="muted">{esc(p["hook"])}</span></span>'
        f'<span class="note-time">{p["minutes"]} min</span></a>'
        for p in posts
    )
    return f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(t['label'])} — {esc(data['meta']['title'])}</title>
<link rel="stylesheet" href="../assets/style.css" /></head>
<body>
<header class="site-header"><a class="wordmark" href="../index.html">{esc(data['meta']['title'])}</a><span class="byline">{esc(data['meta']['author'])}</span></header>
<main class="post-page">
  <h1 class="post-title" style="--accent:{t['color']}">{esc(t['label'])}</h1>
  <div class="note-list">{cards}</div>
  <hr /><nav class="post-nav"><a href="../index.html">← All notes</a></nav>
</main>
<footer class="site-footer">Written by {esc(data['meta']['author'])}.</footer>
</body></html>"""


INDEX_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>LLM Notes — short essays on how LLMs work</title>
<meta name="description" content="Short, plain-English essays on large language models — attention, architecture, training, reasoning, inference, and agent harnesses." />
<link rel="stylesheet" href="assets/style.css" />
</head>
<body>
<header class="site-header">
  <a class="wordmark" href="index.html">LLM Notes</a>
  <span class="byline">Atharva Patade</span>
  <nav class="top-links"><a href="#all">All</a><a href="#tracks">Tracks</a><a href="#about">About</a></nav>
</header>
<main>
  <section class="intro">
    <h1>Short notes on how large language models work.</h1>
    <p class="lede">Plain-English essays, two to three minutes each. No link dumps, no filler — just the idea, why it matters, and one thing to remember. Read top to bottom, or pick a track.</p>
  </section>

  <section id="tracks" class="tracks-wrap">
    <div id="track-filters" class="chips"></div>
  </section>

  <section id="all" class="notes-wrap">
    <div id="note-list" class="note-list"></div>
  </section>
</main>
<footer id="about" class="site-footer">
  <p>Written by Atharva Patade. These are original study notes distilled from papers, blog posts, and hands-on practice; every note links to at most one source to go deeper.</p>
  <p>Last updated <span id="updated"></span>.</p>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""

STYLE_CSS = r""":root{--bg:#0f1115;--bg-soft:#151821;--text:#eef0f4;--muted:#9aa3b2;--line:#262b38;--accent:#7aa2ff;--radius:14px;--serif:Georgia,"Times New Roman",serif;--sans:Inter,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}*{box-sizing:border-box}html,body{margin:0;padding:0}body{background:var(--bg);color:var(--text);font-family:var(--sans);line-height:1.6;-webkit-font-smoothing:antialiased}a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}code{font-family:var(--mono);font-size:.88em;background:#1c2130;padding:1px 5px;border-radius:5px}.site-header{position:sticky;top:0;z-index:10;display:flex;align-items:center;gap:14px;padding:16px 24px;background:rgba(15,17,21,.88);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}.wordmark{font-weight:700;font-size:17px;color:var(--text);letter-spacing:-.01em}.byline{color:var(--muted);font-size:13px}.top-links{margin-left:auto;display:flex;gap:18px;font-size:13px}.top-links a{color:var(--muted)}.top-links a:hover{color:var(--text)}main{max-width:720px;margin:0 auto;padding:48px 24px 80px}.intro{padding-bottom:18px;border-bottom:1px solid var(--line);margin-bottom:24px}.intro h1{font-family:var(--serif);font-weight:600;font-size:33px;line-height:1.2;margin:0 0 14px;letter-spacing:-.01em}.lede{color:var(--muted);font-size:17px;margin:0;max-width:58ch}.chips{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 26px}.chip{font-size:12px;color:var(--muted);background:var(--bg-soft);border:1px solid var(--line);padding:6px 12px;border-radius:99px;cursor:pointer;transition:.15s}.chip:hover{color:var(--text);border-color:#3a4560}.chip.active{color:#0f1115;background:var(--text);border-color:var(--text)}.chip .dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:6px;vertical-align:middle}.note-list{display:flex;flex-direction:column}.note-card{display:flex;align-items:flex-start;gap:16px;padding:18px 4px;border-bottom:1px solid var(--line);color:var(--text)}.note-card:hover{text-decoration:none;background:rgba(255,255,255,.018)}.note-num{font-family:var(--mono);font-size:12px;color:var(--muted);padding-top:3px;min-width:24px}.note-main{flex:1}.note-main strong{font-size:17px;font-weight:600;letter-spacing:-.01em}.muted{color:var(--muted);font-size:14px}.note-time{font-size:12px;color:var(--muted);white-space:nowrap;padding-top:3px}.pill{display:inline-block;font-size:11px;letter-spacing:.03em;text-transform:uppercase;color:var(--pill,var(--accent));border:1px solid #2c3a5c;padding:3px 9px;border-radius:99px}.post-page{max-width:680px}.post-kicker{font-size:13px;color:var(--muted);margin:0 0 18px}.post-title{font-family:var(--serif);font-weight:600;font-size:38px;line-height:1.15;margin:0 0 12px;letter-spacing:-.015em}.post-hook{font-family:var(--serif);font-style:italic;color:#c9d1e0;font-size:19px;margin:0 0 28px;line-height:1.45}.post-body{font-family:var(--serif);font-size:19px;line-height:1.72}.post-body p{margin:0 0 20px}.takeaway{margin:28px 0;padding:16px 20px;border-left:3px solid var(--accent);background:var(--bg-soft);border-radius:0 10px 10px 0;font-family:var(--sans);font-size:15.5px;line-height:1.55;font-style:normal}.deeper{margin:22px 0;font-family:var(--sans);font-size:14px}.deeper h4{margin:0 0 8px;font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);font-weight:600}.deeper ul{margin:0;padding-left:18px}.deeper li{margin:4px 0}.post-tags{margin:26px 0 0;display:flex;gap:8px;flex-wrap:wrap}.tag{font-family:var(--sans);font-size:11.5px;color:var(--muted);background:var(--bg-soft);border:1px solid var(--line);padding:4px 10px;border-radius:99px}.post-nav{font-family:var(--sans);font-size:14px;margin-top:18px}.site-footer{max-width:720px;margin:0 auto;padding:28px 24px 60px;color:var(--muted);font-size:13px;border-top:1px solid var(--line)}.site-footer p{margin:6px 0}.empty{color:var(--muted);font-family:var(--sans);padding:20px 0}hr{border:0;border-top:1px solid var(--line);margin:36px 0}@media(max-width:600px){main{padding:32px 18px 60px}.intro h1{font-size:27px}.post-title{font-size:30px}.post-body{font-size:17.5px}}"""

APP_JS = r"""(function(){
  const root = document.getElementById('note-list');
  if(!root) return;
  const chipsEl = document.getElementById('track-filters');
  const updatedEl = document.getElementById('updated');
  let DATA = null, active = 'all';
  const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');

  async function load(){
    const res = await fetch('assets/posts.json');
    DATA = await res.json();
    if (updatedEl && DATA.meta && DATA.meta.updated) updatedEl.textContent = DATA.meta.updated;
    buildChips();
    render();
  }
  function buildChips(){
    const tracks = DATA.tracks;
    chipsEl.innerHTML = `<button class="chip active" data-track="all">All</button>` +
      tracks.map(t => `<button class="chip" data-track="${esc(t.id)}"><span class="dot" style="background:${esc(t.color)}"></span>${esc(t.label)}</button>`).join('');
    chipsEl.querySelectorAll('.chip').forEach(c => c.onclick = () => {
      active = c.dataset.track;
      chipsEl.querySelectorAll('.chip').forEach(x => x.classList.toggle('active', x === c));
      render();
    });
  }
  function render(){
    const posts = DATA.posts.filter(p => active === 'all' || p.track === active);
    if(!posts.length){ root.innerHTML = '<p class="empty">No notes in this track yet.</p>'; return; }
    root.innerHTML = posts.map(p => `<a class="note-card" href="posts/${esc(p.id)}.html"><span class="note-num">${String(p.number).padStart(2,'0')}</span><span class="note-main"><strong>${esc(p.title)}</strong><br><span class="muted">${esc(p.hook)}</span></span><span class="note-time">${p.minutes} min</span></a>`).join('');
  }
  load();
})();
"""


def main() -> None:
    data = load("posts.json")
    write_notes(data)
    write_site(data)
    words = sum(len(" ".join(p["body"]).split()) for p in data["posts"])
    print(f"Built {len(data['posts'])} original notes (~{words} words total, ~{words // len(data['posts'])} words/note).")


if __name__ == "__main__":
    main()
