# LLM Notes

_Short, plain-English essays on how large language models work, from attention to agent harnesses._

## Foundations

### 1. What an LLM actually computes

*23 November 2026 · A language model isn't thinking in words. It's moving vectors.*

Strip away the chat interface and an LLM is a function. Feed it a sequence of token IDs, and it returns a probability distribution over the next token. That is the whole contract. Everything else, from conversation to code to tool use, is built by calling that function in a loop.

Inside, each token ID indexes a row in an embedding table, producing a vector. Transformer blocks then rewrite those vectors twice per layer: attention mixes information across positions, and the feed-forward network transforms each position on its own. A final linear layer projects to vocabulary logits, and softmax turns them into probabilities.

The key consequence is that the model has no memory between calls. Its only state is the tokens you hand it. If something matters, whether a rule, a file, or a correction, it has to live in the prompt or in the weights. Context is the program.

**Takeaway.** An LLM is a next-token predictor with no memory. Context is the only state you control.

Reference: [Vaswani et al., Attention Is All You Need (2017)](https://arxiv.org/abs/1706.03762)

### 2. Attention is content-based routing

*24 November 2026 · Queries match keys; softmax decides how much each value contributes.*

Attention answers one question: when updating this token, which other tokens matter, and how much? Each token projects into three vectors: a **query** (what I'm looking for), a **key** (what I offer for matching), and a **value** (what I pass along if chosen).

Scores are the dot product of query and key, divided by the square root of the head dimension, masked so a token cannot see the future, and normalized with softmax: $\mathrm{softmax}\!\left(QK^\top/\sqrt{d_k}\right)V$. Those weights blend the value vectors into a new representation. The scaling matters: without it, dot products grow with dimension and softmax saturates.

Multi-head attention simply runs this several times in parallel with different projections. Different heads can track different relationships, such as nearby syntax, long-range references, or repeated patterns, and their outputs are concatenated. Nothing is hand-coded; the routing pattern is learned.

**Takeaway.** Attention is a differentiable lookup: queries match keys, and values get blended by the match strength.

Reference: [Vaswani et al., Attention Is All You Need (2017)](https://arxiv.org/abs/1706.03762)

### 3. Why attention is quadratic, and why that's not the real problem

*25 November 2026 · N tokens means N² scores. But bandwidth, not FLOPs, is what hurts.*

With N tokens, every token compares against every other token, producing an N×N score matrix. Double the context and attention compute quadruples. That is the textbook objection to transformers.

In training it is rarely the bottleneck. Attention is memory-bound: writing that N×N matrix to GPU memory and reading it back dominates. FlashAttention made exact attention much faster by tiling the computation so the full matrix never lands in slow memory.

At inference the story shifts again. The cost of long context is not the dot products; it is the **KV cache** you must keep for every token at every layer. Nearly every modern attention variant exists to shrink that cache rather than to fix the N² math.

**Takeaway.** N² is real, but in practice memory traffic and KV-cache size are what make long context expensive.

Reference: [Dao et al., FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (2022)](https://arxiv.org/abs/2205.14135), [Pope et al., Efficiently Scaling Transformer Inference (2022)](https://arxiv.org/abs/2211.05102)

### 4. The KV cache: why long context is expensive

*26 November 2026 · Generation is cheap in math and expensive in memory.*

To generate one token, a model needs keys and values for every token before it. Without caching, each decode step would recompute them for the whole history. The KV cache stores them once and reuses them, turning each decode step from quadratic in length to linear (total generation from cubic to quadratic).

The bill is simple arithmetic: $$\mathrm{KV\ bytes} = 2 \cdot L \cdot T \cdot H_{kv} \cdot d_{head} \cdot \text{bytes}$$ At 128K context this can dwarf the model weights themselves, and it grows linearly with every turn of a conversation or every tool call in an agent loop.

This is why almost every modern architectural idea is a cache-reduction trick: share KV heads (GQA), compress them into a latent (MLA), bound attention to a window (sliding window), or replace most layers with fixed-size recurrent states (hybrids).

**Takeaway.** The KV cache is the true price of long context. Architecture innovation is mostly cache innovation.

Reference: [Pope et al., Efficiently Scaling Transformer Inference (2022)](https://arxiv.org/abs/2211.05102), [Shazeer, Fast Transformer Decoding: One Write-Head is All You Need (2019)](https://arxiv.org/abs/1911.02150)

### 5. Position: why RoPE won

*27 November 2026 · Attention is order-blind. Something has to tell it who came first.*

Self-attention treats its input as a bag of tokens: swap two words and the scores are unchanged. Early models fixed this with position vectors: GPT-2 learned one per index, the original transformer used fixed sine and cosine waves. Both tie position to absolute index and extrapolate poorly beyond the trained length.

RoPE rotates each query and key in 2D subspaces by an angle proportional to its position, $\theta_i = m/\text{base}^{2i/d}$. After rotation, the dot product depends only on the *relative* distance between two tokens: $q_m^\top k_n = f(m-n)$. It adds no parameters, extends with frequency-scaling methods such as YaRN, and still degrades beyond the trained length without them.

Newer hybrids sometimes remove explicit position from global layers entirely (NoPE), letting the causal mask carry implicit order. The trend is clear: relative, cheap, and flexible beats fixed and absolute.

**Takeaway.** RoPE won because relative position is cheap, parameter-free, and extensible.

Reference: [Su et al., RoFormer: Enhanced Transformer with Rotary Position Embedding (2021)](https://arxiv.org/abs/2104.09864), [Peng et al., YaRN: Efficient Context Window Extension of Large Language Models (2023)](https://arxiv.org/abs/2309.00071)

### 10. Tokenization is a leaky abstraction

*2 December 2026 · The model never sees characters. It sees pieces.*

Language models read token IDs, not text. A tokenizer trained with byte-pair encoding splits common strings into single tokens and rare ones into pieces. English words are often one token; unusual names, many languages, and messy code can shatter into many.

Everything downstream inherits that choice. Context limits and cost are counted in tokens. Counting letters in a word, doing digit-level arithmetic, or matching indentation depends on how the text was cut, which is why models that "know" a fact still stumble on a character-level question.

The tokenizer is frozen at pretraining time; changing it means retraining. When a model fails at a symbolic task, check the tokenization before blaming reasoning.

**Takeaway.** Tokenization is fixed, invisible, and shapes what the model can easily do. Suspect it first on character-level failures.

Reference: [Sennrich et al., Neural Machine Translation of Rare Words with Subword Units (2015)](https://arxiv.org/abs/1508.07909)

## Architecture

### 6. The modern transformer block

*28 November 2026 · Seven years of small refinements, not a reinvention.*

Put GPT-2 next to a 2026 open model and the skeleton is the same: embeddings, a stack of blocks with attention and a feed-forward network, residuals, a norm, a linear head. What changed are small, cumulative refinements.

The standard recipe now is RMSNorm instead of LayerNorm, SwiGLU instead of GELU, normalization before each sublayer, no bias terms, RoPE inside attention, and grouped-query attention. None of these is dramatic; together they make training more stable and inference cheaper at equal quality.

Recent models add stability patches for scale and long context: QK-norm to keep attention logits tame, sigmoid or SiLU gating on attention outputs to damp attention sinks, and sometimes squared-ReLU feed-forward layers. They are fixes for problems that only appear at scale.

**Takeaway.** The architecture barely changed. The recipe (normalization, activations, attention shapes) got sharper.

Reference: [Touvron et al., Llama 2: Open Foundation and Fine-Tuned Chat Models (2023)](https://arxiv.org/abs/2307.09288), [Touvron et al., LLaMA: Open and Efficient Foundation Language Models (2023)](https://arxiv.org/abs/2302.13971)

### 7. From MHA to GQA to MLA: the KV-cache wars

*29 November 2026 · Three ways to shrink the cache, three different trade-offs.*

Multi-head attention gives every query head its own keys and values. Best quality, worst cache: one KV pair per head per token.

Grouped-query attention (GQA) shares a small number of KV heads across groups of query heads. Quality stays close to MHA while the cache drops by the group size. It is simple to implement, easy to train, and now the default in Llama, Qwen, and Gemma.

Multi-head latent attention (MLA) takes a different route: compress keys and values into a low-rank latent vector and decompress them at inference. Ablations in the MLA paper show it can match or beat MHA quality while cutting the cache further, at the cost of a more intricate implementation. GQA is the pragmatic default; MLA is what you choose when memory is the binding constraint.

**Takeaway.** GQA buys most of the cache savings with almost no complexity. MLA buys more, at the price of implementation complexity.

Reference: [DeepSeek-AI, DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model (2024)](https://arxiv.org/abs/2405.04434), [Ainslie et al., GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints (2023)](https://arxiv.org/abs/2305.13245)

### 8. Mixture of Experts: capacity without compute

*30 November 2026 · More parameters, same electrons per token.*

A mixture-of-experts layer replaces one feed-forward network with many expert networks plus a router. For each token, the router activates only a few experts. Total parameters grow; compute per token does not.

DeepSeek-V3 is the classic illustration: 671B parameters in total, roughly 37B active for any token ($\approx 5.5\%$). Most of the model sits unused at any given moment, storing knowledge the router can pull when it is relevant.

The difficulty is routing. If one expert wins too often it collapses and the rest never train, which is why load-balancing losses are standard. Shared experts that run for every token, and fine-grained experts that specialize more narrowly, tend to improve quality. MoE is a bet that sparse access to a large parameter store beats dense access to a smaller one.

**Takeaway.** MoE decouples knowledge capacity from per-token compute, though not from memory: every expert still has to be loaded.

Reference: [DeepSeek-AI, DeepSeek-V3 Technical Report (2024)](https://arxiv.org/abs/2412.19437), [Fedus et al., Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity (2022)](https://arxiv.org/abs/2101.03961)

### 9. Hybrid attention: when full attention is too expensive

*1 December 2026 · The 2026 move: cheap layers most of the time, full attention on occasion.*

The strongest open models of 2026 rarely use full attention in every layer. Instead they interleave cheap sequence layers (Mamba-2 state spaces, Gated DeltaNet linear attention, sliding windows, sparse attention) with occasional full-attention layers, often in a 3:1 ratio.

The trade-off is real. Recurrent and linear layers keep a fixed-size state: constant memory per token and smooth scaling to long streams, but weaker exact recall. Full attention restores precise lookup at quadratic cost. Mixing them keeps most of the efficiency and most of the recall.

The trade-off is real. Recurrent and linear layers keep a fixed-size state: constant memory per token and smooth scaling to long streams, but weaker exact recall. Some teams have moved back to full attention after linear layers hurt reasoning and multi-turn accuracy. Hybrids work well for long-document and agent workloads, not as a universal upgrade.

**Takeaway.** Hybrid layers buy long-context efficiency; keep a few full-attention layers so retrieval stays sharp.

Reference: [Yang et al., Gated Delta Networks: Improving Mamba2 with Delta Rule (2024)](https://arxiv.org/abs/2412.06464), [Lieber et al., Jamba: A Hybrid Transformer-Mamba Language Model (2024)](https://arxiv.org/abs/2403.19887)

## Training

### 11. Pretraining: what scaling laws actually tell you

*3 December 2026 · Loss falls predictably. Everything else is a budgeting decision.*

Scaling laws say loss decreases smoothly as a power law in parameters, data, and compute. That predictability is the point: you can estimate before you train. Chinchilla refined the recipe: for a fixed compute budget, scale parameters and tokens together, roughly twenty tokens per parameter ($D \approx 20N$).

Modern models deliberately break that ratio. They train far beyond compute-optimal because inference is paid forever while training is paid once; a smaller model that has seen more tokens is cheaper to serve. Recent work folds precision into the laws too: aggressively over-trained models are harder to quantize without damage.

Scaling laws are a budgeting tool, not a promise of capability. They predict how much loss will drop, not whether the model will follow instructions, reason, or use tools.

**Takeaway.** Scaling laws tell you where compute is best spent; they predict loss, not whether a model will follow instructions or use tools.

Reference: [Hoffmann et al., Training Compute-Optimal Large Language Models (2022)](https://arxiv.org/abs/2203.15556), [Kaplan et al., Scaling Laws for Neural Language Models (2020)](https://arxiv.org/abs/2001.08361)

### 12. What pretraining buys, and what it doesn't

*4 December 2026 · Knowledge comes from pretraining. Usefulness comes later.*

Next-token prediction over huge corpora teaches a model syntax, facts, and a rough model of the world. It also teaches it to imitate whatever text dominates the data. That is an enormous amount of latent capability.

What pretraining does *not* teach is instruction-following, a consistent chat format, tool use, or the habit of checking its own work. Those come from post-training: supervised fine-tuning, preference optimization, and reinforcement learning.

Within pretraining, data work often beats architecture work. Filtering, deduplication, and the mix of web, code, and math change outcomes more than swapping RMSNorm for LayerNorm. Data cards matter as much as model cards.

**Takeaway.** Pretraining gives the model knowledge and fluency. Most of what makes it a reliable assistant is post-training.

Reference: [Grattafiori et al. (Meta Llama Team), The Llama 3 Herd of Models (2024)](https://arxiv.org/abs/2407.21783), [Penedo et al., FineWeb: Decanting the Web for the Finest Text Data at Scale (2024)](https://arxiv.org/abs/2406.17557)

### 13. Supervised fine-tuning is mostly data engineering

*5 December 2026 · The same loss as pretraining, with prompt tokens masked.*

Supervised fine-tuning takes (prompt, response) pairs and trains the model to predict the response tokens. Mechanically it is the pretraining loss with prompt tokens masked out. The chat template turns a conversation into that flat token stream.

Most SFT failures are data failures: inconsistent templates, truncated answers, leaked reasoning in the prompt, near-duplicate examples, or low diversity. A model trained on sloppy formatting learns sloppy formatting.

Packing short examples, filtering by length, and validating that every response ends cleanly matter more than tweaking learning rates. A small, clean, well-formatted set routinely beats a large noisy one.

**Takeaway.** A small, clean, consistently formatted SFT set beats a big sloppy one.

Reference: [LIMA: Less Is More for Alignment (Zhou et al., 2023)](https://arxiv.org/abs/2305.11206)

### 14. LoRA, QLoRA, DoRA: adapting without copying

*6 December 2026 · Freeze the model. Learn a small delta.*

Full fine-tuning updates every weight, which needs memory proportional to the whole model plus optimizer state. LoRA freezes the original weight $W$ and learns a low-rank update $\Delta W = BA$ alongside it, often under one percent of parameters. The delta can be merged back for inference ($W + \Delta W$), so nothing gets slower.

QLoRA quantizes the frozen base to 4-bit and trains LoRA adapters on top, bringing 65B models onto a single GPU. DoRA splits each weight into magnitude and direction and adapts the direction, getting closer to full fine-tuning quality at low rank.

There is a catch: LoRA learns less and forgets less. It is excellent for style, format, and narrow tasks; absorbing a genuinely new domain usually still benefits from full fine-tuning.

**Takeaway.** LoRA is the default adaptation tool. Reach for full fine-tuning when you need deep domain absorption.

Reference: [Hu et al., LoRA: Low-Rank Adaptation of Large Language Models (2021)](https://arxiv.org/abs/2106.09685), [Dettmers et al., QLoRA: Efficient Finetuning of Quantized LLMs (2023)](https://arxiv.org/abs/2305.14314), [Liu et al., DoRA: Weight-Decomposed Low-Rank Adaptation (2024)](https://arxiv.org/abs/2402.09353), [Biderman et al., LoRA Learns Less and Forgets Less (2024)](https://arxiv.org/abs/2405.09673)

## Post-training

### 15. Alignment in one arc: RLHF → DPO → RLVR

*7 December 2026 · Three eras, each removing a bottleneck from the last.*

RLHF trains a reward model on human preference comparisons, then optimizes the policy with PPO against that model plus a KL penalty to stay near the starting point. It works, and it is how the first ChatGPT was aligned, but it keeps a reward model and a value model around, and PPO is finicky.

DPO removes the reward model. It reparameterizes the reward in terms of the policy's own log-probabilities and optimizes a binary loss directly on chosen ($y_w$) and rejected ($y_l$) pairs. Simpler, more stable, and now the standard way to do preference tuning.

RLVR changes the reward itself: instead of human preferences, it uses deterministic checkers: a math verifier, a code compiler, unit tests. That made post-training scale with compute, because labels are free. DeepSeek-R1 showed reasoning emerges from pure RLVR with GRPO.

**Takeaway.** Preference data for style and safety; verifiable rewards for reasoning: different problems, different tools.

Reference: [Ouyang et al., Training Language Models to Follow Instructions with Human Feedback (2022)](https://arxiv.org/abs/2203.02155), [Rafailov et al., Direct Preference Optimization: Your Language Model is Secretly a Reward Model (2023)](https://arxiv.org/abs/2305.18290), [DeepSeek-AI, DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2025)](https://arxiv.org/abs/2501.12948), [Lambert et al., Tulu 3: Pushing Frontiers in Open Language Model Post-Training (2024)](https://arxiv.org/abs/2411.15124)

## Reasoning

### 16. GRPO and the anatomy of a stable RL run

*8 December 2026 · Most of reasoning RL is reward design and stability tricks.*

GRPO generates a group of answers for each prompt and derives advantages from the group's own reward statistics, $A_i = (r_i - \bar r)/\sigma_r$, with no critic model needed. It is cheaper than PPO and became the workhorse after DeepSeek-R1.

Naive implementations destabilize quickly. Zero-variance groups contribute no gradient, length and standard-deviation normalization bias the objective, and a mis-tuned KL term lets the policy drift. Community fixes now standard reading: token-level loss, clipping higher, removing std and length normalization (Dr. GRPO), dynamic sampling, and careful KL handling (DAPO).

The reward only scores the final answer. Reasoning traces are learned implicitly, and format tags like `<think>` are just delimiters: they don't cause reasoning, they mark where it starts and ends.

**Takeaway.** Reasoning RL is reward design plus stability engineering. Budget your time accordingly.

Reference: [Shao et al., DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (2024)](https://arxiv.org/abs/2402.03300), [Yu et al., DAPO: An Open-Source LLM Reinforcement Learning System at Scale (2025)](https://arxiv.org/abs/2503.14476), [Liu et al., Understanding R1-Zero-Like Training: A Critical Perspective (2025)](https://arxiv.org/abs/2503.20783)

### 17. Reasoning is a budget, not a switch

*9 December 2026 · More tokens before the answer can beat a bigger model.*

Reasoning models spend tokens before committing to an answer. That opens a dial: you can sample many chains and vote (self-consistency), score candidates with a verifier (best-of-N), search over steps, or force the model to keep thinking with "wait" tokens and budget forcing.

The payoff can be large. With a good verifier and enough samples, a smaller model can match a much bigger one's single greedy pass; the trade is latency, cost, and complexity. The right strategy depends on difficulty: parallel sampling tends to help on easier problems, while sequential revision helps on harder ones.

Production models now expose effort levels (low, medium, high) trained through length targets and effort tokens. Effort is a setting you tune per request, not a property of the model.

**Takeaway.** Treat test-time compute as a hyperparameter: decide where accuracy is worth latency.

Reference: [Snell et al., Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters (2024)](https://arxiv.org/abs/2408.03314), [Wang et al., Self-Consistency Improves Chain of Thought Reasoning in Language Models (2022)](https://arxiv.org/abs/2203.11171), [Muennighoff et al., s1: Simple Test-Time Scaling (2025)](https://arxiv.org/abs/2501.19393)

## Evaluation

### 18. Evaluation is the product

*10 December 2026 · Four ways to measure a model, four different questions.*

Multiple-choice benchmarks like MMLU measure knowledge recall, not free-form reasoning. Verifiers extract an answer and check it deterministically, the backbone of math and code evaluation, and of RLVR. Leaderboards rank pairwise preference and are sensitive to style. LLM judges score against a rubric and are only as good as the rubric and the judge.

Each method answers a different question, and each can mislead. Benchmarks leak into training data. Judges have position and verbosity biases. Leaderboards can be gamed. Verifiers only exist where answers are checkable.

For agents, the useful numbers are pass@1 and pass^k (success on one attempt and consistency across k trials), reported alongside token cost and latency. A single headline score hides most of what matters.

**Takeaway.** Pick the eval that matches your task, and keep a small private set you trust.

Reference: [Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (2023)](https://arxiv.org/abs/2306.05685), [Hendrycks et al., Measuring Massive Multitask Language Understanding (2020)](https://arxiv.org/abs/2009.03300), [Yao et al., tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (2024)](https://arxiv.org/abs/2406.12045)

## Inference

### 19. Serving: prefill, decode, and the memory wall

*11 December 2026 · Inference is two workloads wearing one name.*

Prefill processes the whole prompt in parallel and is compute-bound. Decode generates one token at a time and is memory-bandwidth-bound: for every token you stream the weights and the KV cache through the GPU. That is why batching helps decode so much: the same weights serve many requests at once.

KV memory is managed like an operating system. Paged attention (vLLM) stores the cache in fixed blocks with page tables, cutting wasted KV memory to a few percent and enabling shared prefixes.

Two more levers: quantization shrinks weights to 4 or 8 bits with modest quality loss, and speculative decoding lets a small draft model propose several tokens that the big model verifies in one pass. It is lossless and typically two to three times faster.

**Takeaway.** Measure time-to-first-token and tokens/sec at your real context length. Most serving wins target decode memory.

Reference: [Kwon et al., Efficient Memory Management for Large Language Model Serving with PagedAttention (2023)](https://arxiv.org/abs/2309.06180), [Leviathan et al., Fast Inference from Transformers via Speculative Decoding (2022)](https://arxiv.org/abs/2211.17192)

## Agents & Harness

### 20. Agents are loops

*12 December 2026 · An agent is an LLM called repeatedly inside a control loop.*

An agent is a loop around a model: observe the environment, decide what to do, call a tool, observe the result, repeat, stop. The canonical pattern is ReAct, reasoning and acting interleaved, and it still underlies every coding agent today.

Everything interesting lives in the loop, not the model: which tools exist, how results are summarized, how state is carried, when to stop, and what needs approval. Change those and the same model behaves like a different agent.

There are reusable patterns: plan-and-execute, reflection, routing, evaluator-optimizer, orchestrator-worker. Use the simplest one that works. For many tasks a fixed pipeline or a single well-chosen tool call beats an autonomous loop: less latency, less cost, less surprise.

**Takeaway.** An agent is an LLM inside a designed loop. Improve the loop before swapping the model.

Reference: [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models (2022)](https://arxiv.org/abs/2210.03629), [Anthropic, Building Effective Agents (2024)](https://www.anthropic.com/engineering/building-effective-agents)

### 21. What a harness really is

*13 December 2026 · Same model, different harness, different agent.*

The harness is the software wrapped around the model. It assembles the prompt, exposes validated tools, runs commands in a sandbox, tracks state and memory, enforces approvals, caches a stable prompt prefix, trims context, counts tokens, and records traces.

That boundary explains why a coding harness can feel much stronger than the same model in a plain chat box. Frontier models are now close in raw ability; the harness (repo context, tool design, context management) is often the differentiator.

Six components of a coding agent form a good checklist: live repo context, a cache-stable prompt shape, schema-validated tools with permissions, context reduction and output clipping, durable transcripts plus working memory, and bounded subagents that inherit just enough context. Build those and you've built an agent.

**Takeaway.** Harness quality often matters more than model choice in agentic work.

Reference: [Yang et al., SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering (2024)](https://arxiv.org/abs/2405.15793), [Raschka, Components of a Coding Agent (2026)](https://magazine.sebastianraschka.com/p/components-of-a-coding-agent)

### 22. Context engineering is the quiet multiplier

*14 December 2026 · A lot of apparent model quality is really context quality.*

Every turn re-sends the whole conversation. In an agent, that means file dumps, logs, and tool output pile up fast. Left alone, context balloons and the model gets slower, more expensive, and (because irrelevant tokens add noise) less accurate.

The fixes are straightforward once you name them: keep a stable prefix (instructions, tool descriptions, workspace summary) so prompt caching can reuse it; clip long tool outputs; deduplicate repeated file reads; compact or summarize old turns; keep a short working memory separate from the full transcript.

Long context is not a substitute for good context. It costs memory and latency and can dilute attention. What matters is what is in the window, not how big the window is.

**Takeaway.** Curate what enters the window, write carefully, and don't confuse a bigger context with a better one.

Reference: [Liu et al., Lost in the Middle: How Language Models Use Long Contexts (2023)](https://arxiv.org/abs/2307.03172), [Gim et al., Prompt Cache: Modular Attention Reuse for Low-Latency Inference (2023)](https://arxiv.org/abs/2311.04934)

### 23. Trusting agents: evals, sandboxes, and pass^k

*15 December 2026 · Measure agents like systems, not like models.*

Agent success is high-variance: the same task can pass one run and fail the next. One number is not enough. Run each task several times and report pass@1, pass^k (consistency across k trials), token cost, and latency.

Sandbox everything. Keep file access inside the workspace, require approval for writes and shell commands, bound subagents to read-only or capped depth, disable telemetry, and treat any repository as potentially hostile, because prompt injection hides in READMEs and tool output.

Finally, trace every model call and tool call. Most agent failures fall into a few buckets: wrong tool, malformed arguments, a bad plan, or a context that drifted. Traces tell you which one you have.

**Takeaway.** Reliability, cost, and safety are part of the agent's score, not optional extras.

Reference: [Yao et al., tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (2024)](https://arxiv.org/abs/2406.12045), [Kapoor et al., AI Agents That Matter (2024)](https://arxiv.org/abs/2407.01502), [Greshake et al., Not What You Have Signed Up For? Indirect Prompt Injection (2023)](https://arxiv.org/abs/2302.12173)

## Frontier

### 24. Reading research without drowning

*16 December 2026 · Reproduce more than you read. Write more than you collect.*

The field moves weekly, and that is the trap. A sustainable routine beats binge-reading: skim titles and abstracts daily, tag by theme, then read two or three papers properly each week and reproduce one small result each month.

You don't need to track everything. Three axes keep changing: attention and KV efficiency, post-training and reinforcement learning, and harnesses and evaluation. The rest (tokenization, normalization, residual streams) has been fairly stable for years.

For every paper you actually read, write four lines: the claim, the method, the evidence, and what you would test yourself. If you can't write it, you haven't understood it.

**Takeaway.** A weekly reading block plus a monthly reproduction is worth more than a hundred bookmarked papers.

Reference: [A Survey of Large Language Models (Zhao et al., 2023)](https://arxiv.org/abs/2303.18223)

### 25. The 2026 frontier in five shifts

*17 December 2026 · Where the field actually moved this year.*

**Architecture:** full attention is no longer the default. Hybrid stacks (Gated DeltaNet, Mamba-2, sliding window, sparse attention) dominate new open models, with a few full-attention layers kept for recall.

Post-training: RLVR has moved beyond math and code, and process or explanation scoring with a second model is being revisited after RL reasoning papers listed it as an open problem.

**Inference:** effort control is now a product feature. Models ship with low/medium/high thinking modes trained into them, and inference-time scaling is applied per request.

**Agents:** the harness became the battleground: context management, subagents, tool validation, and computer-use training. Agent RL directly on real harnesses is a live research area.

**Research:** looped transformers (reusing blocks across depth), sparse and compressed attention, and continual learning are the open questions. Pre-training is not plateauing; it's just quiet.

**Takeaway.** Five places to watch: hybrid attention, RLVR extensions, effort control, harness design, and looped depth.

Reference: [NVIDIA, Nemotron 3 Super: Open, Efficient MoE Hybrid Mamba-Transformer Model for Agentic Reasoning (2026)](https://arxiv.org/abs/2604.12374), [DeepSeek-AI, DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2025)](https://arxiv.org/abs/2501.12948), [Lambert et al., Tulu 3: Pushing Frontiers in Open Language Model Post-Training (2024)](https://arxiv.org/abs/2411.15124)
