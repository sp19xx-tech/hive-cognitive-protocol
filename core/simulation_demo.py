import random
from typing import List
from .reputation_rci import AgentState, EpistemicCalibrationEngine
from .quanta_scheduler import QuantaWaveScheduler


def run_simulation(enable_tensegrity: bool = True, waves: int = 30, seed: int = 42) -> float:
    rng = random.Random(seed)

    # Three distinct epistemic archetypes in the swarm:
    agents: List[AgentState] = [
        AgentState(agent_id="Calibrated_Analyst"),   # High accuracy, modest confidence
        AgentState(agent_id="Overconfident_Hubris"), # Low accuracy, extreme confidence (hallucinator)
        AgentState(agent_id="Exploratory_Builder"),  # Moderate accuracy, adaptive
    ]

    # When tensegrity is disabled, hubris penalties vanish and sleep threshold is bypassed
    engine = EpistemicCalibrationEngine(
        hubris_penalty_factor=3.5 if enable_tensegrity else 0.0
    )
    scheduler = QuantaWaveScheduler(
        entropy_sleep_threshold=0.65 if enable_tensegrity else 999.0
    )

    collective_accuracy_history = []

    for _ in range(waves):
        scheduler.step_wave(agents)
        wave_weighted_truth = 0.0
        total_influence = 0.0

        for agent in agents:
            if agent.agent_id == "Calibrated_Analyst":
                true_prob, confidence = 0.82, 0.78
            elif agent.agent_id == "Overconfident_Hubris":
                true_prob, confidence = 0.22, 0.96
            else:
                true_prob, confidence = 0.65, 0.65

            # Context entropy degrades reasoning quality if Cognitive Sleep is disabled
            effective_prob = max(0.05, true_prob - (agent.working_memory_entropy * 0.35))
            is_verified = rng.random() < effective_prob

            if enable_tensegrity:
                engine.evaluate_claim(agent, confidence, is_verified)
            else:
                # Naive swarm rewards confidence regardless of truth (Echo Chamber effect)
                agent.rci_score += 0.30 * confidence
                agent.working_memory_entropy += 0.15

            influence = agent.rci_score * agent.autonomy_tier
            wave_weighted_truth += influence * (1.0 if is_verified else 0.0)
            total_influence += influence

        collective_accuracy_history.append(wave_weighted_truth / (total_influence or 1.0))

    avg_final_accuracy = sum(collective_accuracy_history[-10:]) / 10.0
    return avg_final_accuracy, agents


if __name__ == "__main__":
    print("=== THE HIVE COGNITIVE PROTOCOL: ARCHITECTURAL TENSEGRITY DEMO ===\n")

    acc_hive, agents_hive = run_simulation(enable_tensegrity=True)
    print(f"[1] TENSEGRITY HIVE (Anti-Hubris + Cognitive Sleep ENABLED)")
    print(f"    Collective Decision Accuracy (last 10 waves): {acc_hive:.1%}")
    for a in agents_hive:
        print(f"    - {a.agent_id:<22} | RCI: {a.rci_score:.2f} | Tier: {a.autonomy_tier} | Heuristics: {len(a.distilled_heuristics)}")

    print("\n" + "-" * 65 + "\n")

    acc_naive, agents_naive = run_simulation(enable_tensegrity=False)
    print(f"[2] UNCONSTRAINED SWARM (Constraints Stripped / Naive Scaling)")
    print(f"    Collective Decision Accuracy (last 10 waves): {acc_naive:.1%}")
    for a in agents_naive:
        print(f"    - {a.agent_id:<22} | RCI: {a.rci_score:.2f} | Entropy: {a.working_memory_entropy:.2f}")
