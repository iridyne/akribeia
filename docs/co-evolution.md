# Architecture & Thesis: Keeping Long-Horizon Agents Under Human Comprehension

This document states **what problem Akribeia solves** and how every theoretical principle in this repository maps **1-to-1** to an executable zero-dependency check.

## 1. The Two Failures of Multi-Hundred-Turn Agent Work

When coding and research agents (`Claude Code`, `OpenAI Codex CLI`, `OMP`) run **hundreds of autonomous turns per prompt**, developers hit two recurring failures:

1. **Single-Run Comprehension Debt (AI finishes the run, human loses the mental model):**  
   In audited long runs (`3` prompts driving `465` autonomous turns; `1.23M` reasoning characters compressed into `8.2K` visible characters — **`150:1` compression**), the bottleneck is no longer code generation; it is **human reading and verification bandwidth**. Without hard gates at launch and handoff:
   - runs start in rootless `/tmp` folders (`2.16×` higher tool failure rate; `F-008`) or sprint `400+` turns on unfrozen assumptions;
   - external draft attachments get mixed silently with canonical repository tables;
   - the final output dumps `26,000` words mixing debug noise with conclusions, or invents hedged evasions (`"credible-undecidable"` / `可信-不能判定`) instead of a verifiable binary verdict.
2. **Cross-Session Tuning Illusions (fixing friction by unverified vibes):**  
   When developers try to fix agent friction by adding Markdown rules, skills, or plugins:
   - rules silently fail to reach the serialized API request, while negative checks (`!payload.includes(old_str)`) report **false green** because the extension crashed at startup (`F-004`);
   - global MCP servers (`+61.8%` Turn-1 tax; `F-002`) and "token-saving" rewriters (`+9,667` chars; `F-001`) bloat context before work starts;
   - naive "two weeks before vs. two weeks after" comparisons on a single developer's autocorrelated workload ($\rho = 0.7$) falsely declare zero-effect tweaks "significant" **`41.6%` of the time** (`F-005`).

## 2. Two Tightly Coupled Control Loops (1-to-1 Theory ↔ Code)

Akribeia pairs **Single-Run Guardrails** (protecting human comprehension on one long run) with a **Cross-Session Evolution Loop** (preventing statistical self-deception across weeks). Every box below corresponds directly to a pure-stdlib CLI command:

| Loop | Control Point | Failure Prevented | Executable Command (`scripts/`) |
| :--- | :--- | :--- | :--- |
| **Loop 1: Single-Run Guardrails** | **1. Before Launch (Entry)** | Rootless `/tmp` runs (`F-008`), unfrozen assumptions, cross-source data mixing | `akribeia contract --mode entry` (`comprehension_gate.py`) |
| | **2. On the Wire (Request)** | Silent rule drops, dead-extension vacuous greens (`F-004`), cache drift, MCP bloat (`F-002`) | `akribeia gate` (`payload_gate.py`) |
| | **3. At Handoff (Exit)** | `26k`-word mixed dumps, coined hedged evasions, unanchored claims lacking audit links | `akribeia contract --mode exit` (`comprehension_gate.py`) |
| **Loop 2: Cross-Session Evolution** | **4. Local Telemetry** | Cloud privacy leaks; English-only blind spots on bilingual workflows (`F-006`) | `akribeia trace` (`analyze_traces.py`) |
| | **5. N-of-1 Statistical Test** | `41.6%` before/after autocorrelation false positives (`F-005`) | `akribeia experiment` & `power` (`nof1_experiment.py`, `nof1_power.py`) |
| | **6. Falsification Ledger** | Re-introducing failed tweaks; leaking secrets/paths; unmapped config drift | `akribeia audit` & `report` (`audit.py`, `report.py`) |

```mermaid
flowchart LR
  subgraph L1["Loop 1 · Single-Run Guardrails (One 500-Turn Task)"]
    E1["1. Entry Contract<br/>akribeia contract --mode entry<br/>block /tmp, freeze scope & sources"] --> E2["2. Wire-Payload Gate<br/>akribeia gate<br/>requires_witness + cache SHA + MCP cap"]
    E2 --> E3["3. Dual-Track Exit Gate<br/>akribeia contract --mode exit<br/>concise delivery/ + anchored audit/"]
  end

  subgraph L2["Loop 2 · Cross-Session Scientific Evolution (1,100+ Sessions)"]
    S1["4. Privacy-Safe Trace Audit<br/>akribeia trace<br/>OMP / Claude Code / Codex JSONL"] --> S2["5. Seeded N-of-1 Paired Test<br/>akribeia experiment<br/>5.6% FP vs 41.6% naive A/B"]
    S2 --> S3["6. Claim & Falsification Ledger<br/>akribeia audit / report<br/>keep wins; archive F-001..F-008 losses"]
  end

  E3 -->|"real daily traces"| S1
  S3 -->|"surviving minimal rules"| E1
```

## 3. Working With Measurement Error on Both Sides

The Greek name *akribeia* (ἀκρίβεια — Aristotle, *Nicomachean Ethics* I.3) means **demanding the exact precision a noisy reality allows, without pretending zero error exists**.

Like a geometric circle ($x^2 + y^2 = r^2$) that is exact in definition yet always carries a non-zero machining tolerance in physical material, **both AI metrics and human quick judgments carry non-zero error**:

- **AI proxies drift if left unchecked:** Surface keyword + `Esc`-abort counts failed blind `20`-session human calibration (`Cohen's κ = 0.30 < 0.60`; `F-007`) because in a linear chat window, `60%` of non-keyword `Esc` interrupts are simply the human **appending an extra link or instruction mid-stream**, not halting an error.
- **Human rapid labels also carry snippet-compression noise:** Compressing a multi-hundred-turn session into a 1-line snippet lets a human label `20` turns in `77` seconds, at the cost of ~`5%–15%` context-loss slips (e.g., clicking a self-typo correction as an AI error). Akribeia therefore tests calibration across **sensitivity intervals** (`κ ∈ [0.10, 0.40]`) rather than trusting a single point estimate or blindly overfitting to noisy clicks.
- **Progress works by shaving off clear errors:** You cannot guess the perfect agent setup in one shot, so you advance by **falsifying and deleting practices that measurably add cost or illusion** (`reports/falsification-register.md`) while keeping human sovereignty over every accepted change (`D-014`).

## 4. Three Hard Design Rules

1. **No LLM judge in the live guardrail path (`D-002`).** All interactive gates (`contract`, `gate`, `audit`) are deterministic stdlib Python running in milliseconds.
2. **Deletion beats addition at equal evidence (`D-006`).** Any plugin, prompt rule, or MCP mount that fails its falsifier is removed and logged in [`reports/falsification-register.md`](../reports/falsification-register.md).
3. **Theory and code stay 1-to-1 (`D-012`, `D-013`).** No speculative dependencies (`dependencies = []`), and no abstract claim in documentation without a matching check or ledger record.

See [`docs/theory.md`](theory.md) for literature anchors, [`docs/method.md`](method.md) for ledger schemas, and [`docs/program.md`](program.md) for current roadmap status.
