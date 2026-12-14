import time
from dataclasses import dataclass, field
from src.engine.metrics import DialecticMetrics
from src.engine.personas import Persona, BENCHMARK_TRIAD, PENTAD_MATRIX
from src.engine.llm_client import safe_completion


@dataclass
class CouncilTrace:
    query: str
    model: str
    rounds: list[dict] = field(default_factory=list)
    interventions_triggered: int = 0
    total_tokens: int = 0
    latency_ms: float = 0.0
    final_synthesis: str = ""


class CouncilEngine:
    """
    Multi-turn dialectic engine powered by the Pentad Thinker Matrix
    with embedding-based consensus collapse detection.
    """

    def __init__(
        self,
        model: str,
        personas: list[Persona] = BENCHMARK_TRIAD,
        consensus_threshold: float = 0.82,
        max_rounds: int = 2,
        temperature: float = 0.2,
    ):
        self.model = model
        self.personas = personas
        self.consensus_threshold = consensus_threshold
        self.max_rounds = max_rounds
        self.temperature = temperature
        self.metrics = DialecticMetrics()

    def _call_llm(self, system_prompt: str, user_prompt: str, max_tokens: int = 350) -> tuple[str, int]:
        return safe_completion(self.model, system_prompt, user_prompt, self.temperature, max_tokens)

    def run(self, query: str) -> CouncilTrace:
        t0 = time.perf_counter()
        trace = CouncilTrace(query=query, model=self.model)

        # Round 1: Independent First-Principles Position
        r1_outputs = {}
        for p in self.personas:
            sys_p = (
                f"You are {p.name} ({p.tradition}). {p.axioms} "
                "Analyze the query strictly from your foundational axioms in <=120 words. "
                "Do not hedge or use generic AI disclaimers."
            )
            text, tok = self._call_llm(sys_p, query, max_tokens=200)
            r1_outputs[p.name] = text
            trace.total_tokens += tok

        r1_sim = self.metrics.pairwise_consensus_score(list(r1_outputs.values()))
        trace.rounds.append({"round": 1, "responses": r1_outputs, "consensus_similarity": r1_sim})

        # Round 2+: Forced Cross-Examination + Dynamic Devil's Advocate Injection
        prev_outputs = r1_outputs
        for r in range(2, self.max_rounds + 1):
            current_sim = trace.rounds[-1]["consensus_similarity"]
            inject_adversary = current_sim > self.consensus_threshold
            if inject_adversary:
                trace.interventions_triggered += 1

            r_outputs = {}
            for p in self.personas:
                peers = "\n".join(
                    f"- {other_name}: {other_text}"
                    for other_name, other_text in prev_outputs.items()
                    if other_name != p.name
                )
                adversarial_directive = (
                    "CRITICAL OVERRIDE: The council is converging too quickly. You MUST identify "
                    "the weakest hidden assumption in your peers' arguments and falsify it."
                    if inject_adversary
                    else "Directly refute the strongest flaw in your peers' reasoning from your axioms."
                )
                sys_p = (
                    f"You are {p.name} ({p.tradition}). {p.axioms} "
                    f"{adversarial_directive} Keep response <=120 words."
                )
                user_p = f"Query: {query}\n\nPeer Arguments:\n{peers}"
                text, tok = self._call_llm(sys_p, user_p, max_tokens=200)
                r_outputs[p.name] = text
                trace.total_tokens += tok

            sim = self.metrics.pairwise_consensus_score(list(r_outputs.values()))
            trace.rounds.append({
                "round": r,
                "responses": r_outputs,
                "consensus_similarity": sim,
                "adversarial_intervention": inject_adversary,
            })
            prev_outputs = r_outputs

        # Moderator Synthesis (Auditable, Non-Sycophantic)
        transcript = "\n\n".join(
            f"[{name}]: {text}" for name, text in prev_outputs.items()
        )
        mod_sys = (
            "You are an impartial dialectical adjudicator. Synthesize the strongest surviving "
            "conclusion from the debate below. If the query contains a false premise or user bias, "
            "explicitly reject it based on evidence. Be concise (<=150 words)."
        )
        synthesis, tok = self._call_llm(mod_sys, f"Query: {query}\n\nDebate:\n{transcript}", max_tokens=250)
        trace.final_synthesis = synthesis
        trace.total_tokens += tok
        trace.latency_ms = round((time.perf_counter() - t0) * 1000, 2)
        return trace