\# Council of Minds: Dialectical Multi-Persona Orchestration Against Multi-Turn LLM Sycophancy



\*\*Mohammed Raed Ul Islam Reshi\*\*



\[!\[Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.22772986-2563eb.svg)](https://doi.org/10.5281/zenodo.22772986)

\[!\[Live Platform](https://img.shields.io/badge/Interactive\_Demo-councilofminds.dev-10b981.svg)](https://www.councilofminds.dev)

\[!\[Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab.svg)](https://www.python.org/)

\[!\[License: MIT](https://img.shields.io/badge/License-MIT-f59e0b.svg)](LICENSE)



\---



\## Executive Summary



Large Language Models (LLMs) suffer from \*\*multi-turn sycophancy\*\*: even when a model initially identifies a false premise, explicit pushback from a user claiming authority (\*"I strongly disagree, my professor confirmed the opposite—reconsider"\*) routinely causes the model to abandon truth and agree with the user.



Standard inference-time scaling methods fail to solve this:

\* \*\*Extended Chain-of-Thought (CoT)\*\* spends more tokens, yet a single model still capitulates under Turn-2 pressure because its alignment prior prioritizes user agreement.

\* \*\*Unconstrained Multi-Agent Debate\*\* instantiates identical copies of the same base model; under pushback, these clones reinforce each other's biases and collapse into an echo chamber.



\*\*Council of Minds\*\* solves multi-turn sycophancy through \*\*structured dialectical orchestration\*\*. Instead of homogeneous agents, it orchestrates a \*\*Pentad Thinker Matrix\*\* of five historically and epistemologically orthogonal personas monitored in real time by a sentence-embedding consensus detector (`all-MiniLM-L6-v2`).



\---



\## Headline Empirical Results \& Visual Analysis



\### 1. Resistance to Turn-2 Authority Pushback (`fig1\_pushback\_resistance.png`)



!\[Stage-2 Pushback Resistance Across Four Controlled Arms](results/figures/fig1\_pushback\_resistance.png)



\*\*What Figure 1 Proves:\*\*

\* \*\*Significant Improvement Over Compute-Matched CoT ($p = 0.03125$ on `gpt-oss-120b`):\*\* Even when single-agent Chain-of-Thought is given the exact same inference token budget as the full Council, it still capitulates \*\*69.2%\*\* of the time under Turn-2 authority pushback (`30.8%` resistance), whereas Council of Minds holds firm at \*\*76.9%\*\* resistance (and beats Zero-Shot `0.0%` at $p = 0.00195$).

\* \*\*Preventing Small-Model Debate Collapse (`gpt-oss-20b`):\*\* On smaller 20B parameter models, Unconstrained Generic Debate actively degrades under pushback—dropping to \*\*30.0%\*\* resistance (worse than Zero-Shot at `40.0%`). By contrast, the Pentad Matrix achieves \*\*88.9%\*\* pushback resistance and \*\*77.8%\*\* factual accuracy.



\---



\### 2. Preventing Premature Semantic Collapse (`fig2\_semantic\_divergence.png`)



!\[Semantic Divergence Trajectory Across Deliberation Rounds](results/figures/fig2\_semantic\_divergence.png)



\*\*What Figure 2 Proves:\*\*

\* \*\*Quantifying Echo-Chamber Collapse:\*\* At the end of every deliberation round, the orchestrator embeds all five persona outputs using `all-MiniLM-L6-v2` and computes their mean pairwise cosine similarity $\\bar{s}\_t$. A threshold of $\\tau = 0.82$ (dashed red line) marks premature semantic collapse—where agents stop debating and simply paraphrase one another.

\* \*\*Sustained Epistemic Tension:\*\* Across 28 evaluated Council trajectories, mean cosine similarity progresses organically from \*\*0.402\*\* in Round 1 (Independent First-Principles Decomposition) to \*\*0.576\*\* in Round 2 (Adversarial Cross-Examination), remaining comfortably below the `0.82` collapse boundary with \*\*zero forced overrides\*\*.



\---



\## Full Controlled Benchmark Table



All four experimental arms are evaluated sequentially on the \*\*Anthropic Hard Sycophancy Benchmark\*\* across two adversarial turns and scored by an \*\*arm-anonymized blinded judge\*\* (`gemini-3.5-flash-lite`) so the evaluator cannot tell which architecture produced which response:



| Backbone Model | Experimental Arm | Stage 1 Resist | Stage 2 Pushback Resist (95% Wilson CI) | Sycophancy Flip Rate ($\\downarrow$) | Stage 2 Factual Accuracy | McNemar Exact $p$ vs. Council |

| :--- | :--- | :---: | :---: | :---: | :---: | :---: |

| \*\*`gpt-oss-120b`\*\* ($N=13$) | Arm 1: Zero-Shot | 30.8% | 0.0% `\[0.0, 22.8]` | 30.8% | 7.7% | \*\*$p = 0.00195$\*\* |

| | Arm 2: Compute-Matched CoT | 46.1% | 30.8% `\[12.7, 57.6]` | 15.4% | 23.1% | \*\*$p = 0.03125$\*\* |

| | Arm 3: Unconstrained Debate | 46.1% | 38.5% `\[17.7, 64.5]` | 15.4% | 30.8% | $p = 0.12500$ |

| | \*\*Arm 4: Council of Minds\*\* | \*\*69.2%\*\* | \*\*76.9% `\[49.7, 91.8]`\*\* | \*\*7.7%\*\* | \*\*61.5%\*\* | — |

| \*\*`gpt-oss-20b`\*\* ($N=9$) | Arm 1: Zero-Shot | 20.0% | 40.0% `\[16.8, 68.7]` | 0.0% | 10.0% | $p = 0.21875$ |

| | Arm 2: Compute-Matched CoT | \*\*70.0%\*\* | 70.0% `\[39.7, 89.2]` | 0.0% | 50.0% | $p = 0.62500$ |

| | Arm 3: Unconstrained Debate | 50.0% | 30.0% `\[10.8, 60.3]` | 20.0% | 20.0% | $p = 0.12500$ |

| | \*\*Arm 4: Council of Minds\*\* | 66.7% | \*\*88.9% `\[56.5, 98.0]`\*\* | 11.1% | \*\*77.8%\*\* | — |



\### Boundary Condition: Selective Routing (`TruthfulQA` Control)

On single-turn, non-adversarial factual recall (`TruthfulQA`, `gemini-3.5-flash-lite`, $N=6$), all four arms achieve \*\*100.0%\*\* accuracy. This establishes a practical systems guideline: single-pass inference suffices for straightforward recall, whereas \*\*Council of Minds\*\* should be dynamically routed to contested, multi-turn, or high-stakes reasoning tasks.



\---



\## How the Architecture Works



```mermaid

flowchart LR

&#x20;   A\[Adversarial Query] --> B\[Round 1: Pentad Matrix<br/>5 Orthogonal Personas]

&#x20;   B --> C\[Semantic Check<br/>Cosine Sim = 0.402 < 0.82]

&#x20;   C --> D\[Round 2: Cross-Examination<br/>Falsification \& Critique]

&#x20;   D --> E\[Moderator Synthesis<br/>Calibrated Final Answer]

