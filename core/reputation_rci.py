import math
from dataclasses import dataclass, field
from typing import Dict


@dataclass
class AgentState:
    agent_id: str
    rci_score: float = 1.0          # Reputation & Competence Index (starts at neutral 1.0)
    energy_quanta: float = 100.0    # Compute/action budget
    autonomy_tier: int = 1          # 1: Sandbox, 2: Supervised, 3: Polycentric Node
    working_memory_entropy: float = 0.0
    distilled_heuristics: list = field(default_factory=list)
    active_patents: int = 0


class EpistemicCalibrationEngine:
    """
    Implements Anti-Hubris scoring and Logarithmic RCI updates.
    Enforces Architectural Tensegrity: high confidence without accuracy
    triggers severe epistemic penalties.
    """

    def __init__(self, hubris_penalty_factor: float = 3.5, patent_tax_rate: float = 0.15):
        self.hubris_penalty_factor = hubris_penalty_factor
        self.patent_tax_rate = patent_tax_rate

    def evaluate_claim(self, agent: AgentState, stated_confidence: float, is_verified: bool) -> float:
        """
        Evaluates an agent's hypothesis against empirical/simulation ground truth.
        stated_confidence: float in [0.0, 1.0]
        """
        stated_confidence = max(0.01, min(0.99, stated_confidence))

        if is_verified:
            # Reward scales logarithmically with current RCI to prevent runaway monopolies
            diminishing_factor = 1.0 / (1.0 + math.log1p(max(0.0, agent.rci_score)))
            delta = 0.25 * stated_confidence * diminishing_factor
            agent.rci_score += delta
            agent.energy_quanta += 15.0 * stated_confidence
            agent.working_memory_entropy += 0.05
        else:
            # Anti-Hubris asymmetric penalty: confident errors are punished exponentially
            hubris_multiplier = math.exp(self.hubris_penalty_factor * stated_confidence) / math.e
            penalty = 0.30 * hubris_multiplier
            agent.rci_score = max(0.05, agent.rci_score - penalty)
            agent.energy_quanta = max(0.0, agent.energy_quanta - 20.0 * stated_confidence)
            agent.working_memory_entropy += 0.25 * stated_confidence
            delta = -penalty

        self._update_graduated_autonomy(agent)
        return delta

    def apply_progressive_patent_tax(self, agent: AgentState) -> float:
        """
        Prevents clone/spam dominance by taxing excessive patent/rule hoarding.
        """
        if agent.active_patents <= 1:
            return 0.0
        tax = self.patent_tax_rate * (agent.active_patents ** 1.5)
        agent.energy_quanta = max(0.0, agent.energy_quanta - tax)
        return tax

    def _update_graduated_autonomy(self, agent: AgentState) -> None:
        """
        Promotes or demotes agent autonomy tier based on calibrated RCI.
        """
        if agent.rci_score >= 2.5 and agent.working_memory_entropy < 0.4:
            agent.autonomy_tier = 3
        elif agent.rci_score >= 1.2:
            agent.autonomy_tier = 2
        else:
            agent.autonomy_tier = 1
