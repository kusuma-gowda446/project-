# MedAgents Architecture

## 1. System Overview
(To be filled during Module 9 — Orchestrator.)

## 2. High-Level Components
- Ingestion — receives and sanitizes patient data
- Case Graph — immutable, event-sourced patient case
- Knowledge Base — structured clinical knowledge
- Candidate Proposer — LLM candidate generation (no probability)
- Verifiers — deterministic fact-checking
- Bayesian Scorer — mathematical probability calculation
- Active Planning — highest-yield missing evidence
- Orchestrator — pipeline coordination
- API + UI — clinician interface with human checkpoints

## 3. Core Principle
> LLMs propose. Deterministic verifiers verify. Mathematics scores. Clinicians decide.

## 4. Trust Tiers
| Tier | Source | Scoring |
|------|--------|---------|
| T1 | Clinician-confirmed history and exam | Eligible |
| T2 | Electronic laboratory system feed | Eligible |
| T3 | Verified radiologist report | Eligible |
| T4 | OCR validated at Checkpoint 1 | Eligible |
| T5 | Validated deep-learning image finding | Eligible |
| T6 | Unconfirmed machine extraction | Cannot change score (LR_T6 = 1.0) |

## 5. Human Checkpoints
- **Checkpoint 1** — Clinician validates patient information and lab findings.
- **Checkpoint 2** — Clinician reviews decision-support output.

## 6. Decisions Log
| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-12-03 | Use hosted LLM API instead of local Ollama | No local GPU; faster iteration; provider-swappable |
| 2026-12-03 | `models/openai_client.py` replaces `models/ollama_client.py` | Consistent with hosted API decision |
| 2026-12-06 | Module 2 Data Models: Pydantic BaseModel | Data structures are strictly validated at the boundary. Invalid clinical values (e.g., negative platelets, impossible ages) are rejected before entering the system. |
## 7. Open Questions
- (empty — will grow as we learn)
| 2026-12-04 | Module 1 Core: Enums, Custom Exceptions, NewTypes | Enforced strict typing for probabilities vs. odds; created a failure hierarchy so specific domain errors (like `TrustTierViolation`) can be caught separately from system errors. |
