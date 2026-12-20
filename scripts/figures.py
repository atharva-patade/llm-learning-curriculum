"""Original, hand-drawn SVG figures for LLM Notes.

Every figure is our own drawing in the site's editorial style; the caption
credits the paper or source the idea is adapted from.
"""

FIGURES: dict[str, dict[str, str]] = {
    "attention": {
        "caption": "Scaled dot-product attention: queries match keys, softmax normalizes the match, and the weights blend the values.",
        "credit": "Original diagram, adapted from Vaswani et al., “Attention Is All You Need” (2017).",
        "svg": """<svg viewBox="0 0 660 190" role="img" aria-label="Scaled dot-product attention flow">
  <g class="f-stroke">
    <rect x="8" y="66" width="82" height="58"/>
    <rect x="126" y="20" width="60" height="32"/>
    <rect x="126" y="79" width="60" height="32"/>
    <rect x="126" y="138" width="60" height="32"/>
    <rect x="228" y="44" width="96" height="100"/>
    <rect x="358" y="58" width="88" height="72"/>
    <rect x="480" y="58" width="72" height="72"/>
    <rect x="586" y="58" width="66" height="72"/>
  </g>
  <g class="f-line">
    <path d="M90 95 H108 V36 H126"/><path d="M108 95 V95 H126"/><path d="M108 95 V154 H126"/>
    <path d="M186 36 H206 V78 H228"/><path d="M186 95 H207 V94 H228"/><path d="M186 154 H206 V112 H228"/>
    <path d="M324 94 H358"/><path d="M446 94 H480"/><path d="M552 94 H586"/>
  </g>
  <g class="f-accent-stroke">
    <path d="M324 94 H358"/>
  </g>
  <g class="f-label">
    <text x="49" y="100" text-anchor="middle">X</text>
    <text x="49" y="115" text-anchor="middle" class="f-small">tokens</text>
    <text x="156" y="41" text-anchor="middle">Q</text>
    <text x="156" y="100" text-anchor="middle">K</text>
    <text x="156" y="159" text-anchor="middle">V</text>
    <text x="276" y="88" text-anchor="middle">QKᵀ / √d</text>
    <text x="276" y="106" text-anchor="middle" class="f-small">scores</text>
    <text x="402" y="88" text-anchor="middle">softmax</text>
    <text x="402" y="106" text-anchor="middle" class="f-small">weights A</text>
    <text x="516" y="88" text-anchor="middle">A · V</text>
    <text x="516" y="106" text-anchor="middle" class="f-small">mix values</text>
    <text x="619" y="88" text-anchor="middle">Z</text>
    <text x="619" y="106" text-anchor="middle" class="f-small">context</text>
    <text x="268" y="128" text-anchor="middle" class="f-small">causal mask</text>
  </g>
</svg>""",
    },
    "kv-cache": {
        "caption": "The KV cache grows linearly with every token, and at long contexts it can outweigh the model weights.",
        "credit": "Original diagram; memory term from the KV-cache formulation in the standard transformer literature.",
        "svg": """<svg viewBox="0 0 660 210" role="img" aria-label="KV cache growth">
  <g class="f-label">
    <text x="16" y="26" class="f-mono">KV bytes = 2 · layers · tokens · kv_heads · head_dim · bytes</text>
  </g>
  <g class="f-line"><path d="M60 190 H620"/><path d="M60 190 V40"/></g>
  <g class="f-label f-small">
    <text x="18" y="44">size</text><text x="18" y="58">(GB)</text>
    <text x="60" y="204" text-anchor="middle">4K</text><text x="212" y="204" text-anchor="middle">32K</text><text x="364" y="204" text-anchor="middle">64K</text><text x="516" y="204" text-anchor="middle">128K</text>
    <text x="620" y="204" text-anchor="middle">context</text>
  </g>
  <g class="f-line" stroke-dasharray="3 4"><path d="M60 140 H620"/></g>
  <g class="f-label f-small"><text x="624" y="144" text-anchor="end">weights</text></g>
  <g class="f-stroke"><rect x="52" y="166" width="34" height="24"/><rect x="204" y="132" width="34" height="58"/><rect x="356" y="90" width="34" height="100"/><rect x="508" y="24" width="34" height="166"/></g>
  <g class="f-accent-fill"><rect x="508" y="24" width="34" height="166" opacity=".18"/></g>
  <g class="f-label f-small"><text x="69" y="160" text-anchor="middle">1×</text><text x="221" y="126" text-anchor="middle">8×</text><text x="373" y="84" text-anchor="middle">16×</text><text x="525" y="18" text-anchor="middle">32×</text></g>
</svg>""",
    },
    "gqa-mla": {
        "caption": "Three ways to shrink the cache: every head keeps its own keys and values (MHA); query heads share KV heads (GQA); or keys and values are compressed into a latent vector (MLA).",
        "credit": "Original diagram, adapted from Ainslie et al., “GQA” (2023), and DeepSeek-AI, “DeepSeek-V2” (2024).",
        "svg": """<svg viewBox="0 0 660 230" role="img" aria-label="MHA versus GQA versus MLA">
  <g class="f-label f-small" text-anchor="middle">
    <text x="110" y="22">MHA</text><text x="330" y="22">GQA</text><text x="556" y="22">MLA</text>
  </g>
  <g class="f-line">
    <path d="M150 34 V210"/><path d="M420 34 V210"/>
  </g>
  <!-- MHA -->
  <g class="f-stroke">
    <rect x="30" y="44" width="28" height="18"/><rect x="30" y="70" width="28" height="18"/><rect x="30" y="96" width="28" height="18"/><rect x="30" y="122" width="28" height="18"/>
    <rect x="150" y="44" width="28" height="18"/><rect x="150" y="70" width="28" height="18"/><rect x="150" y="96" width="28" height="18"/><rect x="150" y="122" width="28" height="18"/>
  </g>
  <g class="f-line"><path d="M58 53 H150"/><path d="M58 79 H150"/><path d="M58 105 H150"/><path d="M58 131 H150"/></g>
  <!-- GQA -->
  <g class="f-stroke">
    <rect x="240" y="44" width="28" height="18"/><rect x="240" y="70" width="28" height="18"/><rect x="240" y="96" width="28" height="18"/><rect x="240" y="122" width="28" height="18"/>
    <rect x="360" y="50" width="28" height="18"/><rect x="360" y="102" width="28" height="18"/>
  </g>
  <g class="f-line"><path d="M268 53 H360 V59"/><path d="M268 79 H360 V59"/><path d="M268 105 H360 V111"/><path d="M268 131 H360 V111"/></g>
  <!-- MLA -->
  <g class="f-stroke">
    <rect x="450" y="44" width="28" height="18"/><rect x="450" y="70" width="28" height="18"/><rect x="450" y="96" width="28" height="18"/><rect x="450" y="122" width="28" height="18"/>
    <rect x="540" y="40" width="44" height="100"/>
  </g>
  <g class="f-line"><path d="M478 53 H540"/><path d="M478 79 H540"/><path d="M478 105 H540"/><path d="M478 131 H540"/></g>
  <g class="f-label f-small">
    <text x="44" y="176" text-anchor="middle">Q heads</text><text x="164" y="176" text-anchor="middle">KV heads</text>
    <text x="254" y="176" text-anchor="middle">Q heads</text><text x="374" y="176" text-anchor="middle">KV heads</text>
    <text x="464" y="176" text-anchor="middle">Q heads</text><text x="562" y="176" text-anchor="middle">KV latent</text>
  </g>
  <g class="f-label f-small f-accent-fill">
    <text x="330" y="202" text-anchor="middle">cache ∝ kv_heads</text><text x="330" y="218" text-anchor="middle">cache ∝ latent rank</text>
  </g>
</svg>""",
    },
    "moe": {
        "caption": "A router sends each token to a few experts; the rest of the parameters stay idle for that token.",
        "credit": "Original diagram, adapted from Fedus et al., “Switch Transformers” (2022), and Dai et al., “DeepSeekMoE” (2024).",
        "svg": """<svg viewBox="0 0 660 210" role="img" aria-label="Mixture of experts routing">
  <g class="f-stroke">
    <rect x="20" y="86" width="80" height="40"/><rect x="140" y="74" width="84" height="64"/>
    <rect x="290" y="30" width="96" height="30"/><rect x="290" y="68" width="96" height="30"/>
    <rect x="290" y="106" width="96" height="30"/><rect x="290" y="144" width="96" height="30"/>
    <rect x="470" y="86" width="96" height="40"/>
  </g>
  <g class="f-line">
    <path d="M100 106 H140"/>
    <path d="M224 90 C250 70 262 48 290 45"/><path d="M224 98 C250 86 262 86 290 83"/>
    <path d="M224 114 C250 124 262 122 290 121"/><path d="M224 122 C250 140 262 156 290 159"/>
    <path d="M386 45 C420 60 440 86 470 100"/><path d="M386 83 C420 88 440 96 470 102"/>
    <path d="M386 121 C420 116 440 110 470 108"/><path d="M386 159 C420 146 440 122 470 112"/>
  </g>
  <g class="f-accent-stroke">
    <path d="M224 90 C250 70 262 48 290 45"/><path d="M224 114 C250 124 262 122 290 121"/>
    <path d="M386 45 C420 60 440 86 470 100"/><path d="M386 121 C420 116 440 110 470 108"/>
  </g>
  <g class="f-label">
    <text x="60" y="110" text-anchor="middle">token</text>
    <text x="182" y="103" text-anchor="middle">router</text><text x="182" y="119" text-anchor="middle" class="f-small">top-k</text>
    <text x="338" y="50" text-anchor="middle">expert 1</text><text x="338" y="88" text-anchor="middle">expert 2</text>
    <text x="338" y="126" text-anchor="middle">expert 3</text><text x="338" y="164" text-anchor="middle">expert 4</text>
    <text x="518" y="104" text-anchor="middle">weighted sum</text>
    <text x="182" y="170" text-anchor="middle" class="f-small">+ shared expert</text>
  </g>
  <g class="f-label f-small f-accent-fill"><text x="338" y="198" text-anchor="middle">selected: experts 1 and 3</text></g>
</svg>""",
    },
    "rope": {
        "caption": "RoPE rotates each query and key by an angle proportional to its position, so their dot product depends only on the relative offset.",
        "credit": "Original diagram, adapted from Su et al., “RoFormer” (2021).",
        "svg": """<svg viewBox="0 0 660 230" role="img" aria-label="Rotary position embedding">
  <g class="f-line"><path d="M330 115 m-78 0 a78 78 0 1 1 156 0 a78 78 0 1 1 -156 0"/></g>
  <g class="f-line"><path d="M252 115 H408"/><path d="M330 37 V193"/></g>
  <g class="f-accent-stroke"><path d="M330 115 L382 78"/></g>
  <g class="f-stroke"><path d="M330 115 L366 152"/></g>
  <g class="f-line"><path d="M330 115 L366 152"/></g>
  <g class="f-label f-small">
    <text x="392" y="74" class="f-accent-fill">q at position m</text>
    <text x="374" y="166">k at position n</text>
    <text x="150" y="44">rotate q by mθ,</text><text x="150" y="58">k by nθ</text>
    <text x="500" y="88">qᵀk depends on</text><text x="500" y="102" class="f-accent-fill">(m − n)</text>
    <text x="330" y="216" text-anchor="middle">2D slice of one RoPE subspace</text>
  </g>
</svg>""",
    },
    "lora": {
        "caption": "LoRA freezes the original weight and learns a low-rank update alongside it; the branch can be merged back after training.",
        "credit": "Original diagram, adapted from Hu et al., “LoRA” (2021).",
        "svg": """<svg viewBox="0 0 660 200" role="img" aria-label="LoRA low-rank adaptation">
  <g class="f-stroke">
    <rect x="40" y="36" width="120" height="56"/><rect x="40" y="118" width="120" height="56"/>
    <rect x="232" y="36" width="86" height="48"/><rect x="232" y="126" width="86" height="48"/>
    <circle cx="404" cy="104" r="18"/>
    <rect x="486" y="76" width="120" height="56"/>
  </g>
  <g class="f-line">
    <path d="M20 64 H40"/><path d="M20 146 H40"/>
    <path d="M160 64 H196 V84 H232"/><path d="M160 146 H196 V150 H232"/>
    <path d="M318 60 H372 V94 H386"/><path d="M318 150 H372 V114 H386"/>
    <path d="M422 104 H486"/><path d="M546 104 H596"/>
  </g>
  <g class="f-line" stroke-dasharray="3 4"><path d="M160 64 C210 64 230 104 260 104"/></g>
  <g class="f-label">
    <text x="100" y="60" text-anchor="middle">W (frozen)</text>
    <text x="100" y="76" text-anchor="middle" class="f-small">pretrained weight</text>
    <text x="100" y="142" text-anchor="middle">ΔW = B · A</text>
    <text x="100" y="158" text-anchor="middle" class="f-small">low rank, trainable</text>
    <text x="275" y="58" text-anchor="middle">B</text><text x="275" y="72" text-anchor="middle" class="f-small">d × r</text>
    <text x="275" y="148" text-anchor="middle">A</text><text x="275" y="162" text-anchor="middle" class="f-small">r × d</text>
    <text x="404" y="110" text-anchor="middle">+</text>
    <text x="546" y="100" text-anchor="middle">W + B·A</text>
    <text x="546" y="116" text-anchor="middle" class="f-small">merged output</text>
    <text x="618" y="100" class="f-small">h</text>
    <text x="20" y="50" class="f-small">x</text>
  </g>
</svg>""",
    },
    "alignment": {
        "caption": "Three post-training setups: a reward model plus PPO (RLHF), a direct preference loss on pairs (DPO), and a deterministic verifier as reward (RLVR).",
        "credit": "Original diagram, adapted from Ouyang et al. (2022), Rafailov et al. (2023), and DeepSeek-AI, “DeepSeek-R1” (2025).",
        "svg": """<svg viewBox="0 0 660 250" role="img" aria-label="RLHF, DPO, and RLVR">
  <g class="f-line"><path d="M14 88 H646"/><path d="M14 168 H646"/></g>
  <g class="f-stroke">
    <!-- RLHF row -->
    <rect x="20" y="26" width="108" height="46"/><rect x="166" y="26" width="118" height="46"/><rect x="322" y="26" width="118" height="46"/><rect x="478" y="26" width="108" height="46"/>
    <!-- DPO row -->
    <rect x="20" y="106" width="108" height="46"/><rect x="166" y="106" width="118" height="46"/><rect x="322" y="106" width="118" height="46"/>
    <!-- RLVR row -->
    <rect x="20" y="186" width="108" height="46"/><rect x="166" y="186" width="118" height="46"/><rect x="322" y="186" width="118" height="46"/><rect x="478" y="186" width="108" height="46"/>
  </g>
  <g class="f-line">
    <path d="M128 49 H166"/><path d="M284 49 H322"/><path d="M440 49 H478"/>
    <path d="M128 129 H166"/><path d="M284 129 H322"/>
    <path d="M128 209 H166"/><path d="M284 209 H322"/><path d="M440 209 H478"/>
  </g>
  <g class="f-label">
    <text x="74" y="48" text-anchor="middle">prompt</text><text x="74" y="62" text-anchor="middle" class="f-small">+ responses</text>
    <text x="225" y="48" text-anchor="middle">reward model</text><text x="225" y="62" text-anchor="middle" class="f-small">preference data</text>
    <text x="381" y="48" text-anchor="middle">PPO + KL</text><text x="381" y="62" text-anchor="middle" class="f-small">policy update</text>
    <text x="532" y="48" text-anchor="middle">aligned model</text>
    <text x="74" y="128" text-anchor="middle">prompt</text><text x="74" y="142" text-anchor="middle" class="f-small">chosen / rejected</text>
    <text x="225" y="128" text-anchor="middle">DPO loss</text><text x="225" y="142" text-anchor="middle" class="f-small">no reward model</text>
    <text x="381" y="128" text-anchor="middle">policy update</text>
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
    "react": {
        "caption": "The agent loop: reason about the state, act with a tool, observe the result, repeat until done.",
        "credit": "Original diagram, adapted from Yao et al., “ReAct” (2022).",
        "svg": """<svg viewBox="0 0 660 220" role="img" aria-label="ReAct loop">
  <g class="f-stroke">
    <rect x="250" y="20" width="160" height="44"/>
    <rect x="470" y="88" width="160" height="44"/>
    <rect x="250" y="156" width="160" height="44"/>
    <rect x="30" y="88" width="160" height="44"/>
  </g>
  <g class="f-line">
    <path d="M410 42 C450 42 520 54 540 88"/>
    <path d="M550 132 C520 166 450 178 410 178"/>
    <path d="M250 178 C170 178 110 166 110 132"/>
    <path d="M110 88 C130 54 170 42 210 42"/>
  </g>
  <g class="f-label">
    <text x="330" y="46" text-anchor="middle">reason</text>
    <text x="550" y="114" text-anchor="middle">act</text>
    <text x="330" y="182" text-anchor="middle">observe</text>
    <text x="110" y="114" text-anchor="middle">goal / state</text>
    <text x="330" y="140" text-anchor="middle" class="f-small">repeat until done or budget exhausted</text>
  </g>
</svg>""",
    },
    "harness": {
        "caption": "A harness wraps the model in a loop, with context, tools, memory, permissions, and traces around it.",
        "credit": "Original diagram, adapted from Raschka, “Components of a Coding Agent” (2026).",
        "svg": """<svg viewBox="0 0 660 260" role="img" aria-label="Harness components around a model">
  <g class="f-stroke">
    <rect x="20" y="18" width="620" height="224"/>
    <rect x="150" y="62" width="360" height="136"/>
    <rect x="272" y="104" width="116" height="52"/>
  </g>
  <g class="f-label">
    <text x="330" y="128" text-anchor="middle">model</text><text x="330" y="144" text-anchor="middle" class="f-small">next-token</text>
    <text x="330" y="86" text-anchor="middle">agent loop</text>
    <text x="330" y="186" text-anchor="middle" class="f-small">observe · inspect · choose · act</text>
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
        "caption": "Spending more tokens at inference time buys accuracy — but the returns depend on the method and the task.",
        "credit": "Original chart, illustrative; adapted from Snell et al. (2024) and Muennighoff et al., “s1” (2025).",
        "svg": """<svg viewBox="0 0 660 240" role="img" aria-label="Accuracy versus test-time compute">
  <g class="f-line"><path d="M70 200 H620"/><path d="M70 200 V24"/></g>
  <g class="f-label f-small">
    <text x="20" y="30">accuracy</text>
    <text x="614" y="222" text-anchor="end">tokens at inference</text>
    <text x="70" y="216" text-anchor="middle">1×</text><text x="250" y="216" text-anchor="middle">8×</text><text x="430" y="216" text-anchor="middle">32×</text><text x="610" y="216" text-anchor="middle">128×</text>
  </g>
  <g class="f-line" stroke-dasharray="3 4"><path d="M70 70 H620"/></g>
  <g class="f-label f-small"><text x="624" y="74" text-anchor="end">ceiling</text></g>
  <g class="f-stroke">
    <path d="M70 150 C180 130 260 118 360 110 C460 103 540 98 610 96"/>
    <path d="M70 162 C170 140 250 108 360 82 C450 64 540 52 610 46" class="f-accent-stroke"/>
    <path d="M70 170 C160 166 250 158 360 148 C460 139 540 132 610 128"/>
  </g>
  <g class="f-label f-small">
    <text x="612" y="112" text-anchor="end">self-consistency</text>
    <text x="612" y="40" text-anchor="end" class="f-accent-fill">verifier-guided best-of-N</text>
    <text x="612" y="148" text-anchor="end">single chain (effort)</text>
  </g>
</svg>""",
    },
}
