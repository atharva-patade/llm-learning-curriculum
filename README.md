# LLM Notes

> Short, plain-English essays on how large language models work — from attention to agent harnesses.

**Live:** https://atharva-patade.github.io/llm-learning-curriculum/

## What this is

25 original short notes (about 2 minutes each) covering the full arc of LLM engineering:

- **Foundations** — what an LLM computes, attention, quadratic cost, KV cache, RoPE, tokenization
- **Architecture** — modern block, MHA/GQA/MLA, MoE, hybrid attention
- **Training** — scaling laws, pretraining vs post-training, SFT, LoRA/QLoRA/DoRA
- **Post-training** — RLHF → DPO → RLVR, GRPO stability
- **Reasoning** — test-time compute as a budget
- **Evaluation** — the four eval methods
- **Inference** — prefill/decode, quantization, speculative decoding
- **Agents & Harness** — agents as loops, what a harness is, context engineering, trusting agents
- **Frontier** — reading research, the 2026 frontier

Each note is a short essay with a one-line hook, a takeaway, and at most one optional link to go deeper.

## Structure

```
data/posts.json        # source of truth: all notes
scripts/build.py       # generates docs/ + notes/NOTES.md
docs/                  # static site (GitHub Pages)
  index.html           # home: track filters + all notes
  posts/<id>.html      # static post pages
  tracks/<id>.html     # static track pages
  assets/              # style.css, app.js, posts.json
notes/NOTES.md         # all notes as markdown
```

## Editing

Edit `data/posts.json`, then:

```powershell
python scripts\build.py
git add -A; git commit -m "Update notes"; git push
```

The GitHub Actions workflow republishes `docs/` to GitHub Pages automatically.
