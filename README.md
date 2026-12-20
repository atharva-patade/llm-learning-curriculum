# LLM Notes

> Essays on how large language models are built, trained, and put to work.

**Live:** https://atharva-patade.github.io/llm-learning-curriculum/

A small, light-themed editorial publication: 25 short original essays covering the LLM stack, from the attention matrix to the agent harness. Not a study site — no progress bars, no modules, no link dumps.

## Design

See [DESIGN.md](./DESIGN.md) for the design philosophy, palette, and type scale.

- **Paper, not panels** — warm off-white `#fbfaf7`, ink `#1d1d1f`, hairline rules.
- **Newsreader** (serif) for headlines and body, **Inter** for eyebrows, dates, and navigation.
- Single 668px reading column, 19.5px body, 1.68 line-height.
- Editorial anatomy: masthead, featured essay, dated archive, drop cap, pull-quote takeaway, prev/next.

## Structure

```
data/posts.json      # source of truth: 25 essays (title, hook, body, takeaway, date, track)
scripts/build.py     # generates docs/ + notes/NOTES.md
docs/                # static site (GitHub Pages)
  index.html         # featured essay + dated archive
  topics.html        # all essays grouped by topic
  about.html
  posts/<id>.html    # essay pages
  assets/style.css
notes/NOTES.md       # all essays as markdown
```

## Editing

Edit `data/posts.json`, then:

```powershell
python scripts\build.py
git add -A; git commit -m "Update essays"; git push
```

The GitHub Actions workflow rebuilds and republishes `docs/` to GitHub Pages.
