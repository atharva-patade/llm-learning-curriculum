# Paper & Resource Library

| Theme | Paper | Year | arXiv | Why it matters |
|---|---|---|---|---|
| agents | ⭐ ReAct: Synergizing Reasoning and Acting in Language Models | 2022 | [2210.03629](https://arxiv.org/abs/2210.03629) | Interleaved Thought-Action-Observation loop; still the core agent loop. |
| agents | Generative Agents: Interactive Simulacra of Human Behavior | 2023 | [2304.03442](https://arxiv.org/abs/2304.03442) | Memory/reflection/planning architecture. |
| agents | Reflexion: Language Agents with Verbal Reinforcement Learning | 2023 | [2303.11366](https://arxiv.org/abs/2303.11366) | Self-reflection memory loop without weight updates. |
| agents | ⭐ SWE-bench: Can Language Models Resolve Real-World GitHub Issues? | 2023 | [2310.06770](https://arxiv.org/abs/2310.06770) | De facto coding-agent benchmark: real issues with unit-test validation. |
| agents | ⭐ Toolformer: Language Models Can Teach Themselves to Use Tools | 2023 | [2302.04761](https://arxiv.org/abs/2302.04761) | Self-supervised tool/API learning. |
| agents | Voyager: An Open-Ended Embodied Agent with Large Language Models | 2023 | [2305.16291](https://arxiv.org/abs/2305.16291) | Curriculum + executable skill library. |
| agents | WebArena: A Realistic Web Environment for Building Autonomous Agents | 2023 | [2307.13854](https://arxiv.org/abs/2307.13854) | Web agent benchmark. |
| agents | ⭐ AI Agents That Matter | 2024 | [2407.01502](https://arxiv.org/abs/2407.01502) | Critiques agent evaluation: cost/latency, reproducibility, simplicity first. |
| agents | Agentless: Demystifying LLM-based Software Engineering Agents | 2024 | [2407.01489](https://arxiv.org/abs/2407.01489) | Simple fixed pipeline rivals agentic SWE systems. |
| agents | OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments | 2024 | [2404.07972](https://arxiv.org/abs/2404.07972) | Computer-use benchmark. |
| agents | SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering | 2024 | [2405.15793](https://arxiv.org/abs/2405.15793) | Shows the interface/harness design drives agent performance. |
| agents | τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains | 2024 | [2406.12045](https://arxiv.org/abs/2406.12045) | Pass^k; agent reliability with tool + user simulators. |
| agents | Polar: Agentic RL on Any Harness at Scale | 2026 | [2605.24220](https://arxiv.org/abs/2605.24220) | Model performance depends on its native harness; harness-aware RL. |
| alignment | Proximal Policy Optimization Algorithms | 2017 | [1707.06347](https://arxiv.org/abs/1707.06347) | Clipped surrogate objective used in RLHF/GRPO lineage. |
| alignment | Constitutional AI: Harmlessness from AI Feedback | 2022 | [2212.08073](https://arxiv.org/abs/2212.08073) | Self-critique + RLAIF. |
| alignment | Self-Instruct: Aligning Language Models with Self-Generated Instructions | 2022 | [2212.10560](https://arxiv.org/abs/2212.10560) | Bootstrap synthetic instruction data. |
| alignment | ⭐ Training Language Models to Follow Instructions with Human Feedback (InstructGPT) | 2022 | [2203.02155](https://arxiv.org/abs/2203.02155) | RLHF blueprint: SFT, reward model, PPO with KL penalty. |
| alignment | ⭐ Direct Preference Optimization: Your Language Model is Secretly a Reward Model | 2023 | [2305.18290](https://arxiv.org/abs/2305.18290) | Reward-model-free preference optimization. |
| alignment | Tülu 3: Pushing Frontiers in Open Language Model Post-Training | 2024 | [2411.15124](https://arxiv.org/abs/2411.15124) | Coined RLVR; open post-training recipe. |
| architecture | ⭐ Attention Is All You Need | 2017 | [1706.03762](https://arxiv.org/abs/1706.03762) | The transformer substrate: scaled dot-product attention, multi-head attention, positional encodings. |
| architecture | ⭐ BERT: Pre-training of Deep Bidirectional Transformers | 2019 | [1810.04805](https://arxiv.org/abs/1810.04805) | Encoder-only pre-train + fine-tune paradigm; masked LM. |
| architecture | RoBERTa: A Robustly Optimized BERT Pretraining Approach | 2019 | [1907.11692](https://arxiv.org/abs/1907.11692) | Shows training recipe and data matter as much as architecture. |
| architecture | ⭐ Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer (T5) | 2020 | [1910.10683](https://arxiv.org/abs/1910.10683) | Text-to-text framing for all tasks; encoder-decoder reference. |
| architecture | ⭐ Language Models are Few-Shot Learners (GPT-3) | 2020 | [2005.14165](https://arxiv.org/abs/2005.14165) | Established in-context / few-shot learning and the scaling frontier. |
| architecture | ⭐ LLaMA: Open and Efficient Foundation Language Models | 2023 | [2302.13971](https://arxiv.org/abs/2302.13971) | Canonical open decoder: RMSNorm, SwiGLU, RoPE. |
| architecture | Better & Faster Large Language Models via Multi-token Prediction | 2024 | [2404.19737](https://arxiv.org/abs/2404.19737) | Extra prediction heads; train faster, enable speculative decoding. |
| architecture | Arcee Trinity Large Technical Report | 2026 | [2602.17004](https://arxiv.org/abs/2602.17004) | 3:1 SWA + gated attention + QK-Norm + NoPE global layers. |
| architecture | Attention Residuals | 2026 | [2603.15031](https://arxiv.org/abs/2603.15031) | Residual-stream alternative in 2026 open models. |
| architecture | GLM-5: From Vibe Coding to Agentic Engineering | 2026 | [2602.15763](https://arxiv.org/abs/2602.15763) | MLA + DeepSeek sparse attention at 744B-A40B. |
| architecture | Step 3.5 Flash: Open Frontier-Level Intelligence with 11B Active Parameters | 2026 | [2602.10604](https://arxiv.org/abs/2602.10604) | MTP-3, ~100 tok/s at 128k context. |
| architecture | The MiniMax-M2 Series: Mini Activations Unleashing Max Real-World Intelligence | 2026 | [2605.26494](https://arxiv.org/abs/2605.26494) | 2026 MoE with plain GQA and low active params. |
| architecture | The Spike, the Sparse and the Sink: Anatomy of Massive Activations and Attention Sinks | 2026 | [2603.05498](https://arxiv.org/abs/2603.05498) | Outlier activations and attention sinks analysis. |
| attention | ⭐ Fast Transformer Decoding: One Write-Head is All You Need (MQA) | 2019 | [1911.02150](https://arxiv.org/abs/1911.02150) | Multi-query attention shrinks the KV cache. |
| attention | Longformer: The Long-Document Transformer | 2020 | [2004.05150](https://arxiv.org/abs/2004.05150) | Sliding-window local + global attention. |
| attention | Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention | 2020 | [2006.16236](https://arxiv.org/abs/2006.16236) | Kernel feature map attention, O(n) linear attention origin. |
| attention | ⭐ FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | 2022 | [2205.14135](https://arxiv.org/abs/2205.14135) | IO-aware exact attention kernel; the tuning of memory traffic, not FLOPs. |
| attention | ⭐ FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning | 2023 | [2307.08691](https://arxiv.org/abs/2307.08691) | ~2x faster than FA-1; default in most stacks. |
| attention | ⭐ GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints | 2023 | [2305.13245](https://arxiv.org/abs/2305.13245) | Grouped-query attention; near-MHA quality with MQA-like KV cost. |
| attention | ⭐ DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model (MLA) | 2024 | [2405.04434](https://arxiv.org/abs/2405.04434) | Multi-head latent attention: low-rank KV compression; 93.3% KV reduction. |
| attention | FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision | 2024 | [2407.08608](https://arxiv.org/abs/2407.08608) | Hopper co-design, async WGMMA/TMA, FP8. |
| attention | ⭐ Gated Delta Networks: Improving Mamba2 with Delta Rule | 2024 | [2412.06464](https://arxiv.org/abs/2412.06464) | Gated DeltaNet combines delta-rule memory writes with data-dependent gating. |
| attention | Gated DeltaNet-2: Decoupling Erase and Write in Linear Attention | 2026 | [2605.22791](https://arxiv.org/abs/2605.22791) | 2026 linear-attention upgrade. |
| data | FineWeb: Decanting the Web for the Finest Text Data at Scale | 2024 | [2406.17557](https://arxiv.org/abs/2406.17557) | Ablation-driven web data filtering and dedup at 15T tokens. |
| evaluation | ⭐ Measuring Massive Multitask Language Understanding (MMLU) | 2020 | [2009.03300](https://arxiv.org/abs/2009.03300) | Standard knowledge benchmark; contamination caveats. |
| evaluation | ⭐ Evaluating Large Language Models Trained on Code (HumanEval, pass@k) | 2021 | [2107.03374](https://arxiv.org/abs/2107.03374) | Functional correctness eval and unbiased pass@k estimator. |
| evaluation | Holistic Evaluation of Language Models (HELM) | 2022 | [2211.09110](https://arxiv.org/abs/2211.09110) | Multi-metric, multi-scenario evaluation template. |
| evaluation | GPQA: A Graduate-Level Google-Proof Q&A Benchmark | 2023 | [2311.12022](https://arxiv.org/abs/2311.12022) | Frontier reasoning benchmark. |
| evaluation | Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | 2023 | [2306.05685](https://arxiv.org/abs/2306.05685) | LLM judge strengths/biases; Arena methodology. |
| evaluation | A Survey on LLM-as-a-Judge | 2024 | [2411.15594](https://arxiv.org/abs/2411.15594) | Practice guide: rubrics, bias, calibration. |
| hybrid | ⭐ Mamba: Linear-Time Sequence Modeling with Selective State Spaces | 2023 | [2312.00752](https://arxiv.org/abs/2312.00752) | Selective SSM, linear-time sequence modeling; anchor of hybrid architectures. |
| hybrid | Mamba-2: Transformers are SSMs (Structured State Space Duality) | 2024 | [2405.21060](https://arxiv.org/abs/2405.21060) | Unifies SSM and attention mathematically; faster kernels. |
| hybrid | Mamba-3: Improved Sequence Modeling Using State Space Principles | 2026 | [2603.15569](https://arxiv.org/abs/2603.15569) | 2026 successor to Mamba-2. |
| hybrid | Nemotron 3 Super: Open, Efficient MoE Hybrid Mamba-Transformer Model for Agentic Reasoning | 2026 | [2604.12374](https://arxiv.org/abs/2604.12374) | 2026 hybrid attention + Mamba-2 production model with ablations. |
| moe | ⭐ Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity | 2021 | [2101.03961](https://arxiv.org/abs/2101.03961) | Top-1 routing + load-balancing loss. |
| moe | ⭐ DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models | 2024 | [2401.06066](https://arxiv.org/abs/2401.06066) | Fine-grained expert segmentation + shared experts. |
| moe | Mixtral of Experts | 2024 | [2401.04088](https://arxiv.org/abs/2401.04088) | First strong open-weight sparse MoE (8 experts, top-2). |
| moe | Scaling Embeddings Outperforms Scaling Experts in Language Models | 2026 | [2601.21204](https://arxiv.org/abs/2601.21204) | Capacity allocation: widening embeddings vs adding experts. |
| peft | ⭐ LoRA: Low-Rank Adaptation of Large Language Models | 2021 | [2106.09685](https://arxiv.org/abs/2106.09685) | Default parameter-efficient fine-tuning. |
| peft | ⭐ QLoRA: Efficient Finetuning of Quantized LLMs | 2023 | [2305.14314](https://arxiv.org/abs/2305.14314) | 4-bit NF4 + double quant + paged optimizers; 65B on one 48GB GPU. |
| peft | DoRA: Weight-Decomposed Low-Rank Adaptation | 2024 | [2402.09353](https://arxiv.org/abs/2402.09353) | Decompose magnitude and direction; beats LoRA at low rank. |
| peft | LoRA Learns Less and Forgets Less | 2024 | [2405.09673](https://arxiv.org/abs/2405.09673) | Trade-off between adaptation capacity and catastrophic forgetting. |
| position | ⭐ RoFormer: Enhanced Transformer with Rotary Position Embedding | 2021 | [2104.09864](https://arxiv.org/abs/2104.09864) | RoPE: relative position via rotation; used in most modern LLMs. |
| position | Train Short, Test Long: Attention with Linear Biases (ALiBi) | 2021 | [2108.12409](https://arxiv.org/abs/2108.12409) | Parameter-free length extrapolation. |
| position | ⭐ YaRN: Efficient Context Window Extension of Large Language Models | 2023 | [2309.00071](https://arxiv.org/abs/2309.00071) | Standard context-extension method for RoPE models. |
| position | RoPE to NoPE: Positional Encoding Requiring No Positional Encoding | 2024 | [2404.12224](https://arxiv.org/abs/2404.12224) | Causal decoders carry implicit order; motivates NoPE layers. |
| reasoning | ⭐ Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | 2022 | [2201.11903](https://arxiv.org/abs/2201.11903) | Intermediate reasoning steps improve accuracy. |
| reasoning | ⭐ Self-Consistency Improves Chain of Thought Reasoning in Language Models | 2022 | [2203.11171](https://arxiv.org/abs/2203.11171) | Sample diverse chains and majority vote. |
| reasoning | ⭐ Let's Verify Step by Step | 2023 | [2305.20050](https://arxiv.org/abs/2305.20050) | Process reward models outperform outcome reward models on reasoning. |
| reasoning | Tree of Thoughts: Deliberate Problem Solving with Large Language Models | 2023 | [2305.10601](https://arxiv.org/abs/2305.10601) | Search over thought steps with self-evaluation. |
| reasoning | ⭐ DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (GRPO) | 2024 | [2402.03300](https://arxiv.org/abs/2402.03300) | Introduces GRPO: group-normalized advantage without a critic. |
| reasoning | ⭐ Scaling LLM Test-Time Compute Optimally Can Be More Effective Than Scaling Model Parameters | 2024 | [2408.03314](https://arxiv.org/abs/2408.03314) | Compute-optimal test-time scaling; can match ~14x larger models. |
| reasoning | ⭐ DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 2025 | [2503.14476](https://arxiv.org/abs/2503.14476) | GRPO stabilization tricks: clip-higher, token-level loss, dynamic sampling. |
| reasoning | ⭐ DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning | 2025 | [2501.12948](https://arxiv.org/abs/2501.12948) | RLVR + GRPO; pure RL (R1-Zero) yields reasoning and 'Aha' moments. |
| reasoning | DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning | 2025 | [2511.22570](https://arxiv.org/abs/2511.22570) | Self-verification + extreme inference scaling to gold-level math. |
| reasoning | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 2025 | [2501.12599](https://arxiv.org/abs/2501.12599) | Same-day RL reasoning scaling result. |
| reasoning | LIMO: Less is More for Reasoning | 2025 | [2502.03387](https://arxiv.org/abs/2502.03387) | Tiny curated reasoning dataset unlocks strong reasoning. |
| reasoning | Understanding R1-Zero-Like Training: A Critical Perspective (Dr. GRPO) | 2025 | [2503.20783](https://arxiv.org/abs/2503.20783) | Removes length/std normalization biases in GRPO. |
| reasoning | s1: Simple Test-Time Scaling | 2025 | [2501.19393](https://arxiv.org/abs/2501.19393) | 1k curated examples + 'Wait' tokens / budget forcing. |
| scaling | ⭐ Scaling Laws for Neural Language Models | 2020 | [2001.08361](https://arxiv.org/abs/2001.08361) | Predictive power-law scaling of loss with params, data, compute. |
| scaling | ⭐ Training Compute-Optimal Large Language Models (Chinchilla) | 2022 | [2203.15556](https://arxiv.org/abs/2203.15556) | ~20 tokens/param compute-optimal rule; small model + more data. |
| scaling | Scaling Laws for Precision | 2024 | [2411.04330](https://arxiv.org/abs/2411.04330) | Extends scaling laws to quantization; over-trained models are harder to quantize. |
| serving | Fast Inference from Transformers via Speculative Decoding | 2022 | [2211.17192](https://arxiv.org/abs/2211.17192) | Lossless 2-3x decoding speedup. |
| serving | GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers | 2022 | [2210.17323](https://arxiv.org/abs/2210.17323) | One-shot second-order quantization. |
| serving | AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration | 2023 | [2306.00978](https://arxiv.org/abs/2306.00978) | Salient weight scaling before 4-bit quantization. |
| serving | Accelerating Large Language Model Decoding with Speculative Sampling | 2023 | [2302.01318](https://arxiv.org/abs/2302.01318) | Parallel speculative sampling formulation. |
| serving | ⭐ Efficient Memory Management for Large Language Model Serving with PagedAttention (vLLM) | 2023 | [2309.06180](https://arxiv.org/abs/2309.06180) | Paged KV cache; 2-4x serving throughput. |
| training | Distilling the Knowledge in a Neural Network | 2015 | [1503.02531](https://arxiv.org/abs/1503.02531) | Knowledge distillation foundation. |
| training | ⭐ Llama 2: Open Foundation and Fine-Tuned Chat Models | 2023 | [2307.09288](https://arxiv.org/abs/2307.09288) | Open post-training blueprint: SFT, rejection sampling, PPO, safety. |
| training | The Llama 3 Herd of Models | 2024 | [2407.21783](https://arxiv.org/abs/2407.21783) | Detailed modern data mix, staged pretraining, SFT+DPO, long context. |

## Resources

- [Ahead of AI — Sebastian Raschka](https://magazine.sebastianraschka.com/) — Weekly/monthly deep-dives on LLM research, architecture, reasoning, and agents.
- [A Visual Guide to Agent Harnesses — Maarten Grootendorst](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) — Same LLM in 4 harnesses: TinyAgent, Pi, OpenCode, Hermes, OpenClaw.
- [A Visual Guide to LLM Agents](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-llm-agents) — Visual anatomy of agents: planning, memory, tools.
- [A Visual Guide to Reasoning LLMs](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-reasoning-llms) — How reasoning models are trained and scaled.
- [A Visual Guide to Mixture of Experts](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mixture-of-experts) — MoE routing, experts, capacity.
- [A Visual Guide to Quantization](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization) — Quantization formats and methods.
- [A Visual Guide to Mamba and State Space Models](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mamba-and-state) — SSMs explained visually.
- [LLM Architecture Gallery — Sebastian Raschka](https://sebastianraschka.com/llm-architecture-gallery/) — Visual model cards for 45+ architectures; updated continuously.
- [LLMs from Scratch (code)](https://github.com/rasbt/LLMs-from-scratch) — Reference implementations: attention, KV cache, GPT, Qwen3, LoRA.
- [reasoning-from-scratch (code)](https://github.com/rasbt/reasoning-from-scratch) — GRPO, evaluators, inference scaling, Qwen3 from scratch.
- [Mini Coding Agent (code)](https://github.com/rasbt/mini-coding-agent) — ~600-line pure Python coding harness demonstrating the 6 components.
- [An Illustrated Guide to AI Agents (code + TinyAgent)](https://github.com/HandsOnLLM/An-Illustrated-Guide-To-AI-Agents) — Educational 600-line agent harness and book visuals.
- [local-coding-agent-evals](https://github.com/rasbt/local-coding-agent-evals) — Speed/memory and tool-calling benchmarks for local harnesses.
- [Neural Networks: Zero to Hero (Karpathy)](https://karpathy.ai/zero-to-hero.html) — Build tokenizer, bigram, MLP, GPT, GPT-2, minimal GPT-4 from scratch.
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) — Free structured course on transformers, fine-tuning, deployment.
- [The Illustrated Transformer (Jay Alammar)](https://jalammar.github.io/illustrated-transformer/) — Classic visual explanation of attention.
- [Lilian Weng: LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) — Canonical overview of planning, memory, tool use.
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) — Simplicity-first agent workflows vs agents.
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Context compaction, memory, and prompt hygiene.
- [Model Context Protocol (MCP) docs](https://modelcontextprotocol.io/docs/getting-started/intro) — Standard for exposing tools/resources/prompts to agents.
- [Artificial Analysis](https://artificialanalysis.ai/) — Independent model and agent-harness benchmarks.
- [arXiv cs.CL recent](https://arxiv.org/list/cs.CL/recent) — Daily listing to skim new LLM papers.
