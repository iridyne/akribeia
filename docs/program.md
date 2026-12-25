# Program: Open-World Human × Harness × Agent Co-Evolution

This file states what Akribeia is trying to find out, how a genuine finding is distinguished from autocorrelation noise, and which falsifiable proposals are open next. Anything here not yet backed by a `supported` or `refuted` ledger entry is an active hypothesis.

## 1. The Central Question

> In multi-month, open-world collaboration where no pre-written unit-test oracle exists, which meta-level interaction primitives and harness compositions maximize finished, human-comprehended work per prompt token while minimizing human repair cascades?

The unit of analysis is a real human collaborating longitudinally with multi-hundred-turn agent runtimes (`OMP`, `Claude Code`, `Codex CLI`). Standard i.i.d. benchmark assumptions fail here for three measured reasons:

- **Pre-prompt & mid-stream human dynamics:** Directory launch precedes prompt assembly (`F-008`), and linear-chat `Esc` interrupts mix `60%` additive context appends with `40%` corrective halts (`F-007`).
- **Silent wire-delivery & vacuous-check failures:** Config edits frequently fail to reach the serialized provider payload, while unpaired negative checks report `true` when guarded extensions die (`INC-0005`, `INC-0006`). Delivery is therefore a precondition, never assumed (`H-013`, `H-015`).
- **Temporal autocorrelation:** Single-developer daily workloads are strongly autocorrelated ($\rho \approx 0.7$), inflating naive `Before/After` Type I false positives to `41.6%` (`H-014`).

## 2. Measurement Axes & Calibration State

| Axis | Research Question | Primary Metric | Instrument | State |
|---|---|---|---|---|
| Effectiveness | Did execution conclude cleanly rather than halting on raw tool output? | `premature_end_rate`, `abort_rate` | `analyze_traces.py` | measured |
| Structural friction | Where does the Agent–Computer Interface resist execution? | `tool_error_rate` (pooled + stratified by tool & workspace root) | `analyze_traces.py` | measured |
| Human re-steer friction | Can surface text/abort heuristics measure human corrections? | bilingual lexical + post-abort count (`EXP-0018`: blind `N=20` human calibration $\kappa = 0.30 \in [0.10, 0.40]$) | `analyze_traces.py` | **calibrated & refuted** (`H-016` / `F-007`; motivates typed channels in `H-019`) |
| Comprehension preservation | Did high-autonomy compression preserve a verifiable causal brief? | binary verdict presence, `[E*]` audit anchor resolution, post-run repair cascade rate | `comprehension_gate.py` | reference mechanism live; `EXP-0020` preregistered |
| Token efficiency | What is the context and cache cost per unit of completed work? | `pooled_cache_hit_rate`, `tool_result_char_share`, `prompt_tokens_per_completed_session` | `analyze_traces.py` | measured |

## 3. Epistemic Promotion & Falsification Rules

Follow [`docs/method.md`](method.md):

1. **One variable per causal promotion (`D-008`).** Multi-change resets (`M-025`) are explicitly bounded as exploratory/quasi-experimental.
2. **Reversible mechanisms use seeded alternating pairs** (`nof1_experiment.py`, max run $\le 2$, paired sign-flip permutation test); irreversible changes are labeled quasi-experimental.
3. **Human labels are audited across sensitivity envelopes** (`docs/co-evolution.md` §3) rather than treated as zero-error point estimates.
4. **Refuted hypotheses stay in the repository permanently** ([`reports/falsification-register.md`](../reports/falsification-register.md)).

## 4. Active Research Agenda & Hypothesis Proposals

Status is **done** (verifiable in `reports/` and `ledger/` now), **in progress**, or **preregistered** (falsifier and design locked in `claims/` + `experiments/`).

### Frontier Hypothesis Proposals

| Proposal | Hypothesis & Experiment | Core Question | Status |
|---|---|---|---|
| **P1 — Comprehension-Preserving Contracts** | `H-018` · `EXP-0020` | Does pairing a `<30s` pre-flight boundary freeze with dual-track `delivery/` vs. `audit/` exit separation cut post-run repair cascades by `>=50%` within `<=15%` token overhead on `>=50`-turn runs? | **preregistered** (reference gate in `comprehension_gate.py`) |
| **P2 — Typed Streaming-Intent Channels** | `H-019` · `EXP-0021` | Does splitting linear chat's untyped `Esc` interrupt into non-destructive `Append Context` vs. `Corrective Halt` lift human-calibrated friction agreement above $\kappa \ge 0.60$? | **preregistered** |
| **P3 — Prompt-vs-Schema Leverage Crossover** | `H-006` / `H-001` · `EXP-0006` / `EXP-0011` | Where does per-`1,000`-token leverage cross over between soft discourse rules (`H-001`) and deterministic schema/hook code (putting contested `H-006` on trial across `5` paired interventions)? | **preregistered** (`H-006` contested by `F-008`/`hashline`; `EXP-0001` running at `0.0%` premature ends) |
| **P4 — Darwinian TTL Rule Selection** | `H-020` · `EXP-0022` | Does enforcing a mandatory `20`-session randomized alternating trial TTL (with automatic retirement on permutation failure) bound Turn-1 context bloat `< +15%` over `90` days without hurting reliability? | **preregistered** |

### Core Research Milestones

| # | Milestone | Evidence / Artifact | Status |
|---|---|---|---|
| R1 | N-of-1 autocorrelation proof & executable paired permutation runner | [`reports/2026-11-24-nof1-power-study.md`](../reports/2026-11-24-nof1-power-study.md) + `scripts/nof1_experiment.py` | **done** |
| R2 | Cross-runtime longitudinal trace studies (`OMP` vs. `Claude Code`, `1,104` cumulative sessions) | [`2026-11-27-cross-runtime-study.md`](../reports/2026-11-27-cross-runtime-study.md) + [`2026-12-12-longitudinal-evolution-study.md`](../reports/2026-12-12-longitudinal-evolution-study.md) | **done** (Codex slice optional if local corpus accumulates) |
| R3 | Continuous public falsification register | [`reports/falsification-register.md`](../reports/falsification-register.md) (`F-001`–`F-008`) | **done** (continuously appended) |
| R4 | Blind human calibration & sensitivity audit of trace friction heuristics | [`reports/2026-12-12-comprehension-debt-mechanisms.md`](../reports/2026-12-12-comprehension-debt-mechanisms.md) §3 (`EXP-0018`) | **done — refuted (`F-007`)** |
| R5 | Two-dimensional `(tokens/completed session, reliability)` Pareto frontier across harness variants | Previewed across OMP All / OMP Nov / Post-Reset / Claude Code; formal 3-arm controlled frontier next | **in progress** |

### Reference Prototype & Reproducibility Instrumentation (`scripts/`)

Code in this repository exists strictly to make the hypotheses testable and the public repository safe, with **zero runtime dependencies (`dependencies = []`)**:

- **Hygiene gate** (`audit.py`): `--selftest` oracle check and automatic secret, private-IP, and home-path scanning across code, docs, and `.svg` diagrams — **done**. The ledger validator and the generated ledger (`report.py`) were removed on 2026-12-25 as bookkeeping overhead.
- **Provider-agnostic wire-payload reference gate** (`payload_gate.py`): `Anthropic` / `OpenAI` / `OMP` JSON normalization, `requires_witness` anti-vacuous enforcement, cache `SHA-256` drift, and MCP `tool_budget` caps — **done** (optional local HTTP wire-capture proxy and skill lazy-load check remain open extensions).
- **Entry & dual-track exit comprehension reference gate** (`comprehension_gate.py`): mechanical reference implementation for `H-018` (`--mode entry` and `--mode exit`) — **done**.
- **Privacy-safe multi-runtime trace adapters** (`analyze_traces.py`): read-only `OMP`, `Claude Code`, and `OpenAI Codex CLI` JSONL parsers — **done**.

## 5. Non-Goals

- Not an agent runtime, multi-agent orchestrator, hosted observability service, or multi-user leaderboard.
- Zero third-party runtime dependencies: every proof and fixture reproduces on a bare Python 3.12+ checkout in under one second.

## 6. Contributing Counter-Examples or Hypotheses

We value counter-examples and refutations above agreement. Open an incident localized to its earliest unrecoverable edge (`docs/taxonomy.md`), or propose a single-variable hypothesis naming its metric, baseline, sample, and falsifier (`CONTRIBUTING.md`).
