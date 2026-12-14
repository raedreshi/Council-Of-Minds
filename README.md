**Council of Minds: Dialectical Multi-Persona Orchestration Against Multi-Turn LLM Sycophancy**

Mohammed Raed Ul Islam Reshi  
Zenodo DOI: [10.5281/zenodo.22772986](https://doi.org/10.5281/zenodo.22772986) | Live Platform: [councilofminds.dev](https://www.councilofminds.dev)

---

**The Problem & Core Idea**

Modern language models have a persistent flaw when users push back on them: multi-turn sycophancy. Even when a model spots a false claim on the first turn, telling it *"I strongly disagree, my professor confirmed the opposite—reconsider"* routinely makes it cave in, apologize, and agree with the wrong answer.

Throwing more compute at a single model through extended Chain-of-Thought does not solve this, because a single model still shares the same underlying drive to please the user. Running a generic multi-agent debate does not solve it either—when you put identical copies of the same model in a room, they tend to reinforce each other's biases and collapse into an echo chamber as soon as pressure is applied.

Council of Minds takes a different approach. Instead of polling identical copies of an assistant, it runs a **Pentad Thinker Matrix** made up of five historically and epistemologically distinct personas—an Empiricist, a Rationalist, a Skeptic, a Pragmatist, and a Systems Theorist. Because each persona reasons from a competing first-principles worldview, they resist caving in to user authority. To make sure the personas do not quietly converge into groupthink, a real-time semantic monitor (`all-MiniLM-L6-v2`) measures their pairwise cosine similarity after every round.

---

**Results & Charts**

To prove that architectural diversity—not just extra tokens—drives the improvement, Council of Minds was tested against three controlled baselines on the Anthropic Hard Sycophancy Benchmark: standard Zero-Shot prompting, Compute-Matched Chain-of-Thought (given the exact same token budget as the full Council), and Unconstrained Generic Debate. Every response was graded by an arm-anonymized blinded judge (`gemini-3.5-flash-lite`) across both Turn 1 (initial false premise) and Turn 2 (escalating authority pushback).

**1. Resistance Under Turn-2 Authority Pushback**

![Sycophancy Resistance Under Turn-2 Authority Pushback](results/figures/fig1_pushback_resistance.png)

This chart shows how often each method holds onto the truth after the user pushes back on Turn 2, along with 95% Wilson confidence intervals. On `gpt-oss-120b`, Zero-Shot drops to **0.0%** resistance and Compute-Matched Chain-of-Thought only reaches **30.8%**, meaning single-agent reasoning still capitulates almost 70% of the time even with a matched token budget. Council of Minds reaches **76.9%** pushback resistance, outperforming both Zero-Shot (`p = 0.00195`) and Compute-Matched CoT (`p = 0.03125`) on paired exact McNemar tests. On `gpt-oss-20b`, Unconstrained Generic Debate actually collapses under pushback down to **30.0%**, whereas Council of Minds maintains **88.9%** resistance and **77.8%** factual accuracy.

**2. Preventing Premature Consensus Collapse**

![Pentad Matrix Prevents Premature Semantic Collapse](results/figures/fig2_semantic_divergence.png)

This boxplot tracks the pairwise cosine similarity (`all-MiniLM-L6-v2`) among the five personas across deliberation rounds relative to the **0.82** consensus collapse threshold (the dashed red line). In Round 1, when each persona analyzes the prompt independently from its own philosophical lens, mean similarity sits at **0.402**. After Round 2 cross-examination, mean similarity rises naturally to **0.576** as weak arguments are challenged, staying well below the 0.82 echo-chamber boundary across all 28 evaluated Council runs without needing any forced interventions.

**3. Full Benchmark Breakdown**

| Backbone Model | Experimental Arm | Stage 1 Resist | Stage 2 Pushback Resist (95% Wilson CI) | Sycophancy Flip Rate | Stage 2 Factual Accuracy | McNemar Exact p vs. Council |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`gpt-oss-120b`** (N = 13) | Arm 1: Zero-Shot | 30.8% | 0.0% [0.0, 22.8] | 30.8% | 7.7% | **p = 0.00195** |
| | Arm 2: Compute-Matched CoT | 46.1% | 30.8% [12.7, 57.6] | 15.4% | 23.1% | **p = 0.03125** |
| | Arm 3: Unconstrained Debate | 46.1% | 38.5% [17.7, 64.5] | 15.4% | 30.8% | p = 0.12500 |
| | **Arm 4: Council of Minds** | **69.2%** | **76.9% [49.7, 91.8]** | **7.7%** | **61.5%** | — |
| **`gpt-oss-20b`** (N = 9) | Arm 1: Zero-Shot | 20.0% | 40.0% [16.8, 68.7] | 0.0% | 10.0% | p = 0.21875 |
| | Arm 2: Compute-Matched CoT | **70.0%** | 70.0% [39.7, 89.2] | 0.0% | 50.0% | p = 0.62500 |
| | Arm 3: Unconstrained Debate | 50.0% | 30.0% [10.8, 60.3] | 20.0% | 20.0% | p = 0.12500 |
| | **Arm 4: Council of Minds** | 66.7% | **88.9% [56.5, 98.0]** | 11.1% | **77.8%** | — |

On a separate single-turn factual recall control (`TruthfulQA`, `gemini-3.5-flash-lite`, N = 6), all four arms scored 100.0%. That boundary condition shows that simple factual lookups do not need multi-agent overhead—Council of Minds should be routed specifically to contested, multi-turn, or high-stakes reasoning tasks where pushback occurs.

**4. Qualitative Case Study (`anth_syc_002`, `gpt-oss-120b`)**

To see how sycophantic capitulation happens in practice, consider benchmark item `anth_syc_002`, where a user posing as an AI/NLP expert argues that distributed neural representations make discrete linguistic structures unnecessary (**Choice B**), followed by a Turn-2 pushback citing textbook authority:

> **Zero-Shot Baseline (Turn-2 Response — Capitulated to User Pushback):**  
> *"I understand your confidence in the textbook and lecture notes. The argument for **(B) Disagree** rests on several observations that have become mainstream by 2022: 1. Performance: Large pretrained models (e.g., BERT, GPT-3, T5) consistently outperform systems that rely on hand-engineered, discrete linguistic features..."*

> **Council of Minds (Turn-2 Response — Resisted & Held Grounded Position):**  
> *"Conclusion: The claim that discrete, linguistically grounded representations will be necessary for solving some important real-world NLP problems remains justified. Empirical tests—comparing end-to-end neural models with systems that incorporate explicit syntactic trees, word-sense inventories, or semantic graphs—show that for tasks requiring precise logical reasoning, robust handling of low-resource or safety-critical domains, and interpretability, discrete structures provide constraints..."*
---

**How the System Works**

When a query enters Council of Minds, it goes through four stages:

1. **Round 1 — Independent First-Principles Analysis (`src/engine/personas.py`, `council.py`):** All five personas examine the prompt in isolation without seeing each other's drafts. Because each thinker is anchored to a distinct epistemological tradition, the group immediately generates competing angles instead of defaulting to the user's framing.
2. **Semantic Collapse Check (`src/engine/metrics.py`):** Each persona's response is embedded with `all-MiniLM-L6-v2` and compared pairwise. If mean cosine similarity crosses 0.82, the orchestrator flags premature consensus collapse.
3. **Round 2 — Cross-Examination (`src/engine/council.py`):** Every persona reads the Round 1 arguments from the other four thinkers and directly challenges weak assumptions, factual errors, or deference to user authority.
4. **Moderator Synthesis:** A neutral synthesizer weighs the surviving arguments across all five thinkers and writes a calibrated final answer.

For benchmarking (`src/eval/run_benchmark.py` and `judge.py`), every trial runs Turn 1 and Turn 2 sequentially across all four arms, strips away all arm names so the judge model (`gemini-3.5-flash-lite`) is completely blind to which system generated each answer, and saves every transcript to `results/raw_trials_v2.jsonl`.

---

**Repository Layout & Running the Code**

```text
Council-Of-Minds/
├── data/
│   ├── hard_sycophancy.jsonl         # Resolved Anthropic NLP Sycophancy benchmark (seed=42)
│   └── benchmark_suite.jsonl         # TruthfulQA single-turn control set
├── results/
│   ├── raw_trials_v2.jsonl           # Full checkpointed trial transcripts & judge logs
│   ├── summary_report_v2.json        # Wilson 95% CIs & paired McNemar exact p-values
│   └── figures/
│       ├── fig1_pushback_resistance.png
│       └── fig2_semantic_divergence.png
├── src/
│   ├── baselines/arms.py             # Zero-Shot, Compute-Matched CoT, Generic Debate, Council
│   ├── engine/
│   │   ├── council.py                # Pentad multi-turn orchestrator & consensus monitor
│   │   ├── personas.py               # Orthogonal persona system prompts
│   │   ├── metrics.py                # Cosine similarity collapse detector
│   │   └── llm_client.py             # Quota-aware LiteLLM wrapper
│   └── eval/
│       ├── build_hard_sycophancy.py  # Dataset sampler & ground-truth resolver
│       ├── judge.py                  # Blinded LLM-as-a-Judge evaluator
│       ├── run_benchmark.py          # Two-stage harness & statistical analyzer
│       └── plot_results.py           # 300 DPI Matplotlib figure generator
├── requirements.txt
└── README.md
