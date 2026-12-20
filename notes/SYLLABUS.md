# LLM Engineering from Scratch to Frontier

> A visual, source-backed curriculum for ML engineers: fundamentals, architectures, training, reasoning, inference, agents, and harness engineering.

- **Version:** 1.0.0 · **Updated:** 2026-12-20
- **Estimated effort:** 14 weeks, ~120 hours
- **How to use:** Work modules in order. For each lesson: read/watch the sources, do the exercises (check them off), then finish the module checkpoint project. Track progress in the web app or with the markdown checklist.

## Primary sources
- [Ahead of AI — Sebastian Raschka](https://magazine.sebastianraschka.com/)
- [A Visual Guide series — Maarten Grootendorst](https://newsletter.maartengrootendorst.com/)
- [LLM Architecture Gallery — Sebastian Raschka](https://sebastianraschka.com/llm-architecture-gallery/)

## Visual roadmap

```mermaid
flowchart LR
  A[1. Foundations<br/>Transformers & LLM internals] --> B[2. Data & Pretraining<br/>Scaling laws, recipes]
  B --> C[3. Modern Architecture<br/>Attention, MoE, hybrids]
  C --> D[4. Fine-tuning<br/>SFT, LoRA/QLoRA/DoRA]
  D --> E[5. Post-training & Alignment<br/>RLHF, DPO, RLVR, GRPO]
  E --> F[6. Reasoning<br/>Test-time scaling, effort]
  E --> G[7. Inference & Serving<br/>KV, quantization, vLLM]
  F --> H[8. Evaluation<br/>Verifiers, judges, safety]
  G --> I[9. Agents & Harness<br/>Loop, context, tools, evals]
  H --> I
  I --> J[10. Frontier Research<br/>Reproduce, track, write]
```

## Week-by-week plan

| Week | Modules | Focus | Deliverable |
|---|---|---|---|
| 1 | 1 | Attention, transformer block, tokenization | Toy GPT forward + train |
| 2 | 1 | KV cache, sampling, full training loop | Project 1: GPT from zero |
| 3 | 2 | Scaling laws, data, modern recipes | Project 2: mini pretrain |
| 4–5 | 3 | Attention zoo, position, MoE, hybrids | Project 3: architecture fact sheets |
| 6 | 4 | SFT, LoRA/QLoRA/DoRA, forgetting | Project 4: domain fine-tune |
| 7 | 5 | RLHF, DPO, R1 pipeline, GRPO | Project 5: align + reason |
| 8–9 | 6 | Test-time scaling, effort control, reasoning evals | Project 6: inference-scaling lab |
| 10 | 7 | Prefill/decode, quantization, spec decoding | Project 7: serve & benchmark |
| 11 | 8 | Four evals, LLM judges, watermarking, agent evals | Project 8: eval harness |
| 12–13 | 9 | Harness components, context, local stack, agent evals | Project 9: build & benchmark harness |
| 14+ | 10 | Paper lists, 2026 frontier, reproduction | Project 10: reproduction + roadmap |

## Progress checklist

- [ ] **Module 1: Foundations: Transformers & LLM Internals** — Weeks 1–2
  - [ ] Attention intuition: history, encoder/decoder, and why attention was invented (2h)
  - [ ] Self-attention & multi-head attention in code (4h)
  - [ ] The transformer block, embeddings, and training loop (4h)
  - [ ] Tokenization and embeddings (3h)
  - [ ] KV cache from scratch (3h)
  - [ ] Checkpoint: Project 1 — GPT from zero
- [ ] **Module 2: Data, Pretraining & Scaling Laws** — Week 3
  - [ ] Scaling laws: Kaplan, Chinchilla, and precision (3h)
  - [ ] Pretraining and mid-training pipelines (3h)
  - [ ] Architecture recipes: Llama, Qwen, GPT-2 → GPT-oss (3h)
  - [ ] Checkpoint: Project 2 — Pretrain a mini model
- [ ] **Module 3: Modern LLM Architecture Lab** — Weeks 4–5
  - [ ] Raschka's workflow: read config + reference code (2h)
  - [ ] Attention variants: MHA, GQA, MLA, sliding window, sparse (4h)
  - [ ] Positional embeddings: learned, sinusoidal, RoPE, YaRN, ALiBi, NoPE (3h)
  - [ ] Mixture-of-Experts and capacity allocation (3h)
  - [ ] Hybrids, linear attention, SSMs, diffusion LMs, looped transformers (4h)
  - [ ] How US and Chinese open-weight models build on each other (2h)
  - [ ] Checkpoint: Project 3 — Architecture fact sheets
- [ ] **Module 4: Fine-tuning & Parameter-Efficient Adaptation** — Week 6
  - [ ] Instruction fine-tuning: formats, masking, packing (3h)
  - [ ] LoRA, QLoRA, DoRA, and adapters from scratch (4h)
  - [ ] Forgetting, evaluation, and data quality (3h)
  - [ ] Checkpoint: Project 4 — Domain fine-tune
- [ ] **Module 5: Post-training & Alignment** — Week 7
  - [ ] RLHF, PPO, and DPO (4h)
  - [ ] The DeepSeek-R1 pipeline and how reasoning models are trained (4h)
  - [ ] RLVR and GRPO in practice (4h)
  - [ ] Checkpoint: Project 5 — Align and reason
- [ ] **Module 6: Reasoning Models & Inference-Time Scaling** — Weeks 8–9
  - [ ] What is a reasoning model? Four ways to build one (3h)
  - [ ] Test-time compute scaling: self-consistency, best-of-N, search, budget forcing (4h)
  - [ ] Controlling reasoning effort: think tokens, effort modes, compressed CoT (3h)
  - [ ] Evaluating reasoning: verifiers, pass@k, contamination, process rewards (3h)
  - [ ] Checkpoint: Project 6 — Inference-scaling lab
- [ ] **Module 7: Inference Systems, Quantization & Serving** — Week 10
  - [ ] Serving mental model: prefill, decode, batching, paged attention (3h)
  - [ ] Quantization: GPTQ, AWQ, GGUF/llama.cpp, and precision trade-offs (3h)
  - [ ] Speculative decoding, multi-token prediction, and distributed serving (3h)
  - [ ] Checkpoint: Project 7 — Serve and benchmark
- [ ] **Module 8: Evaluation, Safety & Measurement** — Week 11
  - [ ] The four evaluation approaches + internal metrics (3h)
  - [ ] Building LLM judges and rubric evals (3h)
  - [ ] Safety, watermarking, detection, and agentic evals (3h)
  - [ ] Checkpoint: Project 8 — Build an eval harness
- [ ] **Module 9: AI Agents & Harness Engineering** — Weeks 12–13
  - [ ] What is an agent harness? TinyAgent → Pi → OpenCode → Hermes → OpenClaw (3h)
  - [ ] The six components of a coding agent (4h)
  - [ ] Context engineering & memory (3h)
  - [ ] Agent patterns, MCP, sub-agents, and frameworks (3h)
  - [ ] Local coding agent stack and benchmarks (3h)
  - [ ] Agent evaluation, guardrails, and threat modeling (3h)
  - [ ] Checkpoint: Project 9 — Build & benchmark your harness
- [ ] **Module 10: Frontier Research & Research Practice** — Week 14 + ongoing
  - [ ] Curated paper lists: 2023 → 2026 (3h)
  - [ ] What changed in 2025–2026 (3h)
  - [ ] Research practice: reproduce, ablate, write (4h)
  - [ ] Checkpoint: Project 10 — Reproduction + roadmap

## Curriculum

### Module 1 — Foundations: Transformers & LLM Internals (Weeks 1–2)

*Build the mental model — and the code — for how a transformer actually computes.*

**Goals**
- Explain self-attention, multi-head attention, causal masking, and the transformer block from first principles.
- Implement and train a small GPT-style model from scratch in PyTorch.
- Trace a token from text through embeddings, attention, FFN, logits, and sampling.

#### Attention intuition: history, encoder/decoder, and why attention was invented (2h)

Why RNNs hit a bottleneck, how attention broke it, and how encoder-only, decoder-only, and encoder-decoder models differ.

**Sources**
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) `paper` — The 2017 transformer paper. Read the abstract, architecture section, and Figs. 1–2.
- [Understanding Encoder and Decoder LLMs](https://magazine.sebastianraschka.com/p/understanding-encoder-and-decoder) `article`
- [Why the Original Transformer Figure Is Misleading](https://magazine.sebastianraschka.com/p/why-the-original-transformer-figure) `article`
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) `blog`

**Exercises**
- [ ] Sketch encoder-only, decoder-only, and encoder-decoder attention patterns from memory and label which tasks each suits.
- [ ] Write a 150-word answer: why is attention a content-based routing over a set of tokens?

#### Self-attention & multi-head attention in code (4h)

Scaled dot-product attention, Q/K/V projections, 1/sqrt(d_k) scaling, causal masks, head splitting, and multi-head output projection.

**Sources**
- [Understanding and Coding Self-Attention, Multi-Head Attention, Causal-Attention, and Cross-Attention](https://magazine.sebastianraschka.com/p/understanding-and-coding-self-attention) `article` — Paid deep-dive; the code also lives in the LLMs-from-scratch repo.
- [LLMs from Scratch — Chapter 3 code](https://github.com/rasbt/LLMs-from-scratch/tree/main/ch03) `code`
- [LLMs from Scratch — Chapter 4 (architecture)](https://github.com/rasbt/LLMs-from-scratch/tree/main/ch04) `code`

**Exercises**
- [ ] Implement SelfAttention in PyTorch: W_q, W_k, W_v, softmax(QKᵀ/√d_k)V, and manual causal mask.
- [ ] Rewrite it as MultiHeadAttention with explicit head reshape/transpose; assert output shapes for a toy batch.
- [ ] Explain in a comment why dividing by sqrt(d_k) keeps softmax out of saturation.

#### The transformer block, embeddings, and training loop (4h)

LayerNorm/RMSNorm placement, residual stream, FFN, output head, cross-entropy loss, AdamW, and a full training step.

**Sources**
- [Understanding Large Language Models](https://magazine.sebastianraschka.com/p/understanding-large-language-models) `article`
- [Coding LLMs from the Ground Up](https://magazine.sebastianraschka.com/p/coding-llms-from-the-ground-up) `article`
- [Karpathy: Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) `video` — Videos 1–4 build a tokenizer, bigram model, MLP, and GPT.

**Exercises**
- [ ] Write the full GPTModel forward: embeddings → position info → N blocks → final norm → linear head.
- [ ] Train on a tiny text corpus until loss decreases; print loss and perplexity.
- [ ] Implement greedy, temperature, top-k, and top-p sampling and compare outputs.

#### Tokenization and embeddings (3h)

Byte-level BPE, vocab sizes, special tokens, chat templates, and why tokenization shapes context and cost.

**Sources**
- [Karpathy: Let's build the GPT Tokenizer](https://karpathy.ai/zero-to-hero.html) `video`
- [LLMs from Scratch — BPE from scratch notebook](https://github.com/rasbt/LLMs-from-scratch/tree/main/ch02) `code`
- [Hugging Face LLM Course — Tokenizers](https://huggingface.co/learn/llm-course/chapter2/1) `course`

**Exercises**
- [ ] Implement a byte-level BPE trainer on a small corpus; merge the most frequent pair for 100 steps.
- [ ] Compare token counts of an English paragraph and a code snippet across two tokenizers.

#### KV cache from scratch (3h)

Prefill vs decode, caching K/V per layer, position tracking, reset semantics, and the memory formula for long context.

**Sources**
- [Understanding and Coding the KV Cache in LLMs from Scratch](https://magazine.sebastianraschka.com/p/coding-the-kv-cache-in-llms) `article`
- [LLMs from Scratch — KV cache code](https://github.com/rasbt/LLMs-from-scratch/tree/main/ch04/03_kv-cache) `code`

**Exercises**
- [ ] Extend your GPT with cache_k/cache_v buffers, a use_cache flag, and reset_kv_cache().
- [ ] Verify cached and uncached greedy generation produce identical tokens.
- [ ] Compute KV cache bytes for Llama-3-8B-style configs at 8K and 128K context.
- **Deliverable:** A from-scratch GPT that trains, samples, and runs cached generation.

**Checkpoint — Project 1 — GPT from zero**
Publish a notebook that trains a small GPT on a text corpus, implements KV cache, and compares cached vs uncached decoding speed and outputs. Include a diagram of your block.

- [ ] Training and sampling verified
- [ ] KV cache correctness test
- [ ] Readme with architecture sketch and loss curve

### Module 2 — Data, Pretraining & Scaling Laws (Week 3)

*Understand how raw data becomes a base model — and how to reason about compute budgets.*

**Goals**
- Explain scaling laws, compute-optimal training, and over-training.
- Describe pretraining data pipelines, filtering, deduplication, and mid-training stages.
- Design a small pretraining run and predict its loss.

#### Scaling laws: Kaplan, Chinchilla, and precision (3h)

Power-law loss vs parameters, data, and compute; 20 tokens/param rule; what happens when you over-train or quantize.

**Sources**
- [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361) `paper`
- [Training Compute-Optimal Large Language Models (Chinchilla)](https://arxiv.org/abs/2203.15556) `paper`
- [Scaling Laws for Precision](https://arxiv.org/abs/2411.04330) `paper`
- [The State of LLMs 2025](https://magazine.sebastianraschka.com/p/state-of-llms-2025) `article` — Section 1 covers the 2025 reasoning/RLVR shift and cost numbers.

**Exercises**
- [ ] Estimate compute C ≈ 6ND for a 1B-param model trained on 20B tokens; compare with Chinchilla-optimal.
- [ ] Explain why modern Llama-class models deliberately train far beyond compute-optimal on tokens.

#### Pretraining and mid-training pipelines (3h)

Data mixes, web/text/code, filtering, dedup, synthetic data, long-context stages, and how mid-training bridges to post-training.

**Sources**
- [New LLM Pre-training and Post-training Trends](https://magazine.sebastianraschka.com/p/new-llm-pre-training-and-post-training) `article`
- [Tips for LLM Pretraining and Evaluating](https://magazine.sebastianraschka.com/p/tips-for-llm-pretraining-and-evaluating-rms) `article`
- [FineWeb: decanting the web for the finest text data](https://arxiv.org/abs/2406.17557) `paper`
- [Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783) `paper` — Skim the pretraining and post-training sections.

**Exercises**
- [ ] Write a one-page data card describing a hypothetical 10B-token mix: sources, dedup, filters, eval splits.
- [ ] Define 5 quality filters for code data and justify each.

#### Architecture recipes: Llama, Qwen, GPT-2 → GPT-oss (3h)

RMSNorm, SwiGLU, RoPE, GQA, weight tying, init, LR schedules, and the evolution of the decoder block.

**Sources**
- [LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/abs/2302.13971) `paper`
- [From GPT-2 to GPT-OSS: Analyzing Modern Architectures](https://magazine.sebastianraschka.com/p/from-gpt-2-to-gpt-oss-analyzing-the) `article`
- [Qwen3 From Scratch](https://magazine.sebastianraschka.com/p/qwen3-from-scratch) `article`

**Exercises**
- [ ] Convert your GPT-2-style block to Llama-style: RMSNorm, SwiGLU, RoPE.
- [ ] Build a comparison table of GPT-2 vs Llama 3 vs Qwen3 configs (layers, d_model, heads, vocab, norm, activation, position).
- **Deliverable:** A small pretraining notebook with a data card and a loss-curve report.

**Checkpoint — Project 2 — Pretrain a mini model**
Pretrain a 10–30M parameter model on a public corpus. Report tokens seen, flops, final perplexity, and a sample generation. Compare against a naive baseline.

- [ ] Data card + splits documented
- [ ] Training log and perplexity curve
- [ ] Short analysis of what helped most

### Module 3 — Modern LLM Architecture Lab (Weeks 4–5)

*Read real model configs and code, and understand the efficiency tricks behind 2025–2026 open models.*

**Goals**
- Inspect open-weight config.json and modeling code to reconstruct an architecture.
- Explain MHA/MQA/GQA/MLA/SWA/sparse/linear/routed attention and KV cache trade-offs.
- Compare MoE, positional encodings, normalization, and stability tricks across model families.
- Sketch how US and Chinese open-weight models cross-pollinated ideas.

#### Raschka's workflow: read config + reference code (2h)

Technical reports are thin; a working reference implementation doesn't lie. Learn the config → code → sketch loop.

**Sources**
- [My Workflow for Understanding LLM Architectures](https://magazine.sebastianraschka.com/p/workflow-for-understanding-llms) `article`
- [LLM Architecture Gallery](https://sebastianraschka.com/llm-architecture-gallery/) `tool`

**Exercises**
- [ ] Pick any supported model on Hugging Face (e.g. Llama 3.2 1B) and list every field it has in config.json.
- [ ] Find modeling_<model>.py in transformers and map each config field to a line of code.

#### Attention variants: MHA, GQA, MLA, sliding window, sparse (4h)

One visual tour of the attention zoo and the KV cost each variant attacks.

**Sources**
- [A Visual Guide to Attention Variants in Modern LLMs](https://magazine.sebastianraschka.com/p/visual-attention-variants) `article`
- [The Big LLM Architecture Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison) `article`
- [GQA: Training Generalized Multi-Query Transformer Models](https://arxiv.org/abs/2305.13245) `paper`
- [DeepSeek-V2 (MLA)](https://arxiv.org/abs/2405.04434) `paper`

**Exercises**
- [ ] Derive the KV cache size per token for MHA vs GQA with 8 KV heads vs MLA latent dim 512.
- [ ] Implement GQA in your toy model by slicing K/V heads and repeating per query group.

#### Positional embeddings: learned, sinusoidal, RoPE, YaRN, ALiBi, NoPE (3h)

How position enters the transformer and how modern models extend or drop explicit encodings.

**Sources**
- [Understanding Positional Embeddings in Modern LLMs](https://magazine.sebastianraschka.com/p/understanding-positional-embeddings) `article`
- [RoFormer: Enhanced Transformer with Rotary Position Embedding](https://arxiv.org/abs/2104.09864) `paper`
- [YaRN: Efficient Context Window Extension](https://arxiv.org/abs/2309.00071) `paper`

**Exercises**
- [ ] Implement RoPE rotation and verify that <RoPE(q, m), RoPE(k, n)> depends only on m − n.
- [ ] Explain trade-offs of NoPE layers in hybrids vs learned absolute embeddings.

#### Mixture-of-Experts and capacity allocation (3h)

Routing, shared vs routed experts, fine-grained experts, load-balancing loss, and active-parameter math.

**Sources**
- [A Visual Guide to Mixture of Experts](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mixture-of-experts) `blog`
- [Switch Transformers](https://arxiv.org/abs/2101.03961) `paper`
- [DeepSeekMoE](https://arxiv.org/abs/2401.06066) `paper`
- [Mixtral of Experts](https://arxiv.org/abs/2401.04088) `paper`

**Exercises**
- [ ] Compute active params for DeepSeek-V3-style 256 experts, 9 active vs dense 671B.
- [ ] Implement top-k router + load-balancing auxiliary loss for a toy MoE layer.

#### Hybrids, linear attention, SSMs, diffusion LMs, looped transformers (4h)

Gated DeltaNet, Mamba-2, sparse attention, looped depth, diffusion LMs — what is real and what is research-only.

**Sources**
- [A Visual Guide to Mamba and State Space Models](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mamba-and-state) `blog`
- [Beyond Standard LLMs](https://magazine.sebastianraschka.com/p/beyond-standard-llms) `article`
- [Recent Developments in LLM Architectures: KV Sharing, mHC, Compressed Attention](https://magazine.sebastianraschka.com/p/recent-developments-in-llm-architectures) `article`
- [GPT-6 Astra, Looped Transformers, and Hidden Reasoning](https://magazine.sebastianraschka.com/p/gpt-6-astra-looped-transformers-and) `article`
- [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752) `paper`
- [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464) `paper`

**Exercises**
- [ ] Make an architecture fact-sheet for 3 recent open models: attention type, position, MoE layout, active/total params, context.
- [ ] Write a paragraph each on when hybrid attention helps vs where it hurts (reasoning, multi-turn, retrieval).

#### How US and Chinese open-weight models build on each other (2h)

Idea lineage — RoPE, GRPO, MLA, MoE, gated attention — and the open-weight lag to the frontier.

**Sources**
- [How US and Chinese LLMs Build on Each Other](https://magazine.sebastianraschka.com/p/how-us-and-chinese-llms-build-on) `article`
- [A Dream of Spring for Open-Weight LLMs](https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight) `article`
- [December 2026 LLM Research Roundup](https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4) `article`

**Exercises**
- [ ] Draw a timeline of 8 architecture ideas with origin lab and adopting labs.
- [ ] Update the open-weight lag table with 3 models you find today on Artificial Analysis.
- **Deliverable:** A comparison gallery of 5 modern open models generated from their actual configs.

**Checkpoint — Project 3 — Architecture fact sheets**
Produce a visual comparison of 5 modern models (one dense, one MoE GQA, one MLA, one hybrid linear, one looped or sparse). Include config-derived parameter counts and KV estimates.

- [ ] Configs inspected, not just papers
- [ ] KV/active-param math shown for each
- [ ] Hand-drawn or digital block diagrams

### Module 4 — Fine-tuning & Parameter-Efficient Adaptation (Week 6)

*Adapt foundation models with the right memory and quality trade-offs.*

**Goals**
- Choose between full fine-tuning, LoRA/QLoRA/DoRA, and adapter methods.
- Build and format supervised instruction datasets and chat templates.
- Diagnose overfitting, forgetting, and data-quality problems.

#### Instruction fine-tuning: formats, masking, packing (3h)

Chat templates, prompt token masking, packing sequences, loss curves, and common SFT bugs.

**Sources**
- [Practical Tips for Finetuning LLMs](https://magazine.sebastianraschka.com/p/practical-tips-for-finetuning-llms) `article`
- [Understanding LLM Building, Training, and Finetuning](https://magazine.sebastianraschka.com/p/llms-building-training-finetuning) `article`
- [Hugging Face LLM Course — Fine-tuning](https://huggingface.co/learn/llm-course/chapter3/1) `course`

**Exercises**
- [ ] Format 500 instruction-response pairs into a chat template and mask prompt tokens in the loss.
- [ ] Fine-tune a small model for 1 epoch and compare validation loss vs a 3-epoch run.

#### LoRA, QLoRA, DoRA, and adapters from scratch (4h)

Low-rank math, alpha/r scaling, target module choices, NF4 quantization, magnitude-direction decomposition.

**Sources**
- [LoRA and DoRA from Scratch](https://magazine.sebastianraschka.com/p/lora-and-dora-from-scratch) `article`
- [Understanding Parameter-Efficient Finetuning](https://magazine.sebastianraschka.com/p/understanding-parameter-efficient) `article`
- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) `paper`
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314) `paper`
- [DoRA: Weight-Decomposed Low-Rank Adaptation](https://arxiv.org/abs/2402.09353) `paper`

**Exercises**
- [ ] Implement LoRALayer and LinearWithLoRAMerged; verify outputs match before/after training.
- [ ] Fine-tune a 1–3B model with LoRA rank 8 on q,k,v,o and compare with rank 64 on all linear layers.
- [ ] Merge LoRA weights and confirm outputs stay equal.

#### Forgetting, evaluation, and data quality (3h)

LoRA learns less and forgets less; continual pretraining replay; contamination and small eval sets.

**Sources**
- [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673) `paper`
- [Simple and Scalable Strategies to Continually Pre-train LLMs](https://arxiv.org/abs/2403.08763) `paper`
- [Limitless: LIMO — Less is More for Reasoning](https://arxiv.org/abs/2502.03387) `paper`

**Exercises**
- [ ] Evaluate your fine-tuned model on a held-out set plus a general-knowledge set before/after.
- [ ] Write a short report on the precision/recall trade-off between LoRA and full FT you observe.
- **Deliverable:** A reproducible LoRA fine-tune repo with dataset, training config, and eval results.

**Checkpoint — Project 4 — Domain fine-tune**
Fine-tune a small open model on a domain dataset (your choice) using QLoRA. Compare base vs LoRA vs full FT on task accuracy and a general-knowledge regression check.

- [ ] Dataset and template documented
- [ ] Training/eval scripts reproducible
- [ ] Base vs LoRA vs full comparison table

### Module 5 — Post-training & Alignment (Week 7)

*From SFT to RLHF, DPO, RLVR, and distillation.*

**Goals**
- Explain RLHF, reward modeling, PPO, DPO, and preference methods.
- Walk through the DeepSeek-R1 training pipeline and why RLVR changed post-training.
- Evaluate factuality, safety, and instruction-following with the four main eval approaches.

#### RLHF, PPO, and DPO (4h)

The InstructGPT pipeline, reward model training, PPO clipping/KL penalties, and DPO's direct policy optimization.

**Sources**
- [LLM Training: RLHF and Its Alternatives](https://magazine.sebastianraschka.com/p/llm-training-rlhf-and-its-alternatives) `article`
- [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155) `paper`
- [Direct Preference Optimization](https://arxiv.org/abs/2305.18290) `paper`

**Exercises**
- [ ] Write the PPO clipped objective and the DPO loss from memory; explain what each term prevents.
- [ ] Run a DPO fine-tune on a small preference dataset and inspect chosen vs rejected log-ratios.

#### The DeepSeek-R1 pipeline and how reasoning models are trained (4h)

R1-Zero pure RL, cold-start SFT, rejection sampling, R1-Distill, accuracy + format rewards, 'Aha' moments.

**Sources**
- [Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms) `article`
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via RL](https://arxiv.org/abs/2501.12948) `paper`
- [From DeepSeek V3 to V3.2: Architecture, Sparse Attention, and RL Updates](https://magazine.sebastianraschka.com/p/technical-deepseek) `article`

**Exercises**
- [ ] Draw the R1-Zero / R1 / R1-Distill data flows and label where rewards enter.
- [ ] Explain what a format reward does and why <think> tags are cosmetic, not causal.

#### RLVR and GRPO in practice (4h)

GRPO advantage math, verifiable rewards, DAPO/Dr. GRPO fixes, and why bad updates corrupt runs.

**Sources**
- [The State of Reinforcement Learning for LLM Reasoning](https://magazine.sebastianraschka.com/p/the-state-of-llm-reasoning-model-training) `article`
- [DeepSeekMath (GRPO)](https://arxiv.org/abs/2402.03300) `paper`
- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://arxiv.org/abs/2503.14476) `paper`
- [Understanding R1-Zero-Like Training (Dr. GRPO)](https://arxiv.org/abs/2503.20783) `paper`
- [reasoning-from-scratch GRPO code](https://github.com/rasbt/reasoning-from-scratch) `code`

**Exercises**
- [ ] Implement group sampling, group-normalized advantages, and the GRPO loss for a toy verifiable task.
- [ ] Add zero-gradient filtering, token-level loss, and clip-higher; measure stability difference.
- [ ] Log reward, response length, and accuracy over training.
- **Deliverable:** A small GRPO training report showing reward and length curves.

**Checkpoint — Project 5 — Align and reason**
Take Project 4's model through DPO on a small preference set, then run a short GRPO loop on a math subset. Compare accuracy, verbosity, and failure modes.

- [ ] DPO pair loss decreases and chosen-rejected margin expands
- [ ] GRPO reward rises without length explosion or reward hacking
- [ ] Failure analysis with examples

### Module 6 — Reasoning Models & Inference-Time Scaling (Weeks 8–9)

*Teach a model to think longer, search, verify, and budget its effort.*

**Goals**
- Contrast the four families of reasoning improvements.
- Implement test-time scaling methods and measure accuracy vs token budget.
- Control reasoning effort and evaluate reasoning correctly.

#### What is a reasoning model? Four ways to build one (3h)

Inference scaling, pure RL, SFT+RL, SFT/distillation; when reasoning models help and when they overthink.

**Sources**
- [Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms) `article`
- [A Visual Guide to Reasoning LLMs](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-reasoning-llms) `blog`

**Exercises**
- [ ] For 5 tasks (summarization, translation, algebra, code debug, planning), decide whether a reasoning model is worth its cost.
- [ ] Summarize the four families in your own table with data/cost/failure mode.

#### Test-time compute scaling: self-consistency, best-of-N, search, budget forcing (4h)

Parallel vs sequential scaling, verifier-guided search, s1 budget forcing, when inference beats more parameters.

**Sources**
- [Categories of Inference-Time Scaling for Improved LLM Reasoning](https://magazine.sebastianraschka.com/p/categories-of-inference-time-scaling) `article`
- [The State of LLM Reasoning Model Inference](https://magazine.sebastianraschka.com/p/state-of-llm-reasoning-and-inference-scaling) `article`
- [Scaling LLM Test-Time Compute Optimally Can Be More Effective Than Scaling Model Parameters](https://arxiv.org/abs/2408.03314) `paper`
- [s1: Simple test-time scaling](https://arxiv.org/abs/2501.19393) `paper`

**Exercises**
- [ ] Implement self-consistency (majority vote) and best-of-N with a verifier on a math set.
- [ ] Plot accuracy against N and against total tokens generated.
- [ ] Implement budget forcing with Wait / Final Answer on a reasoning model and observe length-accuracy.

#### Controlling reasoning effort: think tokens, effort modes, compressed CoT (3h)

How hybrid on/off reasoning and low/medium/high effort settings are trained and used.

**Sources**
- [Controlling Reasoning Effort in LLMs](https://magazine.sebastianraschka.com/p/controlling-reasoning-effort-in-llms) `article`
- [Building Reasoning Models from the Ground Up (course)](https://magazine.sebastianraschka.com/p/building-reasoning-models) `video`

**Exercises**
- [ ] Inspect how a hybrid reasoning model exposes thinking on/off (e.g. Qwen3 chat template).
- [ ] Design a small experiment comparing low vs high effort settings on accuracy and cost.

#### Evaluating reasoning: verifiers, pass@k, contamination, process rewards (3h)

Benchmarks, pass@k vs pass^k, process vs outcome reward models, and why evaluation is harder than generation.

**Sources**
- [Understanding the 4 Main Approaches to LLM Evaluation](https://magazine.sebastianraschka.com/p/llm-evaluation-4-approaches) `article`
- [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050) `paper`
- [DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570) `paper`

**Exercises**
- [ ] Build a deterministic verifier for a small math/code task set.
- [ ] Compute pass@1 and pass@k for your model before and after inference scaling.
- [ ] Audit a benchmark subset for likely contamination.
- **Deliverable:** A scaling curve: accuracy vs test-time tokens for at least 3 methods.

**Checkpoint — Project 6 — Inference-scaling lab**
Take a small reasoning-capable model and compare CoT, self-consistency, best-of-N with verifier, and budget forcing on a fixed eval set. Deliver a chart and a short analysis of cost-efficiency.

- [ ] Fixed eval set with verifier
- [ ] Two or more scaling methods compared
- [ ] Token-cost vs accuracy plot and recommendation

### Module 7 — Inference Systems, Quantization & Serving (Week 10)

*Make models fast, cheap, and deployable.*

**Goals**
- Explain prefill vs decode, batching, paged attention, and prefix caching.
- Apply quantization and speculative decoding, and know their accuracy costs.
- Deploy a model with vLLM/Ollama and benchmark throughput and latency.

#### Serving mental model: prefill, decode, batching, paged attention (3h)

Why LLM serving is memory-bandwidth bound, how continuous batching works, and how vLLM fixes KV fragmentation.

**Sources**
- [Efficient Memory Management for Large Language Model Serving with PagedAttention (vLLM)](https://arxiv.org/abs/2309.06180) `paper`
- [FlashAttention](https://arxiv.org/abs/2205.14135) `paper`
- [FlashAttention-3](https://arxiv.org/abs/2407.08608) `paper`

**Exercises**
- [ ] Describe the lifecycle of a request in vLLM: tokenize, schedule, prefill, decode, detokenize.
- [ ] Measure time-to-first-token vs tokens/sec for a local model at 1K and 16K prompts.

#### Quantization: GPTQ, AWQ, GGUF/llama.cpp, and precision trade-offs (3h)

Post-training quantization, activation outliers, 4-bit and lower, and how quantization interacts with over-training.

**Sources**
- [A Visual Guide to Quantization](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization) `blog`
- [Which Quantization Method Is Right for You?](https://newsletter.maartengrootendorst.com/p/which-quantization-method-is-right) `blog`
- [GPTQ](https://arxiv.org/abs/2210.17323) `paper`
- [AWQ](https://arxiv.org/abs/2306.00978) `paper`

**Exercises**
- [ ] Quantize a model to 4-bit (GGUF/vLLM) and compare perplexity and a task benchmark vs fp16.
- [ ] Estimate memory footprint of weights + KV cache for a 32B model at 4-bit and 64K context.

#### Speculative decoding, multi-token prediction, and distributed serving (3h)

Draft models and verification, MTP heads, tensor/pipeline parallelism, and cost modeling.

**Sources**
- [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192) `paper`
- [Better & Faster Large Language Models via Multi-token Prediction](https://arxiv.org/abs/2404.19737) `paper`
- [Using Local Coding Agents (Ollama setup and speed benchmarks)](https://magazine.sebastianraschka.com/p/using-local-coding-agents) `article`

**Exercises**
- [ ] Measure tokens/sec with and without speculative decoding on a local server.
- [ ] Write a $/1M-token cost estimate for your setup including GPU hours and utilization.
- **Deliverable:** A benchmark table comparing fp16, 4-bit, and speculative decoding on latency, memory, and quality.

**Checkpoint — Project 7 — Serve and benchmark**
Deploy an open model with vLLM and Ollama, expose it behind an OpenAI-compatible endpoint, and benchmark throughput/latency across context lengths and quantization levels.

- [ ] Reproducible launch commands
- [ ] TTFT and tokens/sec at 1K/16K/64K
- [ ] Quality comparison across precisions

### Module 8 — Evaluation, Safety & Measurement (Week 11)

*If you can't measure it, you don't understand it.*

**Goals**
- Pick the right evaluation method for a task and avoid common benchmark traps.
- Build an LLM-judge rubric with calibration and agreement checks.
- Reason about safety, watermarking, and evaluation for agentic systems.

#### The four evaluation approaches + internal metrics (3h)

Multiple choice, verifiers, leaderboards, LLM-as-judge; loss/perplexity; when each is valid.

**Sources**
- [Understanding the 4 Main Approaches to LLM Evaluation](https://magazine.sebastianraschka.com/p/llm-evaluation-4-approaches) `article`
- [MMLU](https://arxiv.org/abs/2009.03300) `paper`
- [HELM: Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110) `paper`

**Exercises**
- [ ] Score a small model on an MMLU subset with letter-matching and log-prob scoring; explain the gap.
- [ ] Write a task-appropriate eval plan: dataset, metric, contamination check, and cost.

#### Building LLM judges and rubric evals (3h)

Rubric design, reference answers, position bias, pairwise vs pointwise judging, calibration.

**Sources**
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) `paper`
- [LLM-as-a-Judge survey and practice guide (arXiv 2411.15594)](https://arxiv.org/abs/2411.15594) `paper`

**Exercises**
- [ ] Write a 5-dimension rubric and a judge prompt; test it on 20 outputs and record agreement with your labels.
- [ ] Swap answer order to measure position bias.

#### Safety, watermarking, detection, and agentic evals (3h)

Text watermarking mechanics, AI text detection, prompt injection surfaces, and pass@1 vs pass^k.

**Sources**
- [How Claude Watermarks AI-Generated Text](https://magazine.sebastianraschka.com/p/claude-watermarking) `article`
- [Building an AI Text Detector From Scratch](https://magazine.sebastianraschka.com/p/ai-detector-from-scratch) `article`
- [AI Agents That Matter](https://arxiv.org/abs/2407.01502) `paper`

**Exercises**
- [ ] Implement a toy green-list watermark and a z-score detector; measure false positives on unwatermarked text.
- [ ] List the threat model for a coding agent and 5 mitigations.
- **Deliverable:** An eval report template you can reuse for every future project.

**Checkpoint — Project 8 — Build an eval harness**
Create a reusable eval repo with a verifier task, an MMLU-style subset, and an LLM-judge rubric. Run it on 2 models and report scores, cost, and known limitations.

- [ ] Deterministic verifier
- [ ] Judge with agreement statistics
- [ ] Findings memo noting contamination and bias risks

### Module 9 — AI Agents & Harness Engineering (Weeks 12–13)

*The model is the engine; the harness is the vehicle. Learn to build, audit, and evaluate the vehicle.*

**Goals**
- Explain the agent loop, the six harness components, and context engineering.
- Build a minimal coding agent from scratch, then compare real open-source harnesses.
- Set up a local model + coding harness stack and benchmark it.
- Threat-model and evaluate an agent with pass@1, pass^k, cost, and latency.

#### What is an agent harness? TinyAgent → Pi → OpenCode → Hermes → OpenClaw (3h)

Visual tour of how harnesses differ: same LLM, four different agents; code size, tools, memory, channels, and guardrails.

**Sources**
- [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) `blog`
- [A Visual Guide to LLM Agents](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-llm-agents) `blog`
- [An Illustrated Guide to AI Agents (book + TinyAgent code)](https://github.com/HandsOnLLM/An-Illustrated-Guide-To-AI-Agents) `code`

**Exercises**
- [ ] Define model vs harness vs agent in your own words and list the harness's responsibilities.
- [ ] Read TinyAgent's ~600 lines and map each module to a harness component.

#### The six components of a coding agent (4h)

Live repo context, cache-stable prompt shape, validated tools & permissions, context reduction, transcripts/memory, bounded subagents.

**Sources**
- [Components of A Coding Agent](https://magazine.sebastianraschka.com/p/components-of-a-coding-agent) `article`
- [Mini Coding Agent code (pure Python)](https://github.com/rasbt/mini-coding-agent) `code`
- [Building effective agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) `article`

**Exercises**
- [ ] Build a minimal loop: system prompt + repo summary + list/read/write/edit/bash/grep tools.
- [ ] Add schema validation, path containment, and an approval gate before writes.
- [ ] Split the prompt into stable prefix and mutable state; measure latency with prefix caching.

#### Context engineering & memory (3h)

Prompt caching, clipping, dedup, compaction/summarization, working vs durable memory, RAG vs long context, MCP.

**Sources**
- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) `article`
- [Components of A Coding Agent — sections 2 & 4](https://magazine.sebastianraschka.com/p/components-of-a-coding-agent) `article`
- [The Story Behind the RAG Pack](https://newsletter.maartengrootendorst.com/p/the-story-behind-the-rag-pack) `blog`

**Exercises**
- [ ] Implement tool-output clipping (max chars) + repeated-read dedupe and log token savings over a session.
- [ ] Add transcript compaction: summarize turns older than K and keep last N verbatim.

#### Agent patterns, MCP, sub-agents, and frameworks (3h)

ReAct, plan-and-execute, reflection, router, evaluator-optimizer, orchestrator-worker, handoffs; MCP primitives; when NOT to use agents.

**Sources**
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) `paper`
- [Model Context Protocol — introduction](https://modelcontextprotocol.io/docs/getting-started/intro) `tool`
- [Toolformer](https://arxiv.org/abs/2302.04761) `paper`
- [Reflexion](https://arxiv.org/abs/2303.11366) `paper`
- [Lilian Weng: LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) `blog`

**Exercises**
- [ ] Add a read-only subagent tool that answers a focused question and returns a bounded summary.
- [ ] Expose one local tool over MCP and call it from your harness.
- [ ] Pick one task and argue why a fixed workflow beats an agent.

#### Local coding agent stack and benchmarks (3h)

Ollama/LM Studio/vLLM/MLX, Qwen Code/Codex/Claude Code/Cline, model choice, quantization, long-context throughput, and auditing.

**Sources**
- [Using Local Coding Agents](https://magazine.sebastianraschka.com/p/using-local-coding-agents) `article`
- [local-coding-agent-evals (speed/memory benchmarks)](https://github.com/rasbt/local-coding-agent-evals) `code`
- [Polar: Agentic RL on Any Harness at Scale](https://arxiv.org/abs/2605.24220) `paper`

**Exercises**
- [ ] Install Ollama, pull a coding model, and connect Qwen Code (or Codex CLI) to it.
- [ ] Run a 1K→50K context speed/memory benchmark and a tool-calling probe.
- [ ] Audit the harness for telemetry/hook/network behavior and write down how to disable it.

#### Agent evaluation, guardrails, and threat modeling (3h)

SWE-bench/Terminal-Bench/τ-bench, pass@1 vs pass^k, sandboxing, prompt injection, approvals, observability.

**Sources**
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770) `paper`
- [SWE-agent](https://arxiv.org/abs/2405.15793) `paper`
- [τ-bench: A Benchmark for Tool-Agent-User Interaction](https://arxiv.org/abs/2406.12045) `paper`
- [AI Agents That Matter](https://arxiv.org/abs/2407.01502) `paper`

**Exercises**
- [ ] Write 10 repo tasks with deterministic success checks and run your agent 3 times each (pass@1 and pass^k).
- [ ] Add tracing for model calls, tool calls, tokens, and costs; log to JSONL.
- [ ] Run your agent on a hostile README containing a prompt injection; document what happened and the mitigation.
- **Deliverable:** A working minimal coding agent with evals, traces, and a safety note.

**Checkpoint — Project 9 — Build & benchmark your harness**
Ship a minimal coding agent (from scratch or TinyAgent-derived) and evaluate it on 10 tasks vs an off-the-shelf harness (Qwen Code or Codex CLI) on the same local model. Report pass@1, pass^3, tokens, latency, and failure taxonomy (wrong tool, bad JSON, bad plan).

- [ ] Harness supports 6+ tools, approvals, compaction, and subagent
- [ ] 10-task eval with deterministic checks
- [ ] Comparison table and failure taxonomy

### Module 10 — Frontier Research & Research Practice (Week 14 + ongoing)

*Stay current without drowning: read, reproduce, and track the right signals.*

**Goals**
- Build a weekly research routine and maintain a personal paper database.
- Track the 2025–2026 frontier: hybrid attention, looped transformers, RLVR extensions, computer use, watermarking, continual learning.
- Produce one small reproduction or original experiment per month.

#### Curated paper lists: 2023 → 2026 (3h)

Raschka's yearly lists as a map of the field; how to skim, tag, and file papers.

**Sources**
- [LLM Research Papers: The 2026 List (January to May)](https://magazine.sebastianraschka.com/p/llm-research-papers-2026-part1) `article`
- [LLM Research Papers: 2025 List Part 1](https://magazine.sebastianraschka.com/p/llm-research-papers-2025-list-one) `article`
- [LLM Research Papers: 2025 List Part 2](https://magazine.sebastianraschka.com/p/llm-research-papers-2025-part2) `article`
- [LLM Research Papers: The 2024 List](https://magazine.sebastianraschka.com/p/llm-research-papers-the-2024-list) `article`
- [10 AI Research Papers of 2023](https://magazine.sebastianraschka.com/p/10-ai-research-papers-2023) `article`

**Exercises**
- [ ] Create a paper tracker (Zotero/Obsidian/CSV) with columns: ID, theme, claim, method, relevance, reproducibility.
- [ ] Add 20 must-know papers from the reading paths in notes/SYLLABUS.md.

#### What changed in 2025–2026 (3h)

Hybrid attention dominance, Mamba-3/Gated DeltaNet-2, mHC, sparse attention, looped depth, computer-use RL, open-weight gap, continual learning.

**Sources**
- [The State of LLMs 2025: Progress, Problems, and Predictions](https://magazine.sebastianraschka.com/p/state-of-llms-2025) `article`
- [December 2026 LLM Research Roundup](https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4) `article`
- [2026 List — Architecture section](https://magazine.sebastianraschka.com/p/llm-research-papers-2026-part1) `article`
- [Nemotron 3 Super](https://arxiv.org/abs/2604.12374) `paper`
- [Mamba-3](https://arxiv.org/abs/2603.15569) `paper`

**Exercises**
- [ ] Write a 1-page 'state of the field' memo with 5 trends, 5 papers, and 3 open problems.
- [ ] Pick two 2026 papers and write a half-page critique each (claims, evidence, missing ablations).

#### Research practice: reproduce, ablate, write (4h)

Monthly reproduction habit, ablations, tracking model releases and benchmarks, writing up results.

**Sources**
- [How to Stay Up to Date on AI Research (Raschka notes + workflow)](https://magazine.sebastianraschka.com/p/workflow-for-understanding-llms) `article`
- [LLM Architecture Gallery — track releases](https://sebastianraschka.com/llm-architecture-gallery/) `tool`
- [Artificial Analysis — model benchmarks](https://artificialanalysis.ai/) `tool`
- [arXiv cs.CL new submissions](https://arxiv.org/list/cs.CL/recent) `tool`

**Exercises**
- [ ] Reproduce one small result: a GRPO variant, hybrid attention layer, looped block, or speculative decoding demo.
- [ ] Write it up with setup, results, and what surprised you; publish to your GitHub pages blog.
- [ ] Schedule a recurring 90-minute weekly paper-reading block.
- **Deliverable:** One public reproduction write-up + a personal reading routine.

**Checkpoint — Project 10 — Reproduction + roadmap**
Publish a reproduction of one 2025–2026 paper at small scale, with clean code and an honest report. Then write your next 3-month research learning plan.

- [ ] Public repo + write-up
- [ ] Evidence-backed conclusions with ablations
- [ ] Next-quarter learning plan

## Reading paths — must-know papers

### fundamentals
1. **Attention Is All You Need** — [1706.03762](https://arxiv.org/abs/1706.03762) (2017). The transformer substrate: scaled dot-product attention, multi-head attention, positional encodings.
2. **BERT: Pre-training of Deep Bidirectional Transformers** — [1810.04805](https://arxiv.org/abs/1810.04805) (2019). Encoder-only pre-train + fine-tune paradigm; masked LM.
3. **Language Models are Few-Shot Learners (GPT-3)** — [2005.14165](https://arxiv.org/abs/2005.14165) (2020). Established in-context / few-shot learning and the scaling frontier.
4. **Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer (T5)** — [1910.10683](https://arxiv.org/abs/1910.10683) (2020). Text-to-text framing for all tasks; encoder-decoder reference.
5. **RoBERTa: A Robustly Optimized BERT Pretraining Approach** — [1907.11692](https://arxiv.org/abs/1907.11692) (2019). Shows training recipe and data matter as much as architecture.
6. **Scaling Laws for Neural Language Models** — [2001.08361](https://arxiv.org/abs/2001.08361) (2020). Predictive power-law scaling of loss with params, data, compute.
7. **Training Compute-Optimal Large Language Models (Chinchilla)** — [2203.15556](https://arxiv.org/abs/2203.15556) (2022). ~20 tokens/param compute-optimal rule; small model + more data.
8. **LLaMA: Open and Efficient Foundation Language Models** — [2302.13971](https://arxiv.org/abs/2302.13971) (2023). Canonical open decoder: RMSNorm, SwiGLU, RoPE.
9. **RoFormer: Enhanced Transformer with Rotary Position Embedding** — [2104.09864](https://arxiv.org/abs/2104.09864) (2021). RoPE: relative position via rotation; used in most modern LLMs.
10. **Training Language Models to Follow Instructions with Human Feedback (InstructGPT)** — [2203.02155](https://arxiv.org/abs/2203.02155) (2022). RLHF blueprint: SFT, reward model, PPO with KL penalty.
11. **LoRA: Low-Rank Adaptation of Large Language Models** — [2106.09685](https://arxiv.org/abs/2106.09685) (2021). Default parameter-efficient fine-tuning.
12. **Chain-of-Thought Prompting Elicits Reasoning in Large Language Models** — [2201.11903](https://arxiv.org/abs/2201.11903) (2022). Intermediate reasoning steps improve accuracy.
13. **FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness** — [2205.14135](https://arxiv.org/abs/2205.14135) (2022). IO-aware exact attention kernel; the tuning of memory traffic, not FLOPs.
14. **Efficient Memory Management for Large Language Model Serving with PagedAttention (vLLM)** — [2309.06180](https://arxiv.org/abs/2309.06180) (2023). Paged KV cache; 2-4x serving throughput.

### modernArchitecture
1. **Llama 2: Open Foundation and Fine-Tuned Chat Models** — [2307.09288](https://arxiv.org/abs/2307.09288) (2023). Open post-training blueprint: SFT, rejection sampling, PPO, safety.
2. **Mamba: Linear-Time Sequence Modeling with Selective State Spaces** — [2312.00752](https://arxiv.org/abs/2312.00752) (2023). Selective SSM, linear-time sequence modeling; anchor of hybrid architectures.
3. **Mamba-2: Transformers are SSMs (Structured State Space Duality)** — [2405.21060](https://arxiv.org/abs/2405.21060) (2024). Unifies SSM and attention mathematically; faster kernels.
4. **GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints** — [2305.13245](https://arxiv.org/abs/2305.13245) (2023). Grouped-query attention; near-MHA quality with MQA-like KV cost.
5. **FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning** — [2307.08691](https://arxiv.org/abs/2307.08691) (2023). ~2x faster than FA-1; default in most stacks.
6. **FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision** — [2407.08608](https://arxiv.org/abs/2407.08608) (2024). Hopper co-design, async WGMMA/TMA, FP8.
7. **Mixtral of Experts** — [2401.04088](https://arxiv.org/abs/2401.04088) (2024). First strong open-weight sparse MoE (8 experts, top-2).
8. **DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models** — [2401.06066](https://arxiv.org/abs/2401.06066) (2024). Fine-grained expert segmentation + shared experts.
9. **DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model (MLA)** — [2405.04434](https://arxiv.org/abs/2405.04434) (2024). Multi-head latent attention: low-rank KV compression; 93.3% KV reduction.
10. **YaRN: Efficient Context Window Extension of Large Language Models** — [2309.00071](https://arxiv.org/abs/2309.00071) (2023). Standard context-extension method for RoPE models.
11. **Gated Delta Networks: Improving Mamba2 with Delta Rule** — [2412.06464](https://arxiv.org/abs/2412.06464) (2024). Gated DeltaNet combines delta-rule memory writes with data-dependent gating.

### reasoning
1. **Chain-of-Thought Prompting Elicits Reasoning in Large Language Models** — [2201.11903](https://arxiv.org/abs/2201.11903) (2022). Intermediate reasoning steps improve accuracy.
2. **Self-Consistency Improves Chain of Thought Reasoning in Language Models** — [2203.11171](https://arxiv.org/abs/2203.11171) (2022). Sample diverse chains and majority vote.
3. **Tree of Thoughts: Deliberate Problem Solving with Large Language Models** — [2305.10601](https://arxiv.org/abs/2305.10601) (2023). Search over thought steps with self-evaluation.
4. **Let's Verify Step by Step** — [2305.20050](https://arxiv.org/abs/2305.20050) (2023). Process reward models outperform outcome reward models on reasoning.
5. **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (GRPO)** — [2402.03300](https://arxiv.org/abs/2402.03300) (2024). Introduces GRPO: group-normalized advantage without a critic.
6. **Scaling LLM Test-Time Compute Optimally Can Be More Effective Than Scaling Model Parameters** — [2408.03314](https://arxiv.org/abs/2408.03314) (2024). Compute-optimal test-time scaling; can match ~14x larger models.
7. **DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning** — [2501.12948](https://arxiv.org/abs/2501.12948) (2025). RLVR + GRPO; pure RL (R1-Zero) yields reasoning and 'Aha' moments.
8. **DAPO: An Open-Source LLM Reinforcement Learning System at Scale** — [2503.14476](https://arxiv.org/abs/2503.14476) (2025). GRPO stabilization tricks: clip-higher, token-level loss, dynamic sampling.
9. **Self-Instruct: Aligning Language Models with Self-Generated Instructions** — [2212.10560](https://arxiv.org/abs/2212.10560) (2022). Bootstrap synthetic instruction data.
10. **Direct Preference Optimization: Your Language Model is Secretly a Reward Model** — [2305.18290](https://arxiv.org/abs/2305.18290) (2023). Reward-model-free preference optimization.

### agents
1. **ReAct: Synergizing Reasoning and Acting in Language Models** — [2210.03629](https://arxiv.org/abs/2210.03629) (2022). Interleaved Thought-Action-Observation loop; still the core agent loop.
2. **Toolformer: Language Models Can Teach Themselves to Use Tools** — [2302.04761](https://arxiv.org/abs/2302.04761) (2023). Self-supervised tool/API learning.
3. **Reflexion: Language Agents with Verbal Reinforcement Learning** — [2303.11366](https://arxiv.org/abs/2303.11366) (2023). Self-reflection memory loop without weight updates.
4. **Voyager: An Open-Ended Embodied Agent with Large Language Models** — [2305.16291](https://arxiv.org/abs/2305.16291) (2023). Curriculum + executable skill library.
5. **SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** — [2310.06770](https://arxiv.org/abs/2310.06770) (2023). De facto coding-agent benchmark: real issues with unit-test validation.
6. **Let's Verify Step by Step** — [2305.20050](https://arxiv.org/abs/2305.20050) (2023). Process reward models outperform outcome reward models on reasoning.
7. **AI Agents That Matter** — [2407.01502](https://arxiv.org/abs/2407.01502) (2024). Critiques agent evaluation: cost/latency, reproducibility, simplicity first.
8. **τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains** — [2406.12045](https://arxiv.org/abs/2406.12045) (2024). Pass^k; agent reliability with tool + user simulators.
9. **SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering** — [2405.15793](https://arxiv.org/abs/2405.15793) (2024). Shows the interface/harness design drives agent performance.
10. **Agentless: Demystifying LLM-based Software Engineering Agents** — [2407.01489](https://arxiv.org/abs/2407.01489) (2024). Simple fixed pipeline rivals agentic SWE systems.

## Curated visual & hands-on resources

- [Ahead of AI — Sebastian Raschka](https://magazine.sebastianraschka.com/) `newsletter` — Weekly/monthly deep-dives on LLM research, architecture, reasoning, and agents.
- [A Visual Guide to Agent Harnesses — Maarten Grootendorst](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) `visual-guide` — Same LLM in 4 harnesses: TinyAgent, Pi, OpenCode, Hermes, OpenClaw.
- [A Visual Guide to LLM Agents](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-llm-agents) `visual-guide` — Visual anatomy of agents: planning, memory, tools.
- [A Visual Guide to Reasoning LLMs](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-reasoning-llms) `visual-guide` — How reasoning models are trained and scaled.
- [A Visual Guide to Mixture of Experts](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mixture-of-experts) `visual-guide` — MoE routing, experts, capacity.
- [A Visual Guide to Quantization](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization) `visual-guide` — Quantization formats and methods.
- [A Visual Guide to Mamba and State Space Models](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mamba-and-state) `visual-guide` — SSMs explained visually.
- [LLM Architecture Gallery — Sebastian Raschka](https://sebastianraschka.com/llm-architecture-gallery/) `tool` — Visual model cards for 45+ architectures; updated continuously.
- [LLMs from Scratch (code)](https://github.com/rasbt/LLMs-from-scratch) `code` — Reference implementations: attention, KV cache, GPT, Qwen3, LoRA.
- [reasoning-from-scratch (code)](https://github.com/rasbt/reasoning-from-scratch) `code` — GRPO, evaluators, inference scaling, Qwen3 from scratch.
- [Mini Coding Agent (code)](https://github.com/rasbt/mini-coding-agent) `code` — ~600-line pure Python coding harness demonstrating the 6 components.
- [An Illustrated Guide to AI Agents (code + TinyAgent)](https://github.com/HandsOnLLM/An-Illustrated-Guide-To-AI-Agents) `code` — Educational 600-line agent harness and book visuals.
- [local-coding-agent-evals](https://github.com/rasbt/local-coding-agent-evals) `code` — Speed/memory and tool-calling benchmarks for local harnesses.
- [Neural Networks: Zero to Hero (Karpathy)](https://karpathy.ai/zero-to-hero.html) `video` — Build tokenizer, bigram, MLP, GPT, GPT-2, minimal GPT-4 from scratch.
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) `course` — Free structured course on transformers, fine-tuning, deployment.
- [The Illustrated Transformer (Jay Alammar)](https://jalammar.github.io/illustrated-transformer/) `blog` — Classic visual explanation of attention.
- [Lilian Weng: LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) `blog` — Canonical overview of planning, memory, tool use.
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) `article` — Simplicity-first agent workflows vs agents.
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) `article` — Context compaction, memory, and prompt hygiene.
- [Model Context Protocol (MCP) docs](https://modelcontextprotocol.io/docs/getting-started/intro) `tool` — Standard for exposing tools/resources/prompts to agents.
- [Artificial Analysis](https://artificialanalysis.ai/) `tool` — Independent model and agent-harness benchmarks.
- [arXiv cs.CL recent](https://arxiv.org/list/cs.CL/recent) `tool` — Daily listing to skim new LLM papers.
