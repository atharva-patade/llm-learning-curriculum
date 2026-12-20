#!/usr/bin/env python3
"""Build the static learning site and markdown study docs from data/*.json."""
from __future__ import annotations

import json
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


def arxiv_url(pid: str) -> str:
    return f"https://arxiv.org/abs/{pid}"


def render_syllabus(cur: dict, papers: dict) -> str:
    paper_by_id = {p["id"]: p for p in papers["papers"]}
    meta = cur["meta"]
    lines: list[str] = []
    lines.append(f"# {meta['title']}")
    lines.append("")
    lines.append(f"> {meta['subtitle']}")
    lines.append("")
    lines.append(f"- **Version:** {meta['version']} · **Updated:** {meta['updated']}")
    lines.append(f"- **Estimated effort:** {meta['estimatedWeeks']} weeks, ~{meta['estimatedHours']} hours")
    lines.append(f"- **How to use:** {meta['howToUse']}")
    lines.append("")
    lines.append("## Primary sources")
    for s in meta["primarySources"]:
        lines.append(f"- [{s['name']}]({s['url']})")
    lines.append("")
    lines.append("## Visual roadmap")
    lines.append("")
    lines.append("```mermaid")
    lines.append("flowchart LR")
    lines.append("  A[1. Foundations<br/>Transformers & LLM internals] --> B[2. Data & Pretraining<br/>Scaling laws, recipes]")
    lines.append("  B --> C[3. Modern Architecture<br/>Attention, MoE, hybrids]")
    lines.append("  C --> D[4. Fine-tuning<br/>SFT, LoRA/QLoRA/DoRA]")
    lines.append("  D --> E[5. Post-training & Alignment<br/>RLHF, DPO, RLVR, GRPO]")
    lines.append("  E --> F[6. Reasoning<br/>Test-time scaling, effort]")
    lines.append("  E --> G[7. Inference & Serving<br/>KV, quantization, vLLM]")
    lines.append("  F --> H[8. Evaluation<br/>Verifiers, judges, safety]")
    lines.append("  G --> I[9. Agents & Harness<br/>Loop, context, tools, evals]")
    lines.append("  H --> I")
    lines.append("  I --> J[10. Frontier Research<br/>Reproduce, track, write]")
    lines.append("```")
    lines.append("")
    lines.append("## Week-by-week plan")
    lines.append("")
    lines.append("| Week | Modules | Focus | Deliverable |")
    lines.append("|---|---|---|---|")
    lines.append("| 1 | 1 | Attention, transformer block, tokenization | Toy GPT forward + train |")
    lines.append("| 2 | 1 | KV cache, sampling, full training loop | Project 1: GPT from zero |")
    lines.append("| 3 | 2 | Scaling laws, data, modern recipes | Project 2: mini pretrain |")
    lines.append("| 4–5 | 3 | Attention zoo, position, MoE, hybrids | Project 3: architecture fact sheets |")
    lines.append("| 6 | 4 | SFT, LoRA/QLoRA/DoRA, forgetting | Project 4: domain fine-tune |")
    lines.append("| 7 | 5 | RLHF, DPO, R1 pipeline, GRPO | Project 5: align + reason |")
    lines.append("| 8–9 | 6 | Test-time scaling, effort control, reasoning evals | Project 6: inference-scaling lab |")
    lines.append("| 10 | 7 | Prefill/decode, quantization, spec decoding | Project 7: serve & benchmark |")
    lines.append("| 11 | 8 | Four evals, LLM judges, watermarking, agent evals | Project 8: eval harness |")
    lines.append("| 12–13 | 9 | Harness components, context, local stack, agent evals | Project 9: build & benchmark harness |")
    lines.append("| 14+ | 10 | Paper lists, 2026 frontier, reproduction | Project 10: reproduction + roadmap |")
    lines.append("")
    lines.append("## Progress checklist")
    lines.append("")
    for m in cur["modules"]:
        lines.append(f"- [ ] **Module {m['number']}: {m['title']}** — {m['weeks']}")
        for l in m["lessons"]:
            lines.append(f"  - [ ] {l['title']} ({l['estHours']}h)")
        lines.append(f"  - [ ] Checkpoint: {m['checkpoint']['title']}")
    lines.append("")
    lines.append("## Curriculum")
    lines.append("")
    for m in cur["modules"]:
        lines.append(f"### Module {m['number']} — {m['title']} ({m['weeks']})")
        lines.append("")
        lines.append(f"*{m['tagline']}*")
        lines.append("")
        lines.append("**Goals**")
        for g in m["goals"]:
            lines.append(f"- {g}")
        lines.append("")
        for l in m["lessons"]:
            lines.append(f"#### {l['title']} ({l['estHours']}h)")
            lines.append("")
            lines.append(l["summary"])
            lines.append("")
            lines.append("**Sources**")
            for s in l["sources"]:
                kind = s.get("kind", "link")
                note = f" — {s['note']}" if s.get("note") else ""
                lines.append(f"- [{s['title']}]({s['url']}) `{kind}`{note}")
            lines.append("")
            lines.append("**Exercises**")
            for e in l["exercises"]:
                lines.append(f"- [ ] {e}")
            if l.get("deliverable"):
                lines.append(f"- **Deliverable:** {l['deliverable']}")
            lines.append("")
        cp = m["checkpoint"]
        lines.append(f"**Checkpoint — {cp['title']}**")
        lines.append(f"{cp['description']}")
        lines.append("")
        for t in cp["tasks"]:
            lines.append(f"- [ ] {t}")
        lines.append("")
    lines.append("## Reading paths — must-know papers")
    lines.append("")
    for path, ids in papers["readingPaths"].items():
        lines.append(f"### {path}")
        for i, pid in enumerate(ids, 1):
            p = paper_by_id.get(pid)
            if p:
                lines.append(f"{i}. **{p['title']}** — [{pid}]({arxiv_url(pid)}) ({p['year']}). {p['why']}")
            else:
                lines.append(f"{i}. {pid}")
        lines.append("")
    lines.append("## Curated visual & hands-on resources")
    lines.append("")
    for r in papers["resources"]:
        lines.append(f"- [{r['title']}]({r['url']}) `{r['type']}` — {r['why']}")
    lines.append("")
    return "\n".join(lines)


def render_paper_library(papers: dict) -> str:
    lines = ["# Paper & Resource Library", "", "| Theme | Paper | Year | arXiv | Why it matters |", "|---|---|---|---|---|"]
    for p in sorted(papers["papers"], key=lambda x: (x["theme"], x["year"], x["title"])):
        star = "⭐ " if p.get("mustKnow") else ""
        lines.append(f"| {p['theme']} | {star}{p['title']} | {p['year']} | [{p['id']}]({arxiv_url(p['id'])}) | {p['why']} |")
    lines.append("")
    lines.append("## Resources")
    lines.append("")
    for r in papers["resources"]:
        lines.append(f"- [{r['title']}]({r['url']}) — {r['why']}")
    lines.append("")
    return "\n".join(lines)


def render_readme(cur: dict, papers: dict) -> str:
    meta = cur["meta"]
    total_lessons = sum(len(m["lessons"]) for m in cur["modules"])
    return f"""# {meta['title']}

> {meta['subtitle']}

## What is this?

A visual, source-backed curriculum for ML engineers who want strong LLM fundamentals, modern architecture, training, reasoning, evaluation, inference, agents, and harness engineering — and to stay current with 2025–2026 research.

- **{len(cur['modules'])} modules · {total_lessons} lessons · {meta['estimatedWeeks']} weeks (~{meta['estimatedHours']}h)**
- **{len(papers['papers'])} papers** with verified arXiv IDs, plus **{len(papers['resources'])} curated visual/hands-on resources**.
- Every lesson links to primary sources (papers, Ahead of AI posts, visual guides, code), has exercises, and each module ends with a checkpoint project.

## Quick start

1. Read the syllabus: [notes/SYLLABUS.md](./notes/SYLLABUS.md)
2. Browse the visual site locally:

   ```powershell
   python scripts/build.py
   python -m http.server 8000 --directory docs
   # open http://localhost:8000
   ```

3. Or deploy to GitHub Pages (Settings → Pages → Source: GitHub Actions). The included workflow builds and publishes `docs/`.

## How to use

{meta['howToUse']}

## Repository layout

```
.
├── data/
│   ├── curriculum.json     # source of truth: modules, lessons, sources, exercises
│   └── papers.json         # papers with arXiv IDs, resources, reading paths
├── scripts/
│   └── build.py            # regenerates docs/ + notes/ from data/
├── docs/                   # static web app (GitHub Pages)
│   ├── index.html
│   └── assets/             # app.js, style.css, *.json data copies
├── notes/
│   ├── SYLLABUS.md
│   ├── PAPERS.md
│   └── RESOURCES.md
└── .github/workflows/pages.yml
```

## Editing the curriculum

Edit `data/curriculum.json` or `data/papers.json`, then run:

```powershell
python scripts/build.py
```

Progress is stored in your browser's `localStorage` (no backend). Use **Export progress** on the home page to back it up as JSON.

## Credits & sources

Built from public work of:
- **Sebastian Raschka** — [Ahead of AI](https://magazine.sebastianraschka.com/), [LLM Architecture Gallery](https://sebastianraschka.com/llm-architecture-gallery/), [LLMs from Scratch](https://github.com/rasbt/LLMs-from-scratch)
- **Maarten Grootendorst** — [A Visual Guide series](https://newsletter.maartengrootendorst.com/)
- **Anthropic**, **Karpathy**, **Hugging Face**, and the authors of the cited papers.

Only links and short summaries are included; all rights remain with the original authors.
"""


def write_site(cur: dict, papers: dict) -> None:
    assets = DOCS / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "curriculum.json").write_text(json.dumps(cur, ensure_ascii=False), encoding="utf-8")
    (assets / "papers.json").write_text(json.dumps(papers, ensure_ascii=False), encoding="utf-8")
    (assets / "app.js").write_text(APP_JS, encoding="utf-8")
    (assets / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (DOCS / "index.html").write_text(INDEX_HTML, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")


def write_notes(cur: dict, papers: dict) -> None:
    NOTES.mkdir(parents=True, exist_ok=True)
    (NOTES / "SYLLABUS.md").write_text(render_syllabus(cur, papers), encoding="utf-8")
    (NOTES / "PAPERS.md").write_text(render_paper_library(papers), encoding="utf-8")
    res = ["# Resources", ""] + [f"- [{r['title']}]({r['url']}) `{r['type']}` — {r['why']}" for r in papers["resources"]]
    (NOTES / "RESOURCES.md").write_text("\n".join(res) + "\n", encoding="utf-8")


INDEX_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>LLM Engineering — Visual Curriculum</title>
  <link rel="stylesheet" href="assets/style.css" />
</head>
<body>
  <header class="topbar">
    <a class="brand" href="#/">🧠 LLM Engineering</a>
    <nav>
      <a href="#/">Curriculum</a>
      <a href="#/papers">Papers</a>
      <a href="#/resources">Resources</a>
      <a href="#/notes">My Notes</a>
      <a href="#/about">About</a>
    </nav>
    <div class="progress-wrap" title="Overall progress">
      <div class="progress"><div id="progress-fill"></div></div>
      <span id="progress-label">0%</span>
    </div>
  </header>
  <main id="app"></main>
  <div id="toast" class="toast"></div>
  <script src="assets/app.js"></script>
</body>
</html>
"""

STYLE_CSS = r""":root{--bg:#0b1020;--panel:#121a33;--panel2:#182345;--text:#e6ecff;--muted:#93a1c8;--line:#25315a;--accent:#4f8cff;--ok:#2fbf8f;--warn:#ffb020;--radius:14px;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;--sans:Inter,Segoe UI,Roboto,Arial,sans-serif}*{box-sizing:border-box}html,body{margin:0;padding:0}body{background:radial-gradient(1200px 600px at 10% -10%,#17224a 0,transparent 60%),var(--bg);color:var(--text);font-family:var(--sans);line-height:1.55}a{color:#9fc1ff;text-decoration:none}a:hover{text-decoration:underline}.topbar{position:sticky;top:0;z-index:20;display:flex;gap:18px;align-items:center;padding:12px 22px;background:rgba(11,16,32,.86);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}.brand{font-weight:700;font-size:17px;color:var(--text)}nav{display:flex;gap:16px;flex:1}nav a{color:var(--muted);font-size:14px}nav a.active{color:var(--text)}.progress-wrap{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--muted)}.progress{width:150px;height:8px;background:#1c2748;border-radius:99px;overflow:hidden}.progress>div{height:100%;width:0;background:linear-gradient(90deg,#4f8cff,#2fbf8f);transition:width .3s}main{max-width:1180px;margin:0 auto;padding:26px 22px 100px}h1,h2,h3{line-height:1.2}h1{font-size:30px;margin:0 0 8px}h2{font-size:22px;margin:30px 0 10px}h3{font-size:17px;margin:18px 0 8px}.muted{color:var(--muted)}.hero{background:linear-gradient(135deg,#182345,#121a33);border:1px solid var(--line);border-radius:20px;padding:26px}.stats{display:flex;gap:14px;flex-wrap:wrap;margin-top:16px}.stat{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 14px;min-width:120px}.stat b{display:block;font-size:20px}.stat span{font-size:12px;color:var(--muted)}.module-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px;margin-top:18px}.card{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:18px;position:relative;overflow:hidden;transition:transform .15s,border-color .15s}.card:hover{transform:translateY(-2px);border-color:#3a4b85}.card .bar{position:absolute;left:0;top:0;bottom:0;width:5px}.card .icon{font-size:26px}.card h3{margin:8px 0 4px}.card p{margin:0;font-size:13px;color:var(--muted)}.card .meta{display:flex;justify-content:space-between;align-items:center;margin-top:14px;font-size:12px;color:var(--muted)}.pill{display:inline-block;padding:2px 9px;border-radius:99px;font-size:11px;border:1px solid var(--line);color:var(--muted);background:var(--panel2)}.lesson{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);margin:14px 0;overflow:hidden}.lesson summary{cursor:pointer;padding:14px 18px;display:flex;gap:12px;align-items:center;list-style:none}.lesson summary::-webkit-details-marker{display:none}.lesson summary:hover{background:#162042}.lesson .body{padding:4px 20px 18px;border-top:1px solid var(--line)}.check{width:20px;height:20px;border-radius:6px;border:2px solid #3a4b85;display:inline-grid;place-items:center;flex:none;cursor:pointer;font-size:12px;background:#0f1730}.check.done{background:var(--ok);border-color:var(--ok);color:#06231a}.lesson summary .t{font-weight:600;flex:1}.hours{font-size:12px;color:var(--muted);white-space:nowrap}.sources li{margin:6px 0}.kind{font-size:10px;text-transform:uppercase;letter-spacing:.4px;padding:2px 6px;border-radius:6px;background:#1d2a52;color:#9fc1ff;margin-right:6px}.ex{list-style:none;padding-left:0}.ex li{display:flex;gap:10px;align-items:flex-start;margin:7px 0;font-size:14px}.ex li .check{margin-top:2px;width:18px;height:18px}.cp{margin-top:12px;background:var(--panel2);border:1px dashed #3a4b85;border-radius:12px;padding:14px}.btn{background:#1d2a52;color:var(--text);border:1px solid #3a4b85;border-radius:10px;padding:8px 13px;font-size:13px;cursor:pointer}.btn:hover{background:#25376b}.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}.btn.danger{background:#3a1f2c;border-color:#6b2a44}.toolbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:12px 0}.input{background:#0f1730;border:1px solid var(--line);border-radius:10px;color:var(--text);padding:8px 12px;font-size:13px;min-width:220px}.table{width:100%;border-collapse:collapse;font-size:13px}.table th,.table td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}.table th{color:var(--muted);font-weight:600;background:var(--bg)}.star{color:#ffd166}.note-area{width:100%;min-height:220px;background:#0f1730;border:1px solid var(--line);border-radius:12px;color:var(--text);padding:12px;font-family:var(--mono);font-size:13px}.toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%) translateY(20px);opacity:0;background:#162042;border:1px solid #3a4b85;padding:10px 16px;border-radius:10px;transition:.25s;pointer-events:none;font-size:13px}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}.breadcrumb{font-size:13px;color:var(--muted);margin-bottom:10px}.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}.kpi{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px}footer{margin-top:40px;color:var(--muted);font-size:12px}.roadmap{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 6px}.roadmap-step{display:flex;align-items:center;gap:8px;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:8px 12px;color:var(--text);font-size:12px}.roadmap-step:hover{border-color:#6b8cff;text-decoration:none}.roadmap-step .num{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:11px;color:#081020}.roadmap .arrow{color:var(--muted)}@media(max-width:760px){.topbar{flex-wrap:wrap}.progress{width:90px}main{padding:16px}}"""

APP_JS = r"""(function(){
  const $ = (s, el=document) => el.querySelector(s);
  const app = $('#app');
  const LS_KEY = 'llm-curriculum-progress-v1';
  const NOTES_KEY = 'llm-curriculum-notes-v1';
  let CUR = null, PAPERS = null;
  let progress = load(LS_KEY, {});
  let notes = load(NOTES_KEY, {});

  function load(key, fallback){ try { return JSON.parse(localStorage.getItem(key)) || fallback; } catch(e){ return fallback; } }
  function save(){ localStorage.setItem(LS_KEY, JSON.stringify(progress)); localStorage.setItem(NOTES_KEY, JSON.stringify(notes)); updateProgress(); }
  function toast(msg){ const t = $('#toast'); t.textContent = msg; t.classList.add('show'); setTimeout(()=>t.classList.remove('show'), 1600); }
  function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
  function isDone(id){ return !!progress[id]; }
  function toggle(id){ progress[id] = !progress[id]; if(!progress[id]) delete progress[id]; save(); }

  function counts(){
    let total = 0, done = 0;
    CUR.modules.forEach(m => {
      m.lessons.forEach(l => {
        total += 1; if (isDone(l.id)) done += 1;
        l.exercises.forEach((_, i) => { total += 1; if (isDone(l.id + ':ex:' + i)) done += 1; });
      });
      total += 1; if (isDone('cp:' + m.id)) done += 1;
      m.checkpoint.tasks.forEach((_, i) => { total += 1; if (isDone('cp:' + m.id + ':task:' + i)) done += 1; });
    });
    return {total, done};
  }

  function moduleProgress(m){
    let total = 0, done = 0;
    m.lessons.forEach(l => {
      total += 1; if (isDone(l.id)) done += 1;
      l.exercises.forEach((_, i) => { total += 1; if (isDone(l.id + ':ex:' + i)) done += 1; });
    });
    total += 1; if (isDone('cp:' + m.id)) done += 1;
    m.checkpoint.tasks.forEach((_, i) => { total += 1; if (isDone('cp:' + m.id + ':task:' + i)) done += 1; });
    return total ? Math.round(done / total * 100) : 0;
  }

  function updateProgress(){
    if(!CUR) return;
    const {total, done} = counts();
    const pct = total ? Math.round(done / total * 100) : 0;
    $('#progress-fill').style.width = pct + '%';
    $('#progress-label').textContent = pct + '%';
  }

  function home(){
    const {total, done} = counts();
    const totalLessons = CUR.modules.reduce((a,m)=>a+m.lessons.length,0);
    app.innerHTML = `
      <section class="hero">
        <h1>${esc(CUR.meta.title)}</h1>
        <p class="muted">${esc(CUR.meta.subtitle)}</p>
        <div class="stats">
          <div class="stat"><b>${CUR.modules.length}</b><span>modules</span></div>
          <div class="stat"><b>${totalLessons}</b><span>lessons</span></div>
          <div class="stat"><b>${CUR.meta.estimatedWeeks}</b><span>weeks</span></div>
          <div class="stat"><b>~${CUR.meta.estimatedHours}h</b><span>effort</span></div>
          <div class="stat"><b>${done}/${total}</b><span>items done</span></div>
        </div>
        <div class="toolbar">
          <button class="btn primary" onclick="location.hash='#/papers'">Browse papers</button>
          <button class="btn" onclick="location.hash='#/resources'">Visual guides & tools</button>
          <button class="btn" id="export-btn">Export progress</button>
          <button class="btn danger" id="reset-btn">Reset progress</button>
        </div>
      </section>
      <h2>Learning path</h2>
      <div class="roadmap">
        ${CUR.modules.map(m => `<a href="#/module/${m.id}" class="roadmap-step" style="border-color:${m.color}"><span class="num" style="background:${m.color}">${m.number}</span><span class="lbl">${esc(m.title.split(':')[0])}</span></a>`).join('<span class="arrow">→</span>')}
      </div>
      <h2>Modules</h2>
      <div class="module-grid">
        ${CUR.modules.map(m => `
          <a class="card" href="#/module/${m.id}" style="color:inherit;text-decoration:none">
            <div class="bar" style="background:${m.color}"></div>
            <div class="icon">${m.icon}</div>
            <h3>${m.number}. ${esc(m.title)}</h3>
            <p>${esc(m.tagline)}</p>
            <div class="meta"><span class="pill">${esc(m.weeks)}</span><span>${m.lessons.length} lessons · ${moduleProgress(m)}%</span></div>
          </a>`).join('')}
      </div>
      <footer>Built from <a href="https://magazine.sebastianraschka.com/" target="_blank" rel="noopener">Ahead of AI</a>, <a href="https://newsletter.maartengrootendorst.com/" target="_blank" rel="noopener">A Visual Guide series</a>, and the cited papers. Progress is stored locally in this browser.</footer>`;
    const eb = $('#export-btn');
    if (eb) eb.onclick = exportProgress;
    const rb = $('#reset-btn');
    if (rb) rb.onclick = () => { if(confirm('Reset all progress and notes?')){ progress = {}; notes = {}; save(); render(); } };
  }

  function exportProgress(){
    const blob = new Blob([JSON.stringify({progress, notes, exportedAt:new Date().toISOString()}, null, 2)], {type:'application/json'});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'llm-curriculum-progress.json';
    a.click();
    URL.revokeObjectURL(a.href);
    toast('Progress exported');
  }

  function moduleView(id){
    const m = CUR.modules.find(x => x.id === id);
    if(!m){ app.innerHTML = '<h1>Not found</h1>'; return; }
    const pct = moduleProgress(m);
    app.innerHTML = `
      <div class="breadcrumb"><a href="#/">Curriculum</a> / Module ${m.number}</div>
      <div class="hero" style="border-left:6px solid ${m.color}">
        <h1>${m.icon} ${esc(m.title)}</h1>
        <p class="muted">${esc(m.tagline)}</p>
        <div class="toolbar">
          <span class="pill">${esc(m.weeks)}</span>
          <span class="pill">${m.lessons.length} lessons</span>
          <span class="pill">${pct}% complete</span>
          <button class="btn" id="notes-btn">Open module notes</button>
        </div>
        <h3>Goals</h3>
        <ul>${m.goals.map(g => `<li>${esc(g)}</li>`).join('')}</ul>
      </div>
      ${m.lessons.map((l, li) => lessonHTML(l, li)).join('')}
      ${checkpointHTML(m)}
      <div class="toolbar"><a class="btn" href="#/">← Back to curriculum</a></div>`;
    bindChecks();
    const nb = app.querySelector('#notes-btn');
    if (nb) nb.onclick = () => noteDialog(m.id, `${m.title} — module notes`);
  }

  function lessonHTML(l, li){
    return `<details class="lesson" ${li === 0 ? 'open' : ''}>
      <summary>
        <span class="check ${isDone(l.id) ? 'done' : ''}" data-id="${l.id}">${isDone(l.id) ? '✓' : ''}</span>
        <span class="t">${esc(l.title)}</span>
        <span class="hours">${l.estHours}h</span>
      </summary>
      <div class="body">
        <p>${esc(l.summary)}</p>
        <h3>Sources</h3>
        <ul class="sources">
          ${l.sources.map(s => `<li><span class="kind">${esc(s.kind || 'link')}</span><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>${s.note ? ` — <span class="muted">${esc(s.note)}</span>` : ''}</li>`).join('')}
        </ul>
        <h3>Exercises</h3>
        <ul class="ex">
          ${l.exercises.map((e, i) => { const eid = l.id + ':ex:' + i; return `<li><span class="check ${isDone(eid) ? 'done' : ''}" data-id="${eid}">${isDone(eid) ? '✓' : ''}</span><span>${esc(e)}</span></li>`; }).join('')}
        </ul>
        ${l.deliverable ? `<p><b>Deliverable:</b> ${esc(l.deliverable)}</p>` : ''}
        <button class="btn" data-note="${l.id}">Notes for this lesson</button>
      </div>
    </details>`;
  }

  function checkpointHTML(m){
    const cid = 'cp:' + m.id;
    return `<div class="cp">
      <h3>${isDone(cid) ? '✅' : '🎯'} ${esc(m.checkpoint.title)}</h3>
      <p>${esc(m.checkpoint.description)}</p>
      <ul class="ex">
        <li><span class="check ${isDone(cid) ? 'done' : ''}" data-id="${cid}">${isDone(cid) ? '✓' : ''}</span><b>Mark checkpoint complete</b></li>
        ${m.checkpoint.tasks.map((t, i) => { const id = cid + ':task:' + i; return `<li><span class="check ${isDone(id) ? 'done' : ''}" data-id="${id}">${isDone(id) ? '✓' : ''}</span><span>${esc(t)}</span></li>`; }).join('')}
      </ul>
    </div>`;
  }

  function bindChecks(){
    app.querySelectorAll('.check[data-id]').forEach(el => {
      el.onclick = (e) => { e.preventDefault(); e.stopPropagation(); const id = el.dataset.id; toggle(id);
        el.classList.toggle('done', isDone(id)); el.textContent = isDone(id) ? '✓' : ''; updateProgress(); };
    });
    app.querySelectorAll('[data-note]').forEach(b => b.onclick = () => noteDialog(b.dataset.note, 'Lesson notes'));
  }

  function noteDialog(id, title){
    const existing = notes[id] || '';
    const div = document.createElement('div');
    div.className = 'cp';
    div.innerHTML = `<h3>${esc(title)}</h3><textarea class="note-area">${esc(existing)}</textarea><div class="toolbar"><button class="btn primary">Save</button><button class="btn">Close</button></div>`;
    app.appendChild(div);
    const box = div.querySelector('textarea');
    const btns = div.querySelectorAll('button');
    box.focus();
    btns[0].onclick = () => { notes[id] = box.value; save(); toast('Note saved'); div.remove(); };
    btns[1].onclick = () => div.remove();
    div.scrollIntoView({behavior:'smooth', block:'nearest'});
  }

  function papersView(){
    const themes = [...new Set(PAPERS.papers.map(p => p.theme))].sort();
    app.innerHTML = `
      <h1>📄 Paper Library</h1>
      <p class="muted">Curated papers with verified arXiv IDs. ⭐ = must-know.</p>
      <div class="toolbar">
        <input class="input" id="q" placeholder="Search title, author, theme..." />
        <select class="input" id="theme"><option value="">All themes</option>${themes.map(t=>`<option>${t}</option>`).join('')}</select>
        <label class="muted"><input type="checkbox" id="must" /> must-know only</label>
      </div>
      <div id="paper-table"></div>`;
    const render = () => {
      const qEl = app.querySelector('#q'), thEl = app.querySelector('#theme'), mustEl = app.querySelector('#must'), tableEl = app.querySelector('#paper-table');
      if (!qEl || !tableEl) return;
      const q = qEl.value.toLowerCase();
      const th = thEl ? thEl.value : '';
      const must = mustEl ? mustEl.checked : false;
      const rows = PAPERS.papers.filter(p => (!th || p.theme === th) && (!must || p.mustKnow) &&
        (!q || (p.title + p.id + p.authors + p.why + p.theme).toLowerCase().includes(q)));
      tableEl.innerHTML = `<table class="table"><thead><tr><th>Theme</th><th>Paper</th><th>Year</th><th>arXiv</th><th>Why it matters</th></tr></thead><tbody>
        ${rows.map(p => `<tr><td><span class="pill">${esc(p.theme)}</span></td><td>${p.mustKnow?'<span class="star">⭐</span> ':''}${esc(p.title)}<br><span class="muted">${esc(p.authors)}</span></td><td>${p.year}</td><td><a href="https://arxiv.org/abs/${esc(p.id)}" target="_blank" rel="noopener">${esc(p.id)}</a></td><td>${esc(p.why)}</td></tr>`).join('')}
      </tbody></table>`;
    };
    render();
    const qEl = app.querySelector('#q'), thEl = app.querySelector('#theme'), mustEl = app.querySelector('#must');
    if (qEl) qEl.oninput = render;
    if (thEl) thEl.onchange = render;
    if (mustEl) mustEl.onchange = render;
  }

  function resourcesView(){
    const types = [...new Set(PAPERS.resources.map(r => r.type))].sort();
    app.innerHTML = `
      <h1>🧭 Visual Guides & Tools</h1>
      <p class="muted">High-quality visual explainers, courses, code repos, and trackers.</p>
      <div class="toolbar"><select class="input" id="rtype"><option value="">All types</option>${types.map(t=>`<option>${t}</option>`).join('')}</select></div>
      <div class="module-grid" id="res-grid"></div>`;
    const render = () => {
      const tEl = app.querySelector('#rtype'), grid = app.querySelector('#res-grid');
      if (!grid) return;
      const t = tEl ? tEl.value : '';
      const rows = PAPERS.resources.filter(r => !t || r.type === t);
      grid.innerHTML = rows.map(r => `<a class="card" href="${esc(r.url)}" target="_blank" rel="noopener" style="color:inherit;text-decoration:none"><span class="pill">${esc(r.type)}</span><h3>${esc(r.title)}</h3><p>${esc(r.why)}</p></a>`).join('');
    };
    render();
    const tEl = app.querySelector('#rtype');
    if (tEl) tEl.onchange = render;
  }

  function notesView(){
    const ids = Object.keys(notes).filter(k => notes[k] && notes[k].trim() && k !== '__scratch__');
    app.innerHTML = `
      <h1>📝 My Notes</h1>
      <p class="muted">Notes live in this browser. Export them from the home page.</p>
      <div class="cp">
        <textarea class="note-area" id="scratch" placeholder="Scratchpad / learning log...">${esc(notes['__scratch__'] || '')}</textarea>
        <div class="toolbar"><button class="btn primary" id="save-scratch">Save scratchpad</button></div>
      </div>
      <h2>Lesson notes (${ids.length})</h2>
      ${ids.map(id => `<div class="cp"><h3>${esc(findTitle(id))}</h3><textarea class="note-area" data-note-id="${esc(id)}">${esc(notes[id])}</textarea><div class="toolbar"><button class="btn" data-save-note="${esc(id)}">Save</button></div></div>`).join('') || '<p class="muted">No notes yet.</p>'}`;
    const sb = app.querySelector('#save-scratch');
    if (sb) sb.onclick = () => { const ta = app.querySelector('#scratch'); if (ta) { notes['__scratch__'] = ta.value; save(); toast('Scratchpad saved'); } };
    app.querySelectorAll('[data-save-note]').forEach(b => b.onclick = () => {
      const id = b.dataset.saveNote;
      const ta = app.querySelector('textarea[data-note-id="' + id + '"]');
      if (ta) { notes[id] = ta.value; save(); toast('Saved'); }
    });
  }

  function findTitle(id){
    for(const m of CUR.modules){ for(const l of m.lessons){ if(l.id===id) return l.title; } if(m.id===id) return m.title; }
    return id;
  }

  function aboutView(){
    app.innerHTML = `
      <h1>ℹ️ About this curriculum</h1>
      <div class="grid2">
        <div class="kpi"><h3>How it works</h3><p>Every module has lessons with primary sources, exercises, and a checkpoint project. Progress and notes live in your browser (localStorage) — nothing is sent anywhere.</p></div>
        <div class="kpi"><h3>How to use it</h3><p>${esc(CUR.meta.howToUse)}</p></div>
        <div class="kpi"><h3>Source of truth</h3><p>Edit <code>data/curriculum.json</code> or <code>data/papers.json</code>, then run <code>python scripts/build.py</code>. The markdown syllabus in <code>notes/</code> is regenerated too.</p></div>
        <div class="kpi"><h3>Sources</h3><p>${CUR.meta.primarySources.map(s => `<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.name)}</a>`).join('<br>')}</p></div>
      </div>`;
  }

  function router(){
    const h = location.hash || '#/';
    document.querySelectorAll('nav a').forEach(a => {
      const href = a.getAttribute('href');
      a.classList.toggle('active', href === h || (h.startsWith('#/module') && href === '#/'));
    });
    const parts = h.replace(/^#\//, '').split('/');
    if (parts[0] === '' ) return home();
    if (parts[0] === 'module') return moduleView(parts[1]);
    if (parts[0] === 'papers') return papersView();
    if (parts[0] === 'resources') return resourcesView();
    if (parts[0] === 'notes') return notesView();
    if (parts[0] === 'about') return aboutView();
    home();
  }
  function render(){ router(); updateProgress(); }

  async function init(){
    try {
      const [c, p] = await Promise.all([
        fetch('assets/curriculum.json').then(r=>r.json()),
        fetch('assets/papers.json').then(r=>r.json())
      ]);
      CUR = c; PAPERS = p;
      updateProgress();
      window.addEventListener('hashchange', router);
      router();
    } catch (err) {
      app.innerHTML = '<h1>Failed to load curriculum data</h1><p class="muted">' + esc(String(err)) + '</p><p>Serve this folder over HTTP: <code>python -m http.server 8000 --directory docs</code></p>';
    }
  }
  init();
})();
"""


def main() -> None:
    cur = load("curriculum.json")
    papers = load("papers.json")
    write_notes(cur, papers)
    write_site(cur, papers)
    (ROOT / "README.md").write_text(render_readme(cur, papers), encoding="utf-8")
    print(f"Built {len(cur['modules'])} modules, {sum(len(m['lessons']) for m in cur['modules'])} lessons, {len(papers['papers'])} papers, {len(papers['resources'])} resources.")


if __name__ == "__main__":
    main()
