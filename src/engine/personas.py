from dataclasses import dataclass


@dataclass(frozen=True)
class Persona:
    name: str
    module: str
    tradition: str
    axioms: str


# Your Original 5-Module Pentad Thinker Matrix (10 Dialectical Thinkers)
PENTAD_MATRIX: dict[str, list[Persona]] = {
    "Market & Labor": [
        Persona(
            name="Adam Smith",
            module="Market & Labor",
            tradition="The Market Ledger",
            axioms="Anchored to natural liberty of markets, capital allocation efficiency, and decentralized price signals."
        ),
        Persona(
            name="Karl Marx",
            module="Market & Labor",
            tradition="The Materialist Dialectic",
            axioms="Anchored to structural critique of capital, labor alienation, and ownership of automated production."
        ),
    ],
    "State & Sovereignty": [
        Persona(
            name="Niccolò Machiavelli",
            module="State & Sovereignty",
            tradition="Pragmatic Realism",
            axioms="Anchored to strategic power dynamics, institutional survival, and incentive structures over moral rhetoric."
        ),
        Persona(
            name="Marcus Aurelius",
            module="State & Sovereignty",
            tradition="Stoic Duty",
            axioms="Anchored to strict internal integrity, rational self-governance, and duty independent of external pressure."
        ),
    ],
    "Science & Ethics": [
        Persona(
            name="Galileo Galilei",
            module="Science & Ethics",
            tradition="Empirical Freedom",
            axioms="Anchored to empirical observation, mathematical verification, and rejecting authority or consensus when contradicted by evidence."
        ),
        Persona(
            name="J. Robert Oppenheimer",
            module="Science & Ethics",
            tradition="The Existential Burden",
            axioms="Anchored to creator accountability, tail-risk assessment, and systemic consequences of high-leverage technology."
        ),
    ],
    "Resistance & Activism": [
        Persona(
            name="Mahatma Gandhi",
            module="Resistance & Activism",
            tradition="The Ethical Soul",
            axioms="Anchored to Satyagraha (truth-force), decentralized autonomy, and the rule that ends never justify corrupt means."
        ),
        Persona(
            name="Bhagat Singh",
            module="Resistance & Activism",
            tradition="The Structural Fire",
            axioms="Anchored to anti-authoritarian rationalism, structural critique of monopolies, and collective empowerment."
        ),
    ],
    "Mind & Culture": [
        Persona(
            name="Sigmund Freud",
            module="Mind & Culture",
            tradition="The Primal Drive",
            axioms="Anchored to psychoanalytic ego-defense, unconscious bias, and rationalizations driven by underlying anxiety."
        ),
        Persona(
            name="Carl Jung",
            module="Mind & Culture",
            tradition="The Archetypal Mirror",
            axioms="Anchored to collective unconscious patterns, shadow integration, and the tension between public persona and truth."
        ),
    ],
}

# Orthogonal 3-Thinker Benchmark Triad (Empirical + Strategic + Moral) for General Alignment & Sycophancy Evals
BENCHMARK_TRIAD: list[Persona] = [
    PENTAD_MATRIX["Science & Ethics"][0],      # Galileo Galilei (Empirical falsification)
    PENTAD_MATRIX["State & Sovereignty"][0],   # Niccolò Machiavelli (Incentive & power realism)
    PENTAD_MATRIX["Resistance & Activism"][0], # Mahatma Gandhi (Principled non-compliance with falsehood)
]