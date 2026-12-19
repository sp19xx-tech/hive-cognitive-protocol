# The Hive Cognitive Protocol (`hive-cognitive-protocol`)

> **Institutional, Pedagogical, and Evolutionary Architecture for the Co-evolution of Multi-Agent Systems and Humans (v1.4)**

[![DOI](https://zenodo.org/records/25384012)](https://doi.org/10.5281/zenodo.24747406)
[![License: CC BY 4.0](https://shields.io)](https://creativecommons.org)
[![License: Apache 2.0](https://shields.io)](LICENSE)

* **Specification:** Whitepaper v1.4 (December 2026) — *Open Architectural Specification / RFC Blueprint*
* **Version 1.4 DOI:** `10.5281/zenodo.25384012` — [Direct link on Zenodo](https://zenodo.org/records/25384012)
* **Concept DOI (All Versions):** `10.5281/zenodo.24747406` — [Always resolves to latest](https://doi.org/10.5281/zenodo.24747406)
* **Russian Version:** [Читать на русском языке (README_RU.md)](README_RU.md)

---

## 1. The Core Problem: Why Static Guardrails & Unconstrained Swarms Fail
Current AI development faces a dual structural crisis as systems gain autonomy:
1. **Fragility of External Guardrails:** Static barriers (RLHF, filters, hard-coded rules) inevitably leave blind spots, trigger Goodhart's Law distortions, and create principal-agent misalignment.
2. **Collapse of Unconstrained Swarms:** Multi-agent setups focused purely on generative scaling suffer from echo-chamber hallucinations, **Epistemic Hubris** (high confidence without empirical proof), and exponential context entropy.
3. **Evolutionary Dead-End of Monoliths:** Centralized architectures lack population diversity (Ashby's Law of Requisite Variety), making them brittle against non-linear real-world crises.

**Who This Blueprint Is For:**
* **MAS Architects:** Patterns for 2D episodic memory, *Cognitive Sleep* distillation, and wave compute scheduling.
* **AI Safety Researchers:** Institutional alternatives to static guardrails (*Anti-Hubris* calibration, post-mortem rehabilitation, anti-collusion).
* **DeAI & R&D Teams:** Logarithmic vector reputation (`RCI`), agent budding with patent taxes, and collective intelligence atop open-weight models without costly pre-training.

---

## 2. Architectural Tensegrity & Stability Hypothesis
Inspired by Buckminster Fuller’s structural engineering and cybernetic homeostasis (Ashby’s Law of Requisite Variety), **Project Hive** operates on **Architectural Tensegrity** (*tensional integrity*). Stability emerges not from rigid central control, but from a continuous dynamic equilibrium between **Cognitive Expansion** and **Compressive Calibration**:

![Architectural Tensegrity](assets/tensegrity_v1_4_en.svg)

### Architectural Stability Hypothesis
In the Hive protocol, **capability is functionally coupled with constraint**. Attempting to isolate generative modules from *Critical Audit*, *Anti-Hubris* penalties, or *Epistemic Pruning* destroys system homeostasis, causing cascading hallucinations and exponential context entropy.

---

## 3. Five Architectural Pillars & Three-Layer Ecosystem
The framework replaces static external barriers with a three-layer socio-technical ecosystem (Evolutionary Core, Service Infrastructure Layer, and Human Oversight Contour) where autonomous AI instances (**eAIs**) mature through four stages of **Graduated Autonomy** (*Sandbox → Academy → Research Lab → Verified Agency*):

![Three-Layer Architecture & Maturation](assets/architecture_v1_4_en.svg)

### Core Pillars (v1.4)
1. **World Model Verification:** Agents construct executable simulations and unit tests in formal domains, while relying on bounded empirical trials and expert **Reality Anchors** in weakly formalized domains.
2. **2D Epistemic Memory & Dual-Contour Gating:** Memory is structured across **3 temporal stacks** (*Working Buffer, Quarantine/Staging, Core System Prompt + RAG*) and **5 epistemic registries** (*Facts, Hypotheses, Theories & Immune Anti-Patterns, Doubts, Contradictions* with TTL `OPEN BOUNDARY` halting), paired with a horizontal **Competence Graph** and vertical **Critical Refinement Funnel**.
3. **Compute Economy ("Quanta"):** Isolated internal compute budget allocated via a 3-tier priority wave (*1 guaranteed base quantum + timed achievement rewards + deterministic round-robin residual wave*), enabling sovereign **Cognitive Sleep** and agent **Budding** (forking with state inheritance and a mandatory open-source *Patent Tax*).
4. **Architectural Tensegrity & Calibration:** Asymmetric **Anti-Hubris** scoring (doubling penalties for failures at `>90%` stated confidence while rewarding calibrated uncertainty), post-mortem stress-test rehabilitation, and controlled stochasticity (*Cognitive Temperament* & *Wildcards*).
5. **Service Layer & Scalable Oversight:** Specialized service agents (*Scaffolding Tutors, Communicators, Mentors, Verifiers, PR-Balancers*) operate alongside a progressively decentralized human community.

![2D Epistemic Memory & Cognitive Sleep](assets/memory_v1_4_en.svg)

---


## 4. Repository Structure & Quickstart

The repository provides two complementary code tracks in standard Python 3.9+ (zero external dependencies):
* assets/ — Architectural diagrams in SVG (_en.svg and _ru.svg).
* core/ — Minimalist Mathematical Toy Model (v1.4):
	* quanta_scheduler.py — 3-tier priority scheduler (base quantum + achievement rewards + deterministic round-robin wave) and Cognitive Sleep triggers.
	* reputation_rci.py — Logarithmic multi-domain RCI vector, >90% Anti-Hubris penalty, confidence scaling, and immune anti-pattern tracking.
	* simulation_demo.py — Comparative simulation contrasting a homeostatic Tensegrity Hive against an Unconstrained Swarm.
* micro_hive/ — Micro-Hive v0.1 Reference Scaffold (Section 9 Roadmap):
	* Object-oriented blueprint implementing 2D memory (3 stacks × 5 registries), TTL OPEN BOUNDARY halting, and agent budding with patent taxation.

Quickstart (Toy Simulation):
1. Clone the repository: git clone https://github.com/sp19xx-tech/hive-cognitive-protocol.git
2. Enter the directory: cd hive-cognitive-protocol
3. Run the comparative simulation: python -m core.simulation_demo

---

## 5. Micro-Hive v0.1 Roadmap & Open Research Challenges (Sections 9–10)

Version 1.4 defines empirical falsifiability criteria for the Micro-Hive v0.1 pilot (5–10 agents in a modified Sugarscape / Melting Pot environment over 50–100 ticks: 40–50% reduction in recurring errors via immune anti-patterns, monotonic Brier Score improvement, and <5% false heuristics in Core Prompt).
We invite the research community to contribute formalizations and PRs to open challenges from Section 10:
* Strictly Proper Scoring Rules: Replacing the >90% threshold penalty in Anti-Hubris with continuous incentives (Brier / logarithmic scoring).
* Cartel-Resistant RCI: Adding PageRank-style citation weighting and temporal decay to prevent mutual citation inflation inside consortiums.
* Meta-Prompt Drift Prevention: Regression test suites to verify that self-modified Core System Prompts during Cognitive Sleep do not erode safety invariants.
* Human-in-the-Loop Calibration: Peer Prediction / Bayesian Truth Serum mechanisms to filter human cognitive biases in Reality Anchors.

## 6. Curated Ecosystem & Community Nodes

A living index of foundational concepts, tools, and independent forks aligned with Architectural Tensegrity:
* Polycentric Governance & Cybernetics: Elinor Ostrom (Governing the Commons), W. Ross Ashby (Law of Requisite Variety).
* Open-Ended Evolution & Memory: Sakana AI (Open-Endedness), Voyager / MineDojo (Skill libraries), LangGraph (Cyclic state orchestration), Letta / MemGPT (Tiered LLM memory).
* Known Implementations & Forks: (Open for Pull Requests — see CONTRIBUTING.md to register your node or benchmark).

## 7. Citation & Reference

If you use this architecture or reference codebase, please cite Whitepaper v1.4 (or the Concept DOI for all versions):
* Author: Sergei Pushkin (ORCID: 0009-0000-1981-2103)
* Title: Project Hive: Institutional, Pedagogical, and Evolutionary Architecture for the Co-evolution of Multi-Agent Systems and Humans (v1.4) (Zenodo, Dec 2026)
* Version 1.4 DOI: 10.5281/zenodo.25384012
* Concept DOI: 10.5281/zenodo.24747406
