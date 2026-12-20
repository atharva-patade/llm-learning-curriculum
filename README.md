# LLM Engineering from Scratch to Frontier

> A visual, source-backed curriculum for ML engineers: fundamentals, architectures, training, reasoning, inference, agents, and harness engineering.

## What is this?

A visual, source-backed curriculum for ML engineers who want strong LLM fundamentals, modern architecture, training, reasoning, evaluation, inference, agents, and harness engineering — and to stay current with 2025–2026 research.

- **10 modules · 39 lessons · 14 weeks (~120h)**
- **89 papers** with verified arXiv IDs, plus **22 curated visual/hands-on resources**.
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

Work modules in order. For each lesson: read/watch the sources, do the exercises (check them off), then finish the module checkpoint project. Track progress in the web app or with the markdown checklist.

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
