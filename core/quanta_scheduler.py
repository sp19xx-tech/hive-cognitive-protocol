from typing import List, Dict
from .reputation_rci import AgentState


class QuantaWaveScheduler:
    """
    Deterministic-wave resource allocator and Cognitive Sleep orchestrator.
    Maintains system homeostasis by converting high-entropy context into
    distilled heuristics during offline sleep cycles.
    """

    def __init__(self, entropy_sleep_threshold: float = 0.65, wave_energy_pool: float = 120.0):
        self.entropy_sleep_threshold = entropy_sleep_threshold
        self.wave_energy_pool = wave_energy_pool
        self.wave_tick = 0

    def step_wave(self, agents: List[AgentState]) -> Dict[str, str]:
        """
        Executes one deterministic wave cycle across the polycentric swarm.
        """
        self.wave_tick += 1
        events = {}

        total_rci = sum(a.rci_score for a in agents) or 1.0

        for agent in agents:
            # 1. Check if agent requires Cognitive Sleep due to context entropy
            if agent.working_memory_entropy >= self.entropy_sleep_threshold:
                self._trigger_cognitive_sleep(agent)
                events[agent.agent_id] = "COGNITIVE_SLEEP (Distilled & Purged)"
                continue

            # 2. Allocate energy quanta proportional to calibrated RCI
            share = (agent.rci_score / total_rci) * self.wave_energy_pool
            agent.energy_quanta += share
            events[agent.agent_id] = f"ACTIVE_WAVE (+{share:.1f} quanta, Tier {agent.autonomy_tier})"

        return events

    def _trigger_cognitive_sleep(self, agent: AgentState) -> None:
        """
        Purges noisy working memory and distills a verified heuristic if RCI is healthy.
        """
        if agent.rci_score >= 1.0:
            heuristic = f"Heuristic_W{self.wave_tick}_RCI{agent.rci_score:.2f}"
            agent.distilled_heuristics.append(heuristic)

        # Reset entropy and restore baseline metabolic energy
        agent.working_memory_entropy = 0.05
        agent.energy_quanta += 25.0
