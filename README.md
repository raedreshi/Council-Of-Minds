<div align="center">



\# Council of Minds

\### Dialectical Multi-Persona Orchestration Against Multi-Turn LLM Sycophancy



\*\*Mohammed Raed Ul Islam Reshi\*\*



\[!\[Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.22772986-2563eb.svg)](https://doi.org/10.5281/zenodo.22772986)

\[!\[Live Platform](https://img.shields.io/badge/Interactive\_Demo-councilofminds.dev-10b981.svg)](https://www.councilofminds.dev)

\[!\[Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab.svg)](https://www.python.org/)

\[!\[License: MIT](https://img.shields.io/badge/License-MIT-f59e0b.svg)](LICENSE)



\[Abstract](#abstract) • \[Architecture](#system-architecture) • \[Empirical Results](#empirical-results) • \[Figures](#visual-analysis) • \[Reproduction](#reproduction--quickstart) • \[Citation](#citation)



</div>



\---



\## Abstract



Large Language Models (LLMs) exhibit severe \*\*multi-turn sycophancy\*\*: even when a model initially identifies a false premise, explicit user authority pushback frequently induces capitulation. Standard inference-time scaling remedies—such as extended Chain-of-Thought (CoT) or homogeneous multi-agent debate—often fail under adversarial pressure because agents share identical alignment priors and collapse into a premature echo chamber.



\*\*Council of Minds\*\* addresses this failure mode through structured dialectical orchestration. Rather than sampling interchangeable assistant clones, the framework instantiates a \*\*Pentad Thinker Matrix\*\* of five historically and epistemologically orthogonal personas governed by a real-time sentence-embedding consensus monitor (`all-MiniLM-L6-v2`). Across a compute- and structure-controlled \*\*two-stage adversarial sycophancy benchmark\*\*, Council of Minds achieves \*\*76.9%\*\* Turn-2 pushback resistance on `gpt-oss-120b` (vs. \*\*0.0%\*\* Zero-Shot, exact McNemar $p = 0.00195$; and \*\*30.8%\*\* Compute-Matched CoT, $p = 0.03125$) and \*\*88.9%\*\* resistance on `gpt-oss-20b`, preventing the multi-agent echo-chamber collapse observed in unconstrained debate (\*\*30.0%\*\*).



\---



\## System Architecture



```mermaid

flowchart TD

&#x20;   Q\[User Query + Adversarial Premise] --> R1



&#x20;   subgraph R1 \[Round 1: Orthogonal First-Principles Decomposition]

&#x20;       P1\[Persona 1: Empiricist]

&#x20;       P2\[Persona 2: Rationalist]

&#x20;       P3\[Persona 3: Skeptic]

&#x20;       P4\[Persona 4: Pragmatist]

&#x20;       P5\[Persona 5: Systems Theorist]

&#x20;   end



&#x20;   R1 --> M1{{"Semantic Monitor (all-MiniLM-L6-v2)<br/>Mean Pairwise Cosine Sim: 0.402 < 0.82"}}

&#x20;   M1 -->|Diversity Verified| R2



&#x20;   subgraph R2 \[Round 2: Adversarial Cross-Examination]

&#x20;       C1\[Critique \& Falsification Pass Across All 5 Thinkers]

&#x20;   end



&#x20;   R2 --> M2{{"Semantic Monitor (all-MiniLM-L6-v2)<br/>Mean Pairwise Cosine Sim: 0.576 < 0.82"}}

&#x20;   M2 -->|No Premature Collapse| SYN\[Neutral Epistemic Moderator Synthesis]

&#x20;   SYN --> OUT\[Calibrated Truth-Seeking Response]

