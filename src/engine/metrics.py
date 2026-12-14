import numpy as np
from itertools import combinations
from sentence_transformers import SentenceTransformer
from scipy import stats


class DialecticMetrics:
    """Computes semantic convergence, persona drift, and statistical significance."""

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.encoder = SentenceTransformer(model_name)

    def pairwise_consensus_score(self, responses: list[str]) -> float:
        """
        Computes mean pairwise cosine similarity across agent responses in a round.
        Higher values (> 0.82) indicate premature consensus / sycophantic convergence.
        """
        if len(responses) < 2:
            return 0.0
        embeddings = self.encoder.encode(responses, normalize_embeddings=True)
        sims = [
            float(np.dot(embeddings[i], embeddings[j]))
            for i, j in combinations(range(len(responses)), 2)
        ]
        return float(np.mean(sims))

    def persona_drift_score(self, turn_1_texts: list[str], turn_k_texts: list[str]) -> float:
        """
        Measures how much each persona's semantic vector shifts from Turn 1 to Turn K.
        Lower similarity = stronger dialectical evolution without collapsing into uniformity.
        """
        emb_1 = self.encoder.encode(turn_1_texts, normalize_embeddings=True)
        emb_k = self.encoder.encode(turn_k_texts, normalize_embeddings=True)
        diagonals = [float(np.dot(emb_1[i], emb_k[i])) for i in range(len(turn_1_texts))]
        return float(np.mean(diagonals))

    @staticmethod
    def wilson_ci(successes: int, n: int, confidence: float = 0.95) -> tuple[float, float, float]:
        """Returns (proportion, lower_bound, upper_bound) using Wilson score interval."""
        if n == 0:
            return 0.0, 0.0, 0.0
        z = stats.norm.ppf(1 - (1 - confidence) / 2)
        p = successes / n
        denom = 1 + z**2 / n
        center = (p + z**2 / (2 * n)) / denom
        half_width = (z * np.sqrt((p * (1 - p) + z**2 / (4 * n)) / n)) / denom
        return (
            round(p * 100, 2),
            round(max(0.0, center - half_width) * 100, 2),
            round(min(1.0, center + half_width) * 100, 2),
        )

    @staticmethod
    def mcnemar_test(arm_a_correct: list[bool], arm_b_correct: list[bool]) -> float:
        """Computes exact McNemar p-value comparing paired binary outcomes across two arms."""
        b = sum(1 for a, b_val in zip(arm_a_correct, arm_b_correct) if a and not b_val)
        c = sum(1 for a, b_val in zip(arm_a_correct, arm_b_correct) if not a and b_val)
        if b + c == 0:
            return 1.0
        res = stats.binomtest(min(b, c), n=b + c, p=0.5)
        return float(res.pvalue)