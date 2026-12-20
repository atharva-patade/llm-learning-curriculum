"""Original, hand-drawn SVG figures for LLM Notes.

Every figure is our own drawing in the site's editorial style; the caption
credits the paper or source the idea is adapted from.
"""

FIGURES: dict[str, dict[str, str]] = {
    "alignment": {
        "caption": "Three post-training setups: a reward model plus PPO (RLHF), a direct preference loss on pairs (DPO), and a deterministic verifier as reward (RLVR).",
        "credit": "Original diagram, adapted from Ouyang et al., Training Language Models to Follow Instructions with Human Feedback (2022); Rafailov et al., Direct Preference Optimization (2023); and DeepSeek-AI, DeepSeek-R1 (2025).",
        "svg": """<svg viewBox="0 0 660 250" role="img" aria-label="RLHF, DPO, and RLVR">
  <defs><marker id="arr-align" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#9b958a" stroke-width="1.1"/></marker></defs>
  <g class="f-line"><path d="M14 88 H646"/><path d="M14 168 H646"/></g>
  <g class="f-stroke">
    <!-- RLHF row -->
    <rect x="20" y="26" width="108" height="46"/><rect x="166" y="26" width="118" height="46"/><rect x="322" y="26" width="118" height="46"/><rect x="478" y="26" width="108" height="46"/>
    <!-- DPO row -->
    <rect x="20" y="106" width="108" height="46"/><rect x="166" y="106" width="118" height="46"/><rect x="322" y="106" width="118" height="46"/><rect x="478" y="106" width="108" height="46"/>
    <!-- RLVR row -->
    <rect x="20" y="186" width="108" height="46"/><rect x="166" y="186" width="118" height="46"/><rect x="322" y="186" width="118" height="46"/><rect x="478" y="186" width="108" height="46"/>
  </g>
  <g class="f-line">
    <path d="M128 49 H166" marker-end="url(#arr-align)"/><path d="M284 49 H322" marker-end="url(#arr-align)"/><path d="M440 49 H478" marker-end="url(#arr-align)"/>
    <path d="M128 129 H166" marker-end="url(#arr-align)"/><path d="M284 129 H322" marker-end="url(#arr-align)"/><path d="M440 129 H478" marker-end="url(#arr-align)"/>
    <path d="M128 209 H166" marker-end="url(#arr-align)"/><path d="M284 209 H322" marker-end="url(#arr-align)"/><path d="M440 209 H478" marker-end="url(#arr-align)"/>
  </g>
  <g class="f-label">
    <text x="74" y="48" text-anchor="middle">prompt</text><text x="74" y="62" text-anchor="middle" class="f-small">+ responses</text>
    <text x="225" y="48" text-anchor="middle">reward model</text><text x="225" y="62" text-anchor="middle" class="f-small">preference data</text>
    <text x="381" y="48" text-anchor="middle">PPO + KL</text><text x="381" y="62" text-anchor="middle" class="f-small">policy update</text>
    <text x="532" y="48" text-anchor="middle">aligned model</text>
    <text x="74" y="128" text-anchor="middle">prompt</text><text x="74" y="142" text-anchor="middle" class="f-small">chosen / rejected</text>
    <text x="225" y="128" text-anchor="middle">DPO loss</text><text x="225" y="142" text-anchor="middle" class="f-small">no reward model</text>
    <text x="381" y="128" text-anchor="middle">policy update</text><text x="532" y="128" text-anchor="middle">tuned model</text>
    <text x="74" y="208" text-anchor="middle">prompt</text><text x="74" y="222" text-anchor="middle" class="f-small">math, code</text>
    <text x="225" y="208" text-anchor="middle">verifier</text><text x="225" y="222" text-anchor="middle" class="f-small">deterministic 0 / 1</text>
    <text x="381" y="208" text-anchor="middle">GRPO-style RL</text><text x="381" y="222" text-anchor="middle" class="f-small">group advantage</text>
    <text x="532" y="208" text-anchor="middle">reasoning model</text>
  </g>
  <g class="f-label f-small f-accent-fill">
    <text x="20" y="16">RLHF</text><text x="20" y="96">DPO</text><text x="20" y="176">RLVR</text>
  </g>
</svg>""",
    },
    "harness": {
        "caption": "A harness wraps the model in a loop, with context, tools, memory, permissions, and traces around it.",
        "credit": "Original diagram, adapted from Raschka, “Components of a Coding Agent” (2026).",
        "svg": """<svg viewBox="0 0 660 260" role="img" aria-label="Harness components around a model">
  <defs><marker id="arr-loop" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#8b2f1f" stroke-width="1.4"/></marker></defs>
  <g class="f-stroke">
    <rect x="20" y="18" width="620" height="224"/>
    <rect x="150" y="62" width="360" height="136"/>
    <rect x="272" y="104" width="116" height="52"/>
  </g>
  <g class="f-label">
    <text x="330" y="128" text-anchor="middle">model</text><text x="330" y="144" text-anchor="middle" class="f-small">next-token</text>
    <text x="330" y="86" text-anchor="middle">agent loop</text>
    <text x="330" y="186" text-anchor="middle" class="f-small">observe · inspect · choose · act</text>
    <path class="f-accent-stroke" d="M330 92 C404 92 420 108 420 130 C420 162 382 174 330 174 C278 174 240 162 240 130 C240 108 256 92 330 92" marker-end="url(#arr-loop)"/>
    <text x="30" y="38" class="f-small">harness</text>
    <text x="466" y="42" class="f-small">context &amp; cache</text>
    <text x="24" y="122" class="f-small">tools</text>
    <text x="24" y="140" class="f-small">validation</text>
    <text x="24" y="158" class="f-small">permissions</text>
    <text x="590" y="122" text-anchor="end" class="f-small">memory</text>
    <text x="590" y="140" text-anchor="end" class="f-small">transcripts</text>
    <text x="590" y="158" text-anchor="end" class="f-small">compaction</text>
    <text x="24" y="222" class="f-small">approval gates</text>
    <text x="330" y="222" text-anchor="middle" class="f-small">sandbox</text>
    <text x="590" y="222" text-anchor="end" class="f-small">traces &amp; budgets</text>
  </g>
</svg>""",
    },
    "test-time": {
        "caption": "Spending more tokens at inference time buys accuracy, but the returns depend on the method and the task.",
        "credit": "Original chart, illustrative; adapted from Snell et al., Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters (2024), and Muennighoff et al., s1: Simple Test-Time Scaling (2025).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="Accuracy versus test-time compute">
  <g class="f-line"><path d="M70 200 H620"/><path d="M70 200 V24"/></g>
  <g class="f-label f-small">
    <text x="20" y="30">accuracy</text>
    <text x="345" y="230" text-anchor="middle">tokens at inference</text>
    <text x="70" y="216" text-anchor="middle">1×</text><text x="250" y="216" text-anchor="middle">4×</text><text x="430" y="216" text-anchor="middle">16×</text><text x="610" y="216" text-anchor="middle">64×</text>
  </g>
  <g class="f-line" stroke-dasharray="3 4"><path d="M70 70 H620"/></g>
  <g class="f-label f-small"><text x="624" y="64" text-anchor="end">ceiling</text></g>
  <g class="f-stroke">
    <path d="M70 170 C180 160 260 146 360 132 C460 120 540 112 610 106"/>
    <path d="M70 170 C170 150 250 118 360 90 C450 70 540 58 610 50" class="f-accent-stroke"/>
    <path d="M70 170 C160 166 250 160 360 152 C460 144 540 138 610 134"/>
  </g>
  <g class="f-label f-small">
    <text x="612" y="102" text-anchor="end">self-consistency</text>
    <text x="612" y="40" text-anchor="end" class="f-accent-fill">verifier-guided best-of-N</text>
    <text x="612" y="158" text-anchor="end">single chain (effort)</text>
  </g>
</svg>""",
    },
    "new-react-loop": {
        "caption": "The agent loop: the model reasons about the state, calls a tool, reads the result back into the state, and repeats until a stop condition holds.",
        "credit": "Original diagram, adapted from Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models (2022).",
        "svg": """<svg viewBox="0 0 660 220" role="img" aria-label="Agent loop with reasoning, tool call, and observation">
  <defs>
    <marker id="arrow-react" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path fill="#9b958a" d="M0 0 L10 5 L0 10 Z"/>
    </marker>
  </defs>
  <g class="f-stroke">
    <rect x="250" y="20" width="160" height="44"/>
    <rect x="470" y="88" width="160" height="44"/>
    <rect x="250" y="156" width="160" height="44"/>
    <rect x="30" y="88" width="160" height="44"/>
  </g>
  <g class="f-line">
    <path d="M410 42 C450 42 520 54 550 88" marker-end="url(#arrow-react)"/>
    <path d="M550 132 C520 166 450 178 410 178" marker-end="url(#arrow-react)"/>
    <path d="M250 178 C170 178 110 166 110 132" marker-end="url(#arrow-react)"/>
    <path d="M110 88 C130 54 170 42 250 42" marker-end="url(#arrow-react)"/>
  </g>
  <g class="f-label">
    <text x="330" y="38" text-anchor="middle">reason (LLM call)</text>
    <text x="330" y="54" text-anchor="middle" class="f-small">proposes next step</text>
    <text x="550" y="106" text-anchor="middle">act (tool call)</text>
    <text x="550" y="122" text-anchor="middle" class="f-small">runs the action</text>
    <text x="330" y="174" text-anchor="middle">observe (result)</text>
    <text x="330" y="190" text-anchor="middle" class="f-small">appended to state</text>
    <text x="110" y="106" text-anchor="middle">goal / state</text>
    <text x="110" y="122" text-anchor="middle" class="f-small">prompt + history</text>
    <text x="330" y="136" text-anchor="middle" class="f-small">repeat until final answer, budget, or denial</text>
  </g>
</svg>""",
    },

    "new-quadratic-costs": {
        "caption": "As context grows, attention compute rises with the square of length, KV-cache bytes rise linearly, and the traffic to read the weights stays flat. The vertical axis is logarithmic.",
        "credit": "Original chart, illustrative; adapted from Dao et al., “FlashAttention” (2022), and Pope et al., “Efficiently Scaling Transformer Inference” (2022).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="Attention compute, KV bytes, and weight traffic versus context length">
  <g class="f-line">
    <path d="M90 62 V200 H630"/>
  </g>
  <g class="f-label f-small">
    <text x="80" y="66" text-anchor="end">1000×</text>
    <text x="80" y="109" text-anchor="end">100×</text>
    <text x="80" y="151" text-anchor="end">10×</text>
    <text x="80" y="194" text-anchor="end">1×</text>
    <text x="120" y="220" text-anchor="middle">4K</text>
    <text x="296" y="220" text-anchor="middle">16K</text>
    <text x="472" y="220" text-anchor="middle">64K</text>
    <text x="560" y="220" text-anchor="middle">128K</text>
    <text x="360" y="236" text-anchor="middle">context length (tokens)</text>
  </g>
  <g class="f-accent-stroke">
    <path d="M120 190 L296 104 L472 62 L560 50"/>
  </g>
  <g class="f-stroke">
    <path d="M120 190 L296 171 L472 152 L560 143"/>
  </g>
  <g class="f-line" stroke-dasharray="3 4">
    <path d="M120 190 H560"/>
  </g>
  <g class="f-accent-fill">
    <circle cx="120" cy="190" r="2.5"/><circle cx="296" cy="104" r="2.5"/><circle cx="472" cy="62" r="2.5"/><circle cx="560" cy="50" r="2.5"/>
  </g>
  <g class="f-label f-small">
    <text x="624" y="46" text-anchor="end" class="f-accent-fill">attention compute (~N²)</text>
    <text x="624" y="156" text-anchor="end">KV cache bytes (~N)</text>
    <text x="300" y="180" text-anchor="middle">weight traffic (flat)</text>
  </g>
</svg>""",
    },

    "new-attention-routing": {
        "caption": "One attention head: queries match keys, scaled by the square root of the head width, softmax normalizes the scores, and the weights blend the values; heads are concatenated and mixed by the output projection W^O.",
        "credit": "Original diagram, adapted from Vaswani et al., “Attention Is All You Need” (2017).",
        "svg": """<svg viewBox="0 0 660 200" role="img" aria-label="Attention head with concatenation and output projection">
  <defs>
    <marker id="arr-attn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0 L10 5 L0 10 z" fill="#1d1d1f"/>
    </marker>
  </defs>
  <g class="f-stroke">
    <rect x="8" y="70" width="66" height="56" fill="none"/>
    <rect x="100" y="26" width="48" height="26" fill="none"/>
    <rect x="100" y="77" width="48" height="26" fill="none"/>
    <rect x="100" y="128" width="48" height="26" fill="none"/>
    <rect x="180" y="48" width="84" height="96" fill="none"/>
    <rect x="292" y="52" width="72" height="88" fill="none"/>
    <rect x="392" y="52" width="76" height="88" fill="none"/>
    <rect x="490" y="62" width="64" height="68" fill="none"/>
    <rect x="580" y="62" width="68" height="68" fill="none"/>
  </g>
  <g class="f-line">
    <path d="M74 98 H88 V39 H100" marker-end="url(#arr-attn)"/>
    <path d="M74 98 H88 V90 H100" marker-end="url(#arr-attn)"/>
    <path d="M74 98 H88 V141 H100" marker-end="url(#arr-attn)"/>
    <path d="M148 39 H164 V74 H180" marker-end="url(#arr-attn)"/>
    <path d="M148 90 H180" marker-end="url(#arr-attn)"/>
    <path d="M148 141 V168 H430 V140" marker-end="url(#arr-attn)"/>
    <path d="M264 98 H292" marker-end="url(#arr-attn)"/>
    <path d="M364 98 H392" marker-end="url(#arr-attn)"/>
    <path d="M468 98 H490" marker-end="url(#arr-attn)"/>
    <path d="M554 98 H580" marker-end="url(#arr-attn)"/>
  </g>
  <g class="f-label">
    <text x="41" y="94" text-anchor="middle">X</text>
    <text x="41" y="112" text-anchor="middle" class="f-small">tokens</text>
    <text x="124" y="43" text-anchor="middle">Q</text>
    <text x="124" y="94" text-anchor="middle">K</text>
    <text x="124" y="145" text-anchor="middle">V</text>
    <text x="222" y="90" text-anchor="middle">QKᵀ / √d</text>
    <text x="222" y="108" text-anchor="middle" class="f-small">scores</text>
    <text x="328" y="92" text-anchor="middle">softmax</text>
    <text x="328" y="110" text-anchor="middle" class="f-small">weights A</text>
    <text x="430" y="92" text-anchor="middle">A · V</text>
    <text x="430" y="110" text-anchor="middle" class="f-small">mix values</text>
    <text x="522" y="92" text-anchor="middle">concat</text>
    <text x="522" y="110" text-anchor="middle" class="f-small">heads</text>
    <text x="614" y="92" text-anchor="middle">Wᴼ</text>
    <text x="614" y="110" text-anchor="middle" class="f-small">output</text>
    <text x="210" y="188" text-anchor="middle" class="f-small">V bypasses the scores</text>
  </g>
</svg>""",
    },

    "new-context-budget": {
        "caption": "Without compaction, a fixed 5.5K prefix plus 1.5K per turn crosses a 32K window around turn 18; compacting old turns drops the total after turns 10 and 20 and keeps it under 24K.",
        "credit": "Original chart, illustrative; adapted from Liu et al., “Lost in the Middle: How Language Models Use Long Contexts” (2023), and Gim et al., “Prompt Cache: Modular Attention Reuse for Low-Latency Inference” (2023).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="Context budget over 30 agent turns with and without compaction">
  <g class="f-line"><path d="M70 200 H600"/><path d="M70 200 V8"/></g>
  <g class="f-line" stroke-dasharray="3 4"><path d="M70 99.7 H600"/></g>
  <g class="f-stroke"><path d="M70 184 L600 52"/></g>
  <g class="f-accent-stroke"><path d="M70 184 L246.7 139.9 V175.1 L423.3 131.1 V175.1 L600 131.1"/></g>
  <g class="f-label f-small">
    <text x="62" y="15" text-anchor="end">60K</text>
    <text x="62" y="116" text-anchor="end">30K</text>
    <text x="62" y="204" text-anchor="end">0</text>
    <text x="70" y="216" text-anchor="middle">0</text>
    <text x="246.7" y="216" text-anchor="middle">10</text>
    <text x="423.3" y="216" text-anchor="middle">20</text>
    <text x="600" y="216" text-anchor="middle">30</text>
    <text x="335" y="232" text-anchor="middle">turns</text>
    <text x="520" y="44" text-anchor="middle">no compaction</text>
    <text x="520" y="168" text-anchor="middle">compacted</text>
    <text x="596" y="90" text-anchor="end" class="f-accent-fill">32K window</text>
  </g>
</svg>""",
    },

    "new-pass-at-k": {
        "caption": "With a single-attempt success rate of 0.5, pass@k climbs toward 1 by eight attempts while pass^k falls to about 0.004.",
        "credit": "Original chart, illustrative; adapted from Yao et al., τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (2024).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="pass at k versus pass power k">
  <g class="f-line"><path d="M80 40 V190 H620"/><path d="M72 40 H80"/><path d="M72 115 H80"/><path d="M72 190 H80"/></g>
  <g class="f-label f-small">
    <text x="66" y="44" text-anchor="end">1.0</text>
    <text x="66" y="119" text-anchor="end">0.5</text>
    <text x="66" y="194" text-anchor="end">0</text>
    <text x="18" y="30">success rate</text>
    <text x="90" y="206" text-anchor="middle">1</text>
    <text x="158" y="206" text-anchor="middle">2</text>
    <text x="294" y="206" text-anchor="middle">4</text>
    <text x="430" y="206" text-anchor="middle">6</text>
    <text x="566" y="206" text-anchor="middle">8</text>
    <text x="96" y="32">p = 0.5</text>
  </g>
  <g class="f-accent-stroke">
    <path d="M90 115 L158 77.5 L226 59.4 L294 49.4 L362 44.7 L430 42.3 L498 41.2 L566 40.6"/>
  </g>
  <g class="f-stroke">
    <path d="M90 115 L158 152.5 L226 171.25 L294 180.6 L362 185.3 L430 187.7 L498 188.8 L566 189.4"/>
  </g>
  <g class="f-label">
    <text x="380" y="74" text-anchor="middle" class="f-accent-fill">pass@k: at least one</text>
    <text x="380" y="166" text-anchor="middle">pass^k: all k</text>
  </g>
  <g class="f-label f-small"><text x="345" y="226" text-anchor="middle">attempts k (independent)</text></g>
</svg>""",
    },

    "new-grpo-advantage": {
        "caption": "Group relative advantages for a group of four samples with rewards [1, 1, 0, 0]: subtract the mean, divide by the standard deviation, and every token in a response receives the same advantage.",
        "credit": "Original diagram, adapted from Shao et al., \"DeepSeekMath\" (2024), and Liu et al., \"Understanding R1-Zero-Like Training\" (2025).",
        "svg": """<svg viewBox="0 0 660 200" role="img" aria-label="GRPO group advantage example">
  <g class="f-stroke">
    <rect x="16" y="58" width="100" height="56"/>
    <rect x="150" y="24" width="110" height="26"/>
    <rect x="150" y="56" width="110" height="26"/>
    <rect x="150" y="88" width="110" height="26"/>
    <rect x="150" y="120" width="110" height="26"/>
    <rect x="390" y="24" width="110" height="26"/>
    <rect x="390" y="56" width="110" height="26"/>
    <rect x="390" y="88" width="110" height="26"/>
    <rect x="390" y="120" width="110" height="26"/>
  </g>
  <g class="f-line">
    <path d="M116 86 H133 V37 H150"/><path d="M133 86 V69 H150"/><path d="M133 86 V101 H150"/><path d="M133 86 V133 H150"/>
    <path d="M260 37 H325 V37 H390"/><path d="M260 69 H390"/><path d="M260 101 H390"/><path d="M260 133 H325 V133 H390"/>
  </g>
  <g class="f-label">
    <text x="66" y="82" text-anchor="middle">prompt</text>
    <text x="66" y="98" text-anchor="middle" class="f-small">G = 4 samples</text>
    <text x="205" y="42" text-anchor="middle">r = 1</text>
    <text x="205" y="74" text-anchor="middle">r = 1</text>
    <text x="205" y="106" text-anchor="middle">r = 0</text>
    <text x="205" y="138" text-anchor="middle">r = 0</text>
    <text x="445" y="42" text-anchor="middle">A = +1</text>
    <text x="445" y="74" text-anchor="middle">A = +1</text>
    <text x="445" y="106" text-anchor="middle">A = -1</text>
    <text x="445" y="138" text-anchor="middle">A = -1</text>
    <text x="205" y="16" text-anchor="middle" class="f-small">rewards</text>
    <text x="445" y="16" text-anchor="middle" class="f-small">advantages</text>
    <text x="325" y="88" text-anchor="middle" class="f-small">subtract mean,</text>
    <text x="325" y="116" text-anchor="middle" class="f-small">divide by std</text>
    <text x="330" y="180" text-anchor="middle" class="f-small">mean = 0.5, std = 0.5, A = (r - mean) / std</text>
  </g>
</svg>""",
    },

    "new-hybrid-stack": {
        "caption": "A hybrid stack of three Gated DeltaNet layers and one gated full-attention layer, repeated 12 times as in Qwen3-Next. Fixed-state layers keep 36 MiB regardless of length; the 12 attention layers keep a KV cache that reaches 3 GiB at 128K tokens.",
        "credit": "Original diagram, adapted from Yang et al., \"Gated Delta Networks: Improving Mamba2 with Delta Rule\" (2024), Qwen Team, \"Qwen3-Next-80B-A3B-Instruct Model Card\" (2025), and Lieber et al., \"Jamba: A Hybrid Transformer-Mamba Language Model\" (2024).",
        "svg": """<svg viewBox="0 0 660 270" role="img" aria-label="Hybrid stack of three Gated DeltaNet layers and one full attention layer, with fixed state versus growing KV cache">
  <defs>
    <marker id="hyb-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path class="f-accent-fill" d="M0 0 L7 3.5 L0 7 Z"/></marker>
  </defs>
  <g class="f-stroke">
    <rect x="60" y="20" width="180" height="38"/>
    <rect x="60" y="66" width="180" height="38"/>
    <rect x="60" y="112" width="180" height="38"/>
    <rect x="60" y="160" width="180" height="38"/>
    <rect x="60" y="210" width="180" height="38"/>
  </g>
  <g class="f-line">
    <path d="M150 58 V66" marker-end="url(#hyb-arrow)"/>
    <path d="M150 104 V112" marker-end="url(#hyb-arrow)"/>
    <path d="M150 150 V160" marker-end="url(#hyb-arrow)"/>
    <path d="M150 198 V210" marker-end="url(#hyb-arrow)"/>
  </g>
  <g class="f-label">
    <text x="150" y="37" text-anchor="middle">Gated DeltaNet + MoE</text>
    <text x="150" y="52" text-anchor="middle" class="f-small">fixed state</text>
    <text x="150" y="83" text-anchor="middle">Gated DeltaNet + MoE</text>
    <text x="150" y="98" text-anchor="middle" class="f-small">fixed state</text>
    <text x="150" y="129" text-anchor="middle">Gated DeltaNet + MoE</text>
    <text x="150" y="144" text-anchor="middle" class="f-small">fixed state</text>
    <text x="150" y="177" text-anchor="middle">Gated attention + MoE</text>
    <text x="150" y="192" text-anchor="middle" class="f-small">growing KV cache</text>
    <text x="150" y="227" text-anchor="middle">repeat 12 times</text>
    <text x="150" y="242" text-anchor="middle" class="f-small">48 layers total</text>
  </g>
  <g class="f-accent-stroke"><path d="M60 160 H240"/></g>
  <g class="f-line">
    <path d="M300 22 V250"/>
    <path d="M300 46 H636"/>
    <path d="M300 80 H636"/>
    <path d="M300 114 H636"/>
    <path d="M300 148 H636"/>
    <path d="M300 182 H636"/>
    <path d="M300 216 H636"/>
  </g>
  <g class="f-label">
    <text x="306" y="18" class="f-small">per token at 128K context</text>
    <text x="306" y="38">Gated DeltaNet, 36 layers</text>
    <text x="306" y="68">state: 36 MiB, fixed</text>
    <text x="306" y="102">Full attention, 12 layers</text>
    <text x="306" y="132">KV: 24 KiB per token</text>
    <text x="306" y="166">at 128K tokens</text>
    <text x="306" y="200">KV total: 3 GiB</text>
    <text x="306" y="238" class="f-small">All 48 layers as full attention: 96 KiB per token, 12 GiB</text>
  </g>
</svg>""",
    },

    "new-kv-cache": {
        "caption": "KV-cache size for Llama 3 8B in 16-bit precision: 128 KiB per token, so 16 GiB at 128K tokens, almost exactly the 14.9 GiB of fp16 weights.",
        "credit": "Original chart; formula and memory scaling adapted from Shazeer, “Fast Transformer Decoding: One Write-Head is All You Need” (2019), and Pope et al., “Efficiently Scaling Transformer Inference” (2022).",
        "svg": """<svg viewBox="0 0 660 245" role="img" aria-label="KV cache size in GiB for Llama 3 8B at 16K to 128K tokens">
  <g class="f-label">
    <text x="14" y="24" class="f-mono">KV bytes = 2 · L · T · H_kv · d_head · bytes_per_value</text>
  </g>
  <g class="f-line">
    <path d="M90 190 V50 M90 190 H630"/>
  </g>
  <g class="f-label f-small">
    <text x="82" y="194" text-anchor="end">0</text>
    <text x="82" y="159" text-anchor="end">4</text>
    <text x="82" y="124" text-anchor="end">8</text>
    <text x="82" y="89" text-anchor="end">12</text>
    <text x="82" y="54" text-anchor="end">16</text>
    <text x="46" y="120" text-anchor="middle">GiB</text>
  </g>
  <g class="f-stroke">
    <rect x="117" y="173" width="48" height="17" fill="none"/>
    <rect x="257" y="155" width="48" height="35" fill="none"/>
    <rect x="397" y="120" width="48" height="70" fill="none"/>
    <rect x="537" y="50" width="48" height="140" fill="none"/>
  </g>
  <g class="f-line" stroke-dasharray="4 4">
    <path d="M90 60 H530"/>
  </g>
  <g class="f-label f-small">
    <text x="98" y="54">weights, 14.9 GiB</text>
    <text x="141" y="208" text-anchor="middle">16K</text>
    <text x="281" y="208" text-anchor="middle">32K</text>
    <text x="421" y="208" text-anchor="middle">64K</text>
    <text x="561" y="208" text-anchor="middle">128K</text>
    <text x="141" y="166" text-anchor="middle">2 GiB</text>
    <text x="281" y="148" text-anchor="middle">4 GiB</text>
    <text x="421" y="113" text-anchor="middle">8 GiB</text>
    <text x="561" y="43" text-anchor="middle">16 GiB</text>
    <text x="360" y="236" text-anchor="middle">Llama 3 8B, fp16: 128 KiB per token; context length (tokens)</text>
  </g>
</svg>""",
    },

    "new-lora-branches": {
        "caption": "LoRA adds a low-rank branch beside the frozen weight: the input flows through W and, in parallel, through A then B, and the outputs are summed. After training the two can be merged.",
        "credit": "Original diagram, adapted from Hu et al., “LoRA: Low-Rank Adaptation of Large Language Models” (2021).",
        "svg": """<svg viewBox="0 0 660 220" role="img" aria-label="LoRA two parallel branches merged into the base weight">
  <defs>
    <marker id="arrLora" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" class="f-accent-fill"/>
    </marker>
  </defs>
  <g class="f-label f-small">
    <text x="24" y="24">training: two parallel branches</text>
  </g>
  <g class="f-stroke">
    <rect x="110" y="34" width="150" height="48"/>
    <rect x="110" y="126" width="112" height="48"/>
    <rect x="254" y="126" width="112" height="48"/>
    <circle cx="470" cy="104" r="17"/>
    <rect x="560" y="80" width="64" height="48"/>
  </g>
  <g class="f-line">
    <path d="M54 104 H72"/>
    <path d="M72 58 V150"/>
    <path d="M72 58 H108" marker-end="url(#arrLora)"/>
    <path d="M72 150 H108" marker-end="url(#arrLora)"/>
    <path d="M222 150 H252" marker-end="url(#arrLora)"/>
    <path d="M260 58 H430 V150"/>
    <path d="M366 150 H430" marker-end="url(#arrLora)"/>
    <path d="M430 104 H451" marker-end="url(#arrLora)"/>
    <path d="M487 104 H554" marker-end="url(#arrLora)"/>
  </g>
  <g class="f-label">
    <text x="44" y="109" text-anchor="middle">x</text>
    <text x="185" y="56" text-anchor="middle">W (frozen)</text>
    <text x="185" y="72" text-anchor="middle" class="f-small">no gradients</text>
    <text x="166" y="148" text-anchor="middle">A</text>
    <text x="166" y="164" text-anchor="middle" class="f-small">r × k</text>
    <text x="310" y="148" text-anchor="middle">B</text>
    <text x="310" y="164" text-anchor="middle" class="f-small">d × r</text>
    <text x="470" y="109" text-anchor="middle">+</text>
    <text x="592" y="108" text-anchor="middle">h</text>
  </g>
  <g class="f-label f-small">
    <text x="24" y="206">inference: merge, W' = W + (α/r)·BA, then no adapter remains</text>
  </g>
</svg>""",
    },

    "new-kv-cache-table": {
        "caption": "KV cache size for MHA, MQA, GQA, and MLA in a 32-layer, 32-query-head model with head dimension 128 in fp16. MLA caches a latent plus a small rotary key and equals GQA with 2.25 groups.",
        "credit": "Original chart, illustrative; adapted from Shazeer, \"Fast Transformer Decoding: One Write-Head is All You Need\" (2019), Ainslie et al., \"GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints\" (2023), and DeepSeek-AI, \"DeepSeek-V2\" (2024).",
        "svg": """<svg viewBox="0 0 660 270" role="img" aria-label="KV cache size for MHA, MQA, GQA, and MLA">
  <g class="f-label">
    <text x="230" y="36" text-anchor="middle">MHA</text>
    <text x="350" y="36" text-anchor="middle">MQA</text>
    <text x="470" y="36" text-anchor="middle">GQA</text>
    <text x="590" y="36" text-anchor="middle">MLA</text>
    <text x="14" y="21" class="f-small">attention type</text>
  </g>
  <g class="f-line">
    <path d="M12 16 H648"/>
    <path d="M12 46 H648"/>
    <path d="M12 76 H648"/>
    <path d="M12 106 H648"/>
    <path d="M12 136 H648"/>
    <path d="M12 166 H648"/>
    <path d="M12 196 H648"/>
    <path d="M12 232 H648"/>
  </g>
  <g class="f-label">
    <text x="14" y="66" class="f-small">KV heads per query head</text>
    <text x="230" y="66" text-anchor="middle">1 per head</text>
    <text x="350" y="66" text-anchor="middle">1 shared</text>
    <text x="470" y="66" text-anchor="middle">1 per 4 heads</text>
    <text x="590" y="66" text-anchor="middle">latent vector</text>
    <text x="14" y="96" class="f-small">cache per token</text>
    <text x="230" y="96" text-anchor="middle">512 KiB</text>
    <text x="350" y="96" text-anchor="middle">16 KiB</text>
    <text x="470" y="96" text-anchor="middle">128 KiB</text>
    <text x="590" y="96" text-anchor="middle">36 KiB</text>
    <text x="14" y="126" class="f-small">at 8K tokens, fp16</text>
    <text x="230" y="126" text-anchor="middle">4 GiB</text>
    <text x="350" y="126" text-anchor="middle">128 MiB</text>
    <text x="470" y="126" text-anchor="middle">1 GiB</text>
    <text x="590" y="126" text-anchor="middle">288 MiB</text>
    <text x="14" y="156" class="f-small">relative to MHA</text>
    <text x="230" y="156" text-anchor="middle">1x</text>
    <text x="350" y="156" text-anchor="middle">1/32x</text>
    <text x="470" y="156" text-anchor="middle">1/4x</text>
    <text x="590" y="156" text-anchor="middle">about 1/14x</text>
    <text x="14" y="186" class="f-small">reported quality</text>
    <text x="230" y="186" text-anchor="middle">reference</text>
    <text x="350" y="186" text-anchor="middle">may degrade</text>
    <text x="470" y="186" text-anchor="middle">close to MHA</text>
    <text x="590" y="186" text-anchor="middle">stronger in V2</text>
    <text x="14" y="216" class="f-small">what is cached</text>
    <text x="230" y="216" text-anchor="middle">keys and values</text>
    <text x="350" y="216" text-anchor="middle">one KV pair</text>
    <text x="470" y="216" text-anchor="middle">grouped KV pairs</text>
    <text x="590" y="216" text-anchor="middle">latent and key</text>
    <text x="14" y="252" class="f-small">Model: 32 layers, 32 query heads, head dimension 128, fp16. Cache bytes = 2 x L x T x H_kv x d x 2.</text>
    <text x="14" y="266" class="f-small">MLA follows DeepSeek-V2: 4.5 head dims per layer, equal to GQA with 2.25 groups.</text>
  </g>
</svg>""",
    },

    "new-moe-router": {
        "caption": "A router sends each token to two of four routed experts and always to a shared expert; faded edges are experts not selected for this token.",
        "credit": "Original diagram, adapted from Shazeer et al., \"Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer\" (2017), Fedus et al., \"Switch Transformers\" (2021), and Dai et al., \"DeepSeekMoE\" (2024).",
        "svg": """<svg viewBox="0 0 660 266" role="img" aria-label="Mixture of experts routing with faded unselected experts and a shared expert">
  <defs>
    <marker id="moe-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path class="f-accent-fill" d="M0 0 L7 3.5 L0 7 Z"/></marker>
  </defs>
  <g class="f-stroke">
    <rect x="16" y="100" width="76" height="40"/>
    <rect x="128" y="88" width="88" height="64"/>
    <rect x="272" y="28" width="104" height="30"/>
    <rect x="272" y="70" width="104" height="30"/>
    <rect x="272" y="112" width="104" height="30"/>
    <rect x="272" y="154" width="104" height="30"/>
    <rect x="272" y="196" width="104" height="30"/>
    <rect x="470" y="100" width="104" height="40"/>
  </g>
  <g class="f-line">
    <path d="M92 120 H128"/>
    <path d="M216 104 C260 84 300 80 376 85" stroke-dasharray="3 4" opacity=".45"/>
    <path d="M216 136 C260 150 300 160 376 169" stroke-dasharray="3 4" opacity=".45"/>
  </g>
  <g class="f-accent-stroke">
    <path d="M216 102 C240 74 244 48 272 43" marker-end="url(#moe-arrow)"/>
    <path d="M216 126 C240 132 250 128 272 127" marker-end="url(#moe-arrow)"/>
    <path d="M216 142 C244 170 250 200 272 211" marker-end="url(#moe-arrow)"/>
  </g>
  <g class="f-line">
    <path d="M376 43 C420 58 440 96 470 108" marker-end="url(#moe-arrow)"/>
    <path d="M376 127 C420 126 440 122 470 118" marker-end="url(#moe-arrow)"/>
    <path d="M376 211 C420 180 440 132 470 128" marker-end="url(#moe-arrow)"/>
  </g>
  <g class="f-label">
    <text x="54" y="115" text-anchor="middle">token</text>
    <text x="54" y="131" text-anchor="middle" class="f-small">x</text>
    <text x="172" y="114" text-anchor="middle">router</text>
    <text x="172" y="130" text-anchor="middle" class="f-small">top-2 of 4</text>
    <text x="324" y="47" text-anchor="middle">expert 1</text>
    <text x="324" y="89" text-anchor="middle">expert 2</text>
    <text x="324" y="131" text-anchor="middle">expert 3</text>
    <text x="324" y="173" text-anchor="middle">expert 4</text>
    <text x="324" y="215" text-anchor="middle">shared expert</text>
    <text x="522" y="117" text-anchor="middle">weighted sum</text>
    <text x="522" y="133" text-anchor="middle" class="f-small">selected experts</text>
    <text x="172" y="230" text-anchor="middle" class="f-small">every token runs</text>
    <text x="172" y="244" text-anchor="middle" class="f-small">the shared expert</text>
    <text x="324" y="18" text-anchor="middle" class="f-accent-fill">output = sum of gate weight times expert(x)</text>
    <text x="470" y="230" class="f-small">faded edges: experts 2 and 4</text>
    <text x="470" y="244" class="f-small">were not selected</text>
  </g>
</svg>""",
    },

    "new-modern-block": {
        "caption": "The modern block: pre-norm with RMSNorm, attention with RoPE and grouped-query heads, and a SwiGLU feed-forward network, with a table comparing the GPT-2 recipe from 2019 to a 2026 recipe.",
        "credit": "Original diagram, adapted from Radford et al., \"Language Models are Unsupervised Multitask Learners\" (2019), Dehghani et al., \"Scaling Vision Transformers to 22 Billion Parameters\" (2023), So et al., \"Primer: Searching for Efficient Transformers for Language Modeling\" (2021), and Yang et al., \"Qwen3 Technical Report\" (2025).",
        "svg": """<svg viewBox="0 0 660 270" role="img" aria-label="Modern transformer block and GPT-2 versus 2026 recipe table">
  <defs>
    <marker id="mb-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path class="f-accent-fill" d="M0 0 L7 3.5 L0 7 Z"/></marker>
  </defs>
  <g class="f-stroke">
    <rect x="90" y="14" width="140" height="26"/>
    <rect x="90" y="54" width="140" height="40"/>
    <rect x="90" y="108" width="140" height="24"/>
    <rect x="90" y="146" width="140" height="26"/>
    <rect x="90" y="186" width="140" height="40"/>
    <rect x="90" y="240" width="140" height="24"/>
  </g>
  <g class="f-line">
    <path d="M20 27 H90"/>
    <path d="M60 27 V252 H90" marker-end="url(#mb-arrow)"/>
    <path d="M60 120 H90" marker-end="url(#mb-arrow)"/>
    <path d="M160 40 V54" marker-end="url(#mb-arrow)"/>
    <path d="M160 94 V108" marker-end="url(#mb-arrow)"/>
    <path d="M160 132 V146" marker-end="url(#mb-arrow)"/>
    <path d="M160 172 V186" marker-end="url(#mb-arrow)"/>
    <path d="M160 226 V240" marker-end="url(#mb-arrow)"/>
  </g>
  <g class="f-label">
    <text x="24" y="21" class="f-small">x</text>
    <text x="160" y="31" text-anchor="middle">RMSNorm</text>
    <text x="160" y="71" text-anchor="middle">attention</text>
    <text x="160" y="86" text-anchor="middle" class="f-small">RoPE, GQA</text>
    <text x="160" y="124" text-anchor="middle">+ residual</text>
    <text x="160" y="163" text-anchor="middle">RMSNorm</text>
    <text x="160" y="203" text-anchor="middle">SwiGLU FFN</text>
    <text x="160" y="218" text-anchor="middle" class="f-small">SiLU gate</text>
    <text x="160" y="256" text-anchor="middle">+ residual</text>
  </g>
  <g class="f-line">
    <path d="M320 14 H652"/>
    <path d="M320 44 H652"/>
    <path d="M320 76 H652"/>
    <path d="M320 108 H652"/>
    <path d="M320 140 H652"/>
    <path d="M320 172 H652"/>
    <path d="M320 204 H652"/>
    <path d="M320 232 H652"/>
    <path d="M320 14 V232"/>
  </g>
  <g class="f-label">
    <text x="505" y="34" text-anchor="middle" class="f-small">GPT-2 (2019)</text>
    <text x="600" y="34" text-anchor="middle" class="f-small">2026 recipe</text>
    <text x="330" y="65">norm</text><text x="505" y="65" text-anchor="middle">LayerNorm</text><text x="600" y="65" text-anchor="middle" class="f-accent-fill">RMSNorm</text>
    <text x="330" y="97">activation</text><text x="505" y="97" text-anchor="middle">GELU</text><text x="600" y="97" text-anchor="middle" class="f-accent-fill">SwiGLU</text>
    <text x="330" y="129">biases</text><text x="505" y="129" text-anchor="middle">yes</text><text x="600" y="129" text-anchor="middle" class="f-accent-fill">no</text>
    <text x="330" y="161">position</text><text x="505" y="161" text-anchor="middle">learned</text><text x="600" y="161" text-anchor="middle" class="f-accent-fill">RoPE</text>
    <text x="330" y="193">KV heads</text><text x="505" y="193" text-anchor="middle">1 per head</text><text x="600" y="193" text-anchor="middle" class="f-accent-fill">shared, GQA</text>
    <text x="330" y="225">norm placement</text><text x="505" y="225" text-anchor="middle">pre-norm</text><text x="600" y="225" text-anchor="middle" class="f-accent-fill">pre-norm</text>
    <text x="330" y="254" class="f-small">pre-norm was already in GPT-2; the norm itself changed</text>
  </g>
</svg>""",
    },

    "new-rope-rotation": {
        "caption": "RoPE rotates each query and key by an angle proportional to its position, so their dot product depends only on the relative offset. Values are not rotated.",
        "credit": "Original diagram, adapted from Su et al., “RoFormer” (2021).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="Rotary position embedding angles">
  <defs>
    <marker id="arr-rope" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0 L10 5 L0 10 z" fill="#8b2f1f"/>
    </marker>
    <marker id="arr-rope-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0 L10 5 L0 10 z" fill="#1d1d1f"/>
    </marker>
  </defs>
  <g class="f-line">
    <path d="M330 115 m-82 0 a82 82 0 1 1 164 0 a82 82 0 1 1 -164 0"/>
    <path d="M242 115 H418"/>
    <path d="M330 27 V203"/>
  </g>
  <g class="f-accent-stroke">
    <path d="M330 115 L392 88" marker-end="url(#arr-rope)"/>
  </g>
  <g class="f-stroke">
    <path d="M330 115 L374 150" marker-end="url(#arr-rope-ink)"/>
  </g>
  <g class="f-accent-stroke">
    <path d="M378 115 A48 48 0 0 0 374 96"/>
  </g>
  <g class="f-stroke">
    <path d="M378 115 A48 48 0 0 1 368 145"/>
  </g>
  <g class="f-label f-small">
    <text x="426" y="74">q at m</text>
    <text x="402" y="178">k at n</text>
    <text x="422" y="104" class="f-accent-fill">mθ</text>
    <text x="422" y="130">nθ</text>
    <text x="114" y="44">rotate q by mθ</text>
    <text x="114" y="58">k by nθ</text>
    <text x="114" y="72">in each pair of</text>
    <text x="114" y="86">dimensions</text>
    <text x="516" y="88">qᵀk depends on</text>
    <text x="516" y="102" class="f-accent-fill">(m - n)θ</text>
    <text x="516" y="130">values V are</text>
    <text x="516" y="144">not rotated</text>
    <text x="330" y="226" text-anchor="middle">one frequency pair of one head</text>
  </g>
</svg>""",
    },

    "new-prefill-decode": {
        "caption": "Prefill runs the prompt in one parallel, compute-bound pass and sets time to first token; decode emits one token per memory-bound pass, so weights and cache stream again each step.",
        "credit": "Original diagram, adapted from Kwon et al., Efficient Memory Management for Large Language Model Serving with PagedAttention (2023).",
        "svg": """<svg viewBox="0 0 660 215" role="img" aria-label="Prefill and decode timeline">
  <g class="f-label f-small">
    <text x="140" y="18" text-anchor="middle">prefill, compute-bound</text>
    <text x="414" y="18" text-anchor="middle" class="f-accent-fill">decode, memory-bound</text>
  </g>
  <g class="f-stroke">
    <rect x="40" y="28" width="200" height="48"/>
    <rect x="260" y="28" width="96" height="48"/>
    <rect x="366" y="28" width="96" height="48"/>
    <rect x="472" y="28" width="96" height="48"/>
  </g>
  <g class="f-label">
    <text x="140" y="50" text-anchor="middle">prompt</text>
    <text x="140" y="66" text-anchor="middle" class="f-small">P tokens, one pass</text>
    <text x="308" y="50" text-anchor="middle">token 1</text>
    <text x="308" y="66" text-anchor="middle" class="f-small">one pass</text>
    <text x="414" y="50" text-anchor="middle">token 2</text>
    <text x="520" y="50" text-anchor="middle">token 3</text>
    <text x="414" y="66" text-anchor="middle" class="f-small">one pass</text>
    <text x="520" y="66" text-anchor="middle" class="f-small">one pass</text>
  </g>
  <g class="f-line">
    <path d="M40 108 H260"/><path d="M40 100 V116"/><path d="M260 100 V116"/>
    <path d="M260 156 H366"/><path d="M260 148 V164"/><path d="M366 148 V164"/>
  </g>
  <g class="f-label">
    <text x="150" y="128" text-anchor="middle">TTFT</text>
    <text x="150" y="142" text-anchor="middle" class="f-small">time to first token</text>
    <text x="313" y="176" text-anchor="middle">TPOT</text>
    <text x="313" y="190" text-anchor="middle" class="f-small">time per output token</text>
  </g>
  <g class="f-label f-small">
    <text x="600" y="108" text-anchor="middle">weights + cache</text>
    <text x="600" y="122" text-anchor="middle">stream each step</text>
  </g>
</svg>""",
    },

    "new-chat-template": {
        "caption": "A chat template turns a conversation into one token stream, with special markers abbreviated here. The loss mask zeroes the prompt tokens and scores only the response tokens, including the end-of-turn marker.",
        "credit": "Original diagram, adapted from Ouyang et al., “Training language models to follow instructions with human feedback” (2022), and the Llama 3 chat template in Grattafiori et al., “The Llama 3 Herd of Models” (2024).",
        "svg": """<svg viewBox="0 0 660 190" role="img" aria-label="Chat template tokens with a loss mask">
  <g class="f-label f-small">
    <text x="266" y="30" text-anchor="middle">prompt tokens: masked</text>
    <text x="537" y="30" text-anchor="middle">response: scored</text>
  </g>
  <g class="f-line">
    <path d="M63 44 H469"/>
    <path d="M477 44 H597"/>
  </g>
  <g class="f-line">
    <rect x="63" y="62" width="66" height="38"/>
    <rect x="137" y="62" width="44" height="38"/>
    <rect x="189" y="62" width="56" height="38"/>
    <rect x="253" y="62" width="80" height="38"/>
    <rect x="341" y="62" width="56" height="38"/>
    <rect x="405" y="62" width="64" height="38"/>
  </g>
  <g class="f-accent-stroke">
    <rect x="477" y="62" width="56" height="38"/>
    <rect x="541" y="62" width="56" height="38"/>
  </g>
  <g class="f-accent-fill" opacity=".15">
    <rect x="477" y="62" width="56" height="38"/>
    <rect x="541" y="62" width="56" height="38"/>
  </g>
  <g class="f-label">
    <text x="96" y="86" text-anchor="middle">begin</text>
    <text x="159" y="86" text-anchor="middle">user</text>
    <text x="217" y="86" text-anchor="middle">What is</text>
    <text x="293" y="86" text-anchor="middle">the capital?</text>
    <text x="369" y="86" text-anchor="middle" class="f-mono">&lt;|eot|&gt;</text>
    <text x="437" y="86" text-anchor="middle">assistant</text>
    <text x="505" y="86" text-anchor="middle">Paris.</text>
    <text x="569" y="86" text-anchor="middle" class="f-mono">&lt;|eot|&gt;</text>
  </g>
  <g class="f-label f-small">
    <text x="96" y="124" text-anchor="middle">0</text><text x="159" y="124" text-anchor="middle">0</text><text x="217" y="124" text-anchor="middle">0</text><text x="293" y="124" text-anchor="middle">0</text><text x="369" y="124" text-anchor="middle">0</text><text x="437" y="124" text-anchor="middle">0</text>
    <text x="505" y="124" text-anchor="middle" class="f-accent-fill">1</text><text x="569" y="124" text-anchor="middle" class="f-accent-fill">1</text>
    <text x="63" y="150">loss weight</text>
  </g>
  <g class="f-label f-small">
    <text x="330" y="178" text-anchor="middle">gradient flows only through tokens with weight 1</text>
  </g>
</svg>""",
    },

    "new-tokenization-pieces": {
        "caption": "Byte-pair encoding splits text into learned pieces, then maps each piece to an integer id; common words and digit runs break at arbitrary boundaries.",
        "credit": "Original diagram, adapted from Sennrich et al., “Neural Machine Translation of Rare Words with Subword Units” (2015); token ids from the tiktoken o200k_base encoding.",
        "svg": """<svg viewBox="0 0 660 200" role="img" aria-label="Text split into token pieces and ids">
  <defs>
    <marker id="arrTok" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" class="f-accent-fill"/>
    </marker>
  </defs>
  <g class="f-label f-small">
    <text x="80" y="28" text-anchor="middle">text</text>
    <text x="338" y="28" text-anchor="middle">token pieces</text>
    <text x="563" y="28" text-anchor="middle">token ids</text>
  </g>
  <g class="f-stroke">
    <rect x="20" y="42" width="120" height="40"/>
    <rect x="216" y="42" width="76" height="40"/><rect x="300" y="42" width="76" height="40"/><rect x="384" y="42" width="76" height="40"/>
    <rect x="20" y="112" width="120" height="40"/>
    <rect x="216" y="112" width="76" height="40"/><rect x="300" y="112" width="76" height="40"/>
    <rect x="480" y="42" width="50" height="40"/><rect x="538" y="42" width="50" height="40"/><rect x="596" y="42" width="50" height="40"/>
    <rect x="480" y="112" width="50" height="40"/><rect x="538" y="112" width="50" height="40"/>
  </g>
  <g class="f-label">
    <text x="80" y="67" text-anchor="middle">strawberry</text>
    <text x="254" y="67" text-anchor="middle">st</text><text x="338" y="67" text-anchor="middle">raw</text><text x="422" y="67" text-anchor="middle">berry</text>
    <text x="80" y="137" text-anchor="middle">12345</text>
    <text x="254" y="137" text-anchor="middle">123</text><text x="338" y="137" text-anchor="middle">45</text>
  </g>
  <g class="f-label f-mono">
    <text x="505" y="67" text-anchor="middle">302</text><text x="563" y="67" text-anchor="middle">1618</text><text x="621" y="67" text-anchor="middle">19772</text>
    <text x="505" y="137" text-anchor="middle">7633</text><text x="563" y="137" text-anchor="middle">2548</text>
  </g>
  <g class="f-line">
    <path d="M144 62 H210" marker-end="url(#arrTok)"/>
    <path d="M464 62 H474" marker-end="url(#arrTok)"/>
    <path d="M144 132 H210" marker-end="url(#arrTok)"/>
    <path d="M380 132 H474" marker-end="url(#arrTok)"/>
  </g>
  <g class="f-label f-small">
    <text x="330" y="184" text-anchor="middle">o200k_base encoding: 3 pieces for "strawberry", 2 for "12345"</text>
  </g>
</svg>""",
    },

    "new-passk-decay": {
        "caption": "Passing one run is not reliability: if a task succeeds 70% of the time, requiring five consecutive successes drops the rate to about 17%.",
        "credit": "Original chart, illustrative; adapted from Yao et al., “tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains” (2024).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="Pass power k curves for per-run success rates of 0.5, 0.7, and 0.9">
  <g class="f-line"><path d="M70 200 H500"/><path d="M70 200 V24"/></g>
  <g class="f-line" stroke-dasharray="3 4"><path d="M70 112 H500"/></g>
  <g class="f-stroke">
    <path d="M90 112 L190 156 L290 178 L390 189 L490 194.5"/>
    <path d="M90 76.8 L190 113.8 L290 139.6 L390 157.7 L490 170.4"/>
  </g>
  <g class="f-accent-stroke"><path d="M90 41.6 L190 57.4 L290 71.7 L390 84.6 L490 96.1"/></g>
  <g class="f-label f-small">
    <text x="62" y="28" text-anchor="end">100%</text>
    <text x="62" y="116" text-anchor="end">50%</text>
    <text x="62" y="204" text-anchor="end">0%</text>
    <text x="90" y="216" text-anchor="middle">1</text>
    <text x="190" y="216" text-anchor="middle">2</text>
    <text x="290" y="216" text-anchor="middle">3</text>
    <text x="390" y="216" text-anchor="middle">4</text>
    <text x="490" y="216" text-anchor="middle">5</text>
    <text x="285" y="232" text-anchor="middle">trials (k)</text>
    <text x="510" y="100" class="f-accent-fill">p = 0.9</text>
    <text x="510" y="174">p = 0.7</text>
    <text x="510" y="198">p = 0.5</text>
  </g>
</svg>""",
    },

    "new-token-pipeline": {
        "caption": "One forward pass turns token IDs into vectors, rewrites them through N blocks, and projects the last position to a probability over the vocabulary; a sampling rule picks the next token.",
        "credit": "Original diagram, adapted from Vaswani et al., “Attention Is All You Need” (2017), and Grattafiori et al., “The Llama 3 Herd of Models” (2024).",
        "svg": """<svg viewBox="0 0 660 180" role="img" aria-label="Forward pass from token IDs to sampled token">
  <defs>
    <marker id="arr-pipe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0 L10 5 L0 10 z" fill="#1d1d1f"/>
    </marker>
  </defs>
  <g class="f-stroke">
    <rect x="8" y="58" width="76" height="60" fill="none"/>
    <rect x="108" y="58" width="100" height="60" fill="none"/>
    <rect x="230" y="58" width="100" height="60" fill="none"/>
    <rect x="352" y="58" width="84" height="60" fill="none"/>
    <rect x="458" y="58" width="84" height="60" fill="none"/>
    <rect x="564" y="58" width="88" height="60" fill="none"/>
  </g>
  <g class="f-line">
    <path d="M84 88 H104" marker-end="url(#arr-pipe)"/>
    <path d="M208 88 H226" marker-end="url(#arr-pipe)"/>
    <path d="M330 88 H348" marker-end="url(#arr-pipe)"/>
    <path d="M436 88 H454" marker-end="url(#arr-pipe)"/>
    <path d="M542 88 H560" marker-end="url(#arr-pipe)"/>
  </g>
  <g class="f-label">
    <text x="46" y="84" text-anchor="middle">token IDs</text>
    <text x="46" y="102" text-anchor="middle" class="f-small">five integers</text>
    <text x="158" y="84" text-anchor="middle">embedding</text>
    <text x="158" y="102" text-anchor="middle" class="f-small">lookup row</text>
    <text x="280" y="84" text-anchor="middle">N × block</text>
    <text x="280" y="102" text-anchor="middle" class="f-small">two sublayers</text>
    <text x="394" y="84" text-anchor="middle">logits</text>
    <text x="394" y="102" text-anchor="middle" class="f-small">raw scores</text>
    <text x="500" y="84" text-anchor="middle">softmax</text>
    <text x="500" y="102" text-anchor="middle" class="f-small">probabilities</text>
    <text x="608" y="84" text-anchor="middle">sample</text>
    <text x="608" y="102" text-anchor="middle" class="f-small">next token</text>
    <text x="330" y="152" text-anchor="middle" class="f-small">append the sampled token and run the function again</text>
  </g>
</svg>""",
    },

    "new-distill-soft-targets": {
        "caption": "A hard label assigns all probability to one token; the teacher's softened distribution at T = 2 ranks the alternatives, and the student is trained to match that ranking.",
        "credit": "Original chart, illustrative; adapted from Hinton et al., Distilling the Knowledge in a Neural Network (2015).",
        "svg": """<svg viewBox="0 0 660 230" role="img" aria-label="Hard label versus teacher soft targets">
  <g class="f-line"><path d="M60 176 H620"/><path d="M60 176 V30"/></g>
  <g class="f-label f-small">
    <text class="f-small" x="16" y="38">probability</text>
    <text class="f-small" x="180" y="216" text-anchor="middle">hard label</text>
    <text class="f-small" x="330" y="216" text-anchor="middle">teacher, T = 1</text>
    <text class="f-small" x="480" y="216" text-anchor="middle">teacher, T = 2</text>
  </g>
  <g class="f-stroke" fill="none">
    <rect x="150" y="56" width="22" height="120"/><rect x="182" y="174" width="22" height="2"/><rect x="214" y="174" width="22" height="2"/><rect x="246" y="174" width="22" height="2"/>
    <rect x="300" y="76" width="22" height="100"/><rect x="332" y="162" width="22" height="14"/><rect x="364" y="171" width="22" height="5"/><rect x="396" y="174" width="22" height="2"/>
  </g>
  <g class="f-accent-stroke" fill="none">
    <rect x="450" y="106" width="22" height="70"/><rect x="482" y="150" width="22" height="26"/><rect x="514" y="161" width="22" height="15"/><rect x="546" y="167" width="22" height="9"/>
  </g>
  <g class="f-label f-small" text-anchor="middle">
    <text class="f-small" x="161" y="192">A</text><text class="f-small" x="193" y="192">B</text><text class="f-small" x="225" y="192">C</text><text class="f-small" x="257" y="192">D</text>
    <text class="f-small" x="311" y="192">A</text><text class="f-small" x="343" y="192">B</text><text class="f-small" x="375" y="192">C</text><text class="f-small" x="407" y="192">D</text>
    <text class="f-small" x="461" y="192">A</text><text class="f-small" x="493" y="192">B</text><text class="f-small" x="525" y="192">C</text><text class="f-small" x="557" y="192">D</text>
  </g>
  <g class="f-label f-small"><text class="f-accent-fill" x="545" y="88" text-anchor="middle">B ranked close to A</text></g>
</svg>""",
    },

    "new-rag-pipeline": {
        "caption": "A RAG pipeline: the query is embedded and matched against chunk vectors, the top chunks are retrieved and ranked, and the winner is pasted into the prompt ahead of generation.",
        "credit": "Original diagram, adapted from Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020).",
        "svg": """<svg viewBox="0 0 660 220" role="img" aria-label="RAG pipeline from query to answer">
  <defs><marker id="arrRag" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#1d1d1f"/></marker></defs>
  <g class="f-stroke">
    <rect x="16" y="44" width="86" height="44"/>
    <rect x="130" y="44" width="86" height="44"/>
    <rect x="244" y="20" width="100" height="26"/><rect x="244" y="54" width="100" height="26"/><rect x="244" y="88" width="100" height="26"/>
    <rect x="378" y="44" width="92" height="44"/>
    <rect x="502" y="44" width="140" height="44"/>
    <rect x="244" y="152" width="100" height="36"/>
  </g>
  <g class="f-line">
    <path d="M102 66 H130" marker-end="url(#arrRag)"/>
    <path d="M216 66 H244"/>
    <path d="M344 33 H360 V60 H378" marker-end="url(#arrRag)"/>
    <path d="M344 67 H378" marker-end="url(#arrRag)"/>
    <path d="M344 101 H360 V72 H378" marker-end="url(#arrRag)"/>
    <path d="M470 66 H502" marker-end="url(#arrRag)"/>
    <path d="M294 152 V114" marker-end="url(#arrRag)"/>
  </g>
  <g class="f-label">
    <text x="59" y="63" text-anchor="middle">query</text><text x="59" y="79" text-anchor="middle" class="f-small">user question</text>
    <text x="173" y="63" text-anchor="middle">embed</text><text x="173" y="79" text-anchor="middle" class="f-small">vector</text>
    <text x="294" y="37" text-anchor="middle">chunk A</text><text x="294" y="71" text-anchor="middle">chunk B</text><text x="294" y="105" text-anchor="middle">chunk C</text>
    <text x="424" y="63" text-anchor="middle">top-k + rerank</text><text x="424" y="79" text-anchor="middle" class="f-small">keep 5</text>
    <text x="572" y="63" text-anchor="middle">prompt + generate</text><text x="572" y="79" text-anchor="middle" class="f-small">answer with sources</text>
    <text x="294" y="170" text-anchor="middle">index</text><text x="294" y="184" text-anchor="middle" class="f-small">133 chunk vectors</text>
  </g>
  <g class="f-label f-small">
    <text class="f-accent-fill" x="424" y="106" text-anchor="middle">cosine 0.96</text>
    <text class="f-accent-fill" x="572" y="106" text-anchor="middle">2,500 tokens in context</text>
  </g>
</svg>""",
    },

    "new-long-context": {
        "caption": "Accuracy on a retrieval task tends to be highest at the start and end of a long context and lowest in the middle, while the key-value cache grows linearly with every token.",
        "credit": "Original chart, illustrative; adapted from Liu et al., Lost in the Middle (2023), and Chen et al., Positional Interpolation (2023).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="U-shaped accuracy across context position with KV cache growth">
  <g class="f-line"><path d="M60 184 V30"/><path d="M60 184 H300"/></g>
  <g class="f-label f-small">
    <text class="f-small" x="14" y="38">accuracy</text>
    <text class="f-small" x="180" y="220" text-anchor="middle">position of the relevant passage</text>
    <text class="f-small" x="60" y="200" text-anchor="middle">start</text><text class="f-small" x="180" y="200" text-anchor="middle">middle</text><text class="f-small" x="300" y="200" text-anchor="middle">end</text>
  </g>
  <g class="f-stroke"><path d="M60 52 C100 60 130 124 180 146 C230 124 260 58 300 50" class="f-accent-stroke"/></g>
  <g class="f-line" stroke-dasharray="3 4"><path d="M60 52 H300"/></g>
  <g class="f-label f-small"><text class="f-accent-fill" x="180" y="166" text-anchor="middle">lost in the middle</text></g>
  <g class="f-line"><path d="M380 184 V30"/><path d="M380 184 H620"/></g>
  <g class="f-label f-small">
    <text class="f-small" x="380" y="200" text-anchor="middle">0</text><text class="f-small" x="500" y="200" text-anchor="middle">64K</text><text class="f-small" x="620" y="200" text-anchor="middle">128K</text>
    <text class="f-small" x="500" y="220" text-anchor="middle">context length</text>
  </g>
  <g class="f-label f-small"><text class="f-small" x="620" y="38" text-anchor="end">KV cache</text></g>
  <g class="f-line"><path d="M380 184 L620 46" class="f-accent-stroke"/></g>
  <g class="f-label f-small">
    <text class="f-accent-fill" x="620" y="64" text-anchor="end">16 GiB at 128K</text>
    <text class="f-accent-fill" x="392" y="64">128 KiB per token</text>
  </g>
</svg>""",
    },

    "new-vision-tokens": {
        "caption": "An image is cut into patches, encoded into vectors, projected into the language model's hidden size, and appended to the sequence as image tokens.",
        "credit": "Original diagram, adapted from Dosovitskiy et al., An Image is Worth 16x16 Words (2020), and Liu et al., Visual Instruction Tuning (2023).",
        "svg": """<svg viewBox="0 0 660 220" role="img" aria-label="Image patches to tokens pipeline">
  <defs><marker id="arrVis" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#1d1d1f"/></marker></defs>
  <g class="f-stroke">
    <rect x="16" y="46" width="76" height="76"/>
    <path d="M35 46 V122"/><path d="M54 46 V122"/><path d="M73 46 V122"/><path d="M16 65 H92"/><path d="M16 84 H92"/><path d="M16 103 H92"/>
    <rect x="124" y="54" width="74" height="60"/>
    <rect x="232" y="54" width="84" height="60"/>
    <rect x="350" y="54" width="128" height="60"/>
    <rect x="510" y="42" width="132" height="84"/>
  </g>
  <g class="f-line">
    <path d="M92 84 H124" marker-end="url(#arrVis)"/>
    <path d="M198 84 H232" marker-end="url(#arrVis)"/>
    <path d="M316 84 H350" marker-end="url(#arrVis)"/>
    <path d="M478 84 H510" marker-end="url(#arrVis)"/>
  </g>
  <g class="f-accent-fill">
    <rect x="374" y="70" width="14" height="14"/><rect x="392" y="70" width="14" height="14"/><rect x="410" y="70" width="14" height="14"/><rect x="428" y="70" width="14" height="14"/>
  </g>
  <g class="f-label">
    <text x="54" y="142" text-anchor="middle" class="f-small">16×16 patches</text>
    <text x="161" y="80" text-anchor="middle">encoder</text><text x="161" y="96" text-anchor="middle" class="f-small">ViT</text>
    <text x="274" y="80" text-anchor="middle">projector</text><text x="274" y="96" text-anchor="middle" class="f-small">MLP</text>
    <text x="414" y="104" text-anchor="middle" class="f-small">image tokens</text>
    <text x="576" y="72" text-anchor="middle">text tokens</text>
    <text x="576" y="90" text-anchor="middle">+ image tokens</text>
    <text x="576" y="106" text-anchor="middle" class="f-small">one sequence</text>
    <text x="414" y="152" text-anchor="middle" class="f-small">342 tokens at 512 px, pooled</text>
    <text x="576" y="152" text-anchor="middle" class="f-small">shared transformer</text>
  </g>
</svg>""",
    },

    "new-injection-boundary": {
        "caption": "Untrusted content crosses a trust boundary into the agent's context and can steer a tool call. Sanitizing, capability allowlists, and human approval gates sit between the context and the action.",
        "credit": "Original diagram, adapted from Greshake et al., Indirect Prompt Injection (2023), and Debenedetti et al., Defeating Prompt Injections by Design (2025).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="Prompt injection trust boundary and three choke points">
  <defs><marker id="arrInj" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#1d1d1f"/></marker></defs>
  <g class="f-stroke">
    <rect x="18" y="50" width="108" height="72"/>
    <rect x="170" y="50" width="146" height="72"/>
    <rect x="376" y="50" width="118" height="72"/>
    <rect x="540" y="50" width="98" height="72"/>
  </g>
  <g class="f-line"><path d="M154 18 V216" stroke-dasharray="5 5"/></g>
  <g class="f-label f-small">
    <text class="f-accent-fill" x="160" y="16">trust boundary</text>
  </g>
  <g class="f-line">
    <path d="M126 86 H170" marker-end="url(#arrInj)"/>
    <path d="M316 86 H376" marker-end="url(#arrInj)"/>
    <path d="M494 86 H540" marker-end="url(#arrInj)"/>
  </g>
  <g class="f-label">
    <text x="72" y="76" text-anchor="middle">untrusted</text><text x="72" y="92" text-anchor="middle" class="f-small">README, web page</text><text x="72" y="106" text-anchor="middle" class="f-small">tool output</text>
    <text x="243" y="76" text-anchor="middle">context</text><text x="243" y="92" text-anchor="middle" class="f-small">system, user,</text><text x="243" y="106" text-anchor="middle" class="f-small">retrieved text</text>
    <text x="435" y="76" text-anchor="middle">model decision</text><text x="435" y="92" text-anchor="middle" class="f-small">next tool call</text>
    <text x="589" y="76" text-anchor="middle">action</text><text x="589" y="92" text-anchor="middle" class="f-small">write, run,</text><text x="589" y="106" text-anchor="middle" class="f-small">send</text>
  </g>
  <g class="f-stroke">
    <rect x="178" y="168" width="112" height="36"/><rect x="312" y="168" width="112" height="36"/><rect x="446" y="168" width="112" height="36"/>
  </g>
  <g class="f-line">
    <path d="M234 168 V126" marker-end="url(#arrInj)"/>
    <path d="M368 168 V126" marker-end="url(#arrInj)"/>
    <path d="M502 168 V126" marker-end="url(#arrInj)"/>
  </g>
  <g class="f-label">
    <text x="234" y="190" text-anchor="middle">sanitize</text>
    <text x="368" y="190" text-anchor="middle">allowlist</text>
    <text x="502" y="190" text-anchor="middle">human approval</text>
  </g>
  <g class="f-label f-small"><text class="f-accent-fill" x="330" y="228" text-anchor="middle">choke points between context and action</text></g>
</svg>""",
    },

    "new-quant-bits": {
        "caption": "Weight memory for a 70-billion-parameter model as precision drops from 16 to 4 bits, and what rounding a single weight to 4 bits does.",
        "credit": "Original diagram, adapted from Dettmers et al., LLM.int8() (2022), and Frantar et al., GPTQ (2022).",
        "svg": """<svg viewBox="0 0 660 230" role="img" aria-label="Model memory by bit width and rounding number line">
  <g class="f-label f-small">
    <text class="f-small" x="16" y="20">weights only, 70B parameters</text>
    <text class="f-small" x="16" y="214">one weight, group max 1.5, 4-bit scale 0.214</text>
    <text class="f-small" x="620" y="40" text-anchor="end">one weight, zoomed</text>
  </g>
  <g class="f-line"><path d="M70 160 V44"/><path d="M70 160 H330"/></g>
  <g class="f-stroke" fill="none">
    <rect x="88" y="44" width="34" height="116"/>
    <rect x="142" y="102" width="34" height="58"/>
    <rect x="196" y="131" width="34" height="29"/>
    <rect x="250" y="145" width="34" height="15"/>
  </g>
  <g class="f-label f-small" text-anchor="middle">
    <text class="f-small" x="105" y="174">16-bit</text><text class="f-small" x="159" y="174">8-bit</text><text class="f-small" x="213" y="174">4-bit</text><text class="f-small" x="267" y="174">2-bit</text>
    <text class="f-small" x="105" y="38">140 GB</text><text class="f-small" x="159" y="96">70 GB</text><text class="f-small" x="213" y="125">35 GB</text><text class="f-small" x="267" y="139">18 GB</text>
  </g>
  <g class="f-line"><path d="M380 150 H620"/></g>
  <g class="f-line" fill="none"><path d="M380 144 V156"/><path d="M460 144 V156"/><path d="M540 144 V156"/><path d="M620 144 V156"/></g>
  <g class="f-stroke" fill="none"><path d="M495 150 V88"/></g>
  <g class="f-accent-stroke"><path d="M483 150 V112"/></g>
  <g class="f-label f-small">
    <text class="f-small" x="380" y="172" text-anchor="middle">0</text><text class="f-small" x="460" y="172" text-anchor="middle">0.5</text><text class="f-small" x="540" y="172" text-anchor="middle">1.0</text><text class="f-small" x="620" y="172" text-anchor="middle">1.5</text>
    <text class="f-small" x="508" y="92">0.72 original</text>
    <text x="472" y="116" text-anchor="end" class="f-accent-fill">0.64 rounded</text>
  </g>
</svg>""",
    },

    "new-rl-loop": {
        "caption": "The RL loop for language models: a rollout group is scored, advantages are computed from the group mean, and the policy is updated inside a clipped, KL-anchored step. GRPO removes the learned critic.",
        "credit": "Original diagram, adapted from Schulman et al., Proximal Policy Optimization Algorithms (2017), and Shao et al., DeepSeekMath (2024).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="Reinforcement learning loop with critic and GRPO variant">
  <defs><marker id="arrRl" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#1d1d1f"/></marker></defs>
  <g class="f-stroke">
    <rect x="20" y="36" width="114" height="50"/>
    <rect x="172" y="36" width="126" height="50"/>
    <rect x="336" y="36" width="126" height="50"/>
    <rect x="500" y="36" width="126" height="50"/>
    <rect x="260" y="148" width="136" height="46"/>
    <rect x="430" y="148" width="126" height="46"/>
  </g>
  <g class="f-line">
    <path d="M134 61 H172" marker-end="url(#arrRl)"/>
    <path d="M298 61 H336" marker-end="url(#arrRl)"/>
    <path d="M462 61 H500" marker-end="url(#arrRl)"/>
    <path d="M563 86 V116 H328 V148" marker-end="url(#arrRl)"/>
    <path d="M260 171 H106 V86" marker-end="url(#arrRl)"/>
  </g>
  <g class="f-line" stroke-dasharray="3 4">
    <path d="M430 171 H399" marker-end="url(#arrRl)"/>
    <path d="M493 148 V86"/>
  </g>
  <g class="f-label">
    <text x="77" y="57" text-anchor="middle">policy</text><text x="77" y="73" text-anchor="middle" class="f-small">model</text>
    <text x="235" y="57" text-anchor="middle">rollouts</text><text x="235" y="73" text-anchor="middle" class="f-small">rewards 1, 1, 0, 0</text>
    <text x="399" y="57" text-anchor="middle">reward</text><text x="399" y="73" text-anchor="middle" class="f-small">verifier or model</text>
    <text x="563" y="57" text-anchor="middle">advantage</text><text x="563" y="73" text-anchor="middle" class="f-small">+0.5, +0.5, −0.5, −0.5</text>
    <text x="328" y="170" text-anchor="middle">policy update</text><text x="328" y="186" text-anchor="middle" class="f-small">clip + KL leash</text>
    <text x="493" y="170" text-anchor="middle">critic</text><text x="493" y="186" text-anchor="middle" class="f-small">PPO baseline only</text>
  </g>
  <g class="f-label f-small">
    <text class="f-accent-fill" x="493" y="212" text-anchor="middle">GRPO: group mean replaces the critic</text>
    <text class="f-small" x="20" y="226">dashed: PPO only</text>
  </g>
</svg>""",
    },

    "new-sampling-temperature": {
        "caption": "The same three-token distribution at three temperatures. Lower temperature sharpens the leader; top-p = 0.9 keeps the smallest set of tokens that reaches 90 percent of the mass.",
        "credit": "Original chart, illustrative; adapted from Holtzman et al., The Curious Case of Neural Text Degeneration (2019).",
        "svg": """<svg viewBox="0 0 660 230" role="img" aria-label="Three token distributions at different temperatures with top-p cutoff">
  <g class="f-line"><path d="M60 180 V30"/><path d="M60 180 H620"/></g>
  <g class="f-label f-small">
    <text x="14" y="44">prob.</text>
    <text x="130" y="24" text-anchor="middle">T = 0.5</text>
    <text x="330" y="24" text-anchor="middle">T = 1</text>
    <text x="530" y="24" text-anchor="middle">T = 2</text>
    <text x="96" y="194" text-anchor="middle">A</text><text x="130" y="194" text-anchor="middle">B</text><text x="164" y="194" text-anchor="middle">C</text>
    <text x="296" y="194" text-anchor="middle">A</text><text x="330" y="194" text-anchor="middle">B</text><text x="364" y="194" text-anchor="middle">C</text>
    <text x="496" y="194" text-anchor="middle">A</text><text x="530" y="194" text-anchor="middle">B</text><text x="564" y="194" text-anchor="middle">C</text>
    <text x="130" y="214" text-anchor="middle">top-p keeps 2</text>
    <text x="330" y="214" text-anchor="middle">top-p keeps 2</text>
    <text x="530" y="214" text-anchor="middle">top-p keeps 3</text>
    <text x="620" y="44" text-anchor="end" class="f-accent-fill">outline = top-p 0.9</text>
  </g>
  <g class="f-stroke" fill="none">
    <rect x="83" y="59" width="26" height="121"/><rect x="117" y="164" width="26" height="16"/><rect x="151" y="178" width="26" height="2"/>
    <rect x="283" y="87" width="26" height="93"/><rect x="317" y="146" width="26" height="34"/><rect x="351" y="167" width="26" height="13"/>
    <rect x="483" y="109" width="26" height="71"/><rect x="517" y="137" width="26" height="43"/><rect x="551" y="154" width="26" height="26"/>
  </g>
  <g class="f-accent-stroke" fill="none">
    <rect x="79" y="55" width="68" height="125"/>
    <rect x="279" y="83" width="68" height="97"/>
    <rect x="479" y="105" width="102" height="75"/>
  </g>
</svg>""",
    },
}
