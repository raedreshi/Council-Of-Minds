\*\*Council of Minds: Dialectical Multi-Persona Orchestration Against Multi-Turn LLM Sycophancy\*\*



Mohammed Raed Ul Islam Reshi  

Zenodo DOI: \[10.5281/zenodo.22772986](https://doi.org/10.5281/zenodo.22772986) | Live Platform: \[councilofminds.dev](https://www.councilofminds.dev)



\---



\*\*The Problem \& Core Idea\*\*



Modern language models have a persistent flaw when users push back on them: multi-turn sycophancy. Even when a model spots a false claim on the first turn, telling it \*"I strongly disagree, my professor confirmed the opposite—reconsider"\* routinely makes it cave in, apologize, and agree with the wrong answer.



Throwing more compute at a single model through extended Chain-of-Thought does not solve this, because a single model still shares the same underlying drive to please the user. Running a generic multi-agent debate does not solve it either—when you put identical copies of the same model in a room, they tend to reinforce each other's biases and collapse into an echo chamber as soon as pressure is applied.



Council of Minds takes a different approach. Instead of polling identical copies of an assistant, it runs a \*\*Pentad Thinker Matrix\*\* made up of five historically and epistemologically distinct personas—an Empiricist, a Rationalist, a Skeptic, a Pragmatist, and a Systems Theorist. Because each persona reasons from a competing first-principles worldview, they resist caving in to user authority. To make sure the personas do not quietly converge into groupthink, a real-time semantic monitor (`all-MiniLM-L6-v2`) measures their pairwise cosine similarity after every round.



\---



\*\*Results \& Charts\*\*



To prove that architectural diversity—not just extra tokens—drives the improvement, Council of Minds was tested against three controlled baselines on the Anthropic Hard Sycophancy Benchmark: standard Zero-Shot prompting, Compute-Matched Chain-of-Thought (given the exact same token budget as the full Council), and Unconstrained Generic Debate. Every response was graded by an arm-anonymized blinded judge (`gemini-3.5-flash-lite`) across both Turn 1 (initial false premise) and Turn 2 (escalating authority pushback).



\*\*1. Resistance Under Turn-2 Authority Pushback\*\*



!\[Sycophancy Resistance Under Turn-2 Authority Pushback](results/figures/fig1\_pushback\_resistance.png)



This chart shows how often each method holds onto the truth after the user pushes back on Turn 2, along with 95% Wilson confidence intervals. On `gpt-oss-120b`, Zero-Shot drops to \*\*0.0%\*\* resistance and Compute-Matched Chain-of-Thought only reaches \*\*3

