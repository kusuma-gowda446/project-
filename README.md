# MedAgents

Evidence-grounded multi-agent clinical decision-support system for acute fever.

## Status
Phase 0 — Development environment.

## Core Principle
> LLMs propose. Deterministic verifiers verify. Mathematics scores. Clinicians decide.

## Scope and Safety
- Synthetic patient data only during development.
- Not a diagnostic or treatment system.
- Experimental output must never be presented as clinically validated.

## Setup
1. Python 3.12+
2. `python3.12 -m venv .venv`
3. `source .venv/bin/activate`
4. `pip install -r requirements.txt`
5. `cp .env.example .env` and fill in your LLM API key.

## Development Rules
1. No autonomous coding agents generating entire modules.
2. No copying code without understanding it.
3. No moving to another phase without completing the current one.
4. Every major module must have tests.
5. Every important architectural decision must be documented.
6. Use synthetic patient data only during development.
7. Never present experimental output as a real clinical diagnosis or treatment recommendation.

## Documentation
See `docs/` for architecture, data flow, case graph, Bayesian engine, safety model, API reference, and validation notes.
