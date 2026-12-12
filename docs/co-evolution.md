# Co-Evolution Charter: Meta-Level Human–AI Interaction in the Post-ChatGPT Era

This charter states **what Akribeia actually investigates** at the theoretical and epistemological level — beyond its minimal Python scripts — so external readers, future agent sessions, and the human maintainer share one exact mental model.

## 1. The Post-ChatGPT Rupture: Why Both Micro-Chat and Blind Delegation Collapse

Akribeia is **not** a SaaS observability product, a DevOps CI linter, or another agent orchestration framework.

It is a **theoretical and empirical research prototype investigating meta-level human–AI interaction and scientific co-evolution** once agents cross from single-turn chat into multi-hundred-turn autonomous execution:

- **Failure Mode A — Ephemeral Micro-Steered Chat (ChatGPT-era hangover):** Immediate dialogue, working memory, and persistent project state are collapsed into one linear scrolling transcript. Human corrections evaporate when the session closes; "prompt engineering" relies on unverified vibes; and the human acts as a lossy manual router repeating context across sessions.
- **Failure Mode B — Unbounded "Outsourced Contractor" Autonomy:** The human hands off an underspecified or voice-dictated goal and lets an agent execute hundreds of autonomous turns (often at **`100:1` to `150:1` internal reasoning-to-visible-output compression**). Without meta-level interaction constraints, high autonomy rapidly triggers two cognitive failures:
  1. **Comprehension Debt:** Autonomous state mutation outpaces human cognitive bandwidth. Even when tests appear green, the human loses a causal mental model of *which implicit assumptions were frozen, which data boundaries were crossed, and which checks passed vacuously* — leaving the human unable to steer the next iteration.
  2. **Approval Numbness (Rubber-Stamping):** Confronted with massive diffs or 20,000-word mixed-audience reports blending internal telemetry with external deliverables, human review degrades into passive rubber-stamping.

## 1.5 Epistemological Premise: The Asymptotic Circle & Dual Fallibility

The Greek term *akribeia* (ἀκρίβεια) does not mean claiming zero-error perfection; following Aristotle (*Nicomachean Ethics* I.3), it means demanding the exact degree of rigor that the nature of the subject permits, without pretending noisy reality is noiseless.

Like a geometric circle — exact in definition ($x^2 + y^2 = r^2$) yet physically impossible to machine without micro-tolerance error ($\varepsilon > 0$) — **the ideal human–AI working relationship is an asymptote, never a closed-form destination**:

1. **Dual Observation Error (Neither Side Is a Noiseless Oracle):** Both agent execution *and* human guidance contain irreducible micro-error. Models drift and satisfice; humans issue macro-directionally sound prompts that carry local imprecision under magnification (voice-ASR slips, shifting mental models, rapid-judgment noise). A system that treats literal human utterances as zero-error truth degenerates into **sycophantic overfitting**; a system that treats its own scalar proxy as zero-error truth degenerates into **Goodhart drift**. Independent adversarial scrutiny must run in *both* directions.
2. **The Context–Bandwidth Conjugate Trade-Off:** Measuring human–AI interaction exhibits an observer trade-off analogous to conjugate uncertainty:
   - *Local slice observation* (evaluating isolated 1-line turn snippets for fast human calibration) maximizes sample throughput (`N = 20` in ~1 minute) at the cost of losing long-range conversational momentum, introducing `5%–15%` post-hoc reconstruction noise.
   - *Full-trajectory observation* (replaying a 500-turn, multi-megabyte session transcript) preserves trajectory momentum at the cost of exhausting human cognitive bandwidth ($N \to 1$).
3. **Progress by Falsification (Shaving Off Eccentricity):** Because a perfect circle cannot be fabricated directly, progress proceeds by **detecting out-of-roundness and iteratively shaving off gross eccentricities**. Falsifying bad mechanisms (`reports/falsification-register.md`), reporting sensitivity intervals rather than worshiping point estimates, and advancing in small, reversible steps is how an error-prone human–AI pair converges asymptotically toward higher alignment.

## 2. Core Thesis: Dual-Layer Co-Construction & Comprehension-Preserving Autonomy

Akribeia models sustainable post-ChatGPT collaboration as **Dual-Layer Co-Construction** (`Human × Harness × Model`):

- **Surface Layer (Artifact Production):** Human and agent collaborate to ship domain deliverables (research, software, analysis).
- **Meta Layer (Epistemic Criterion Machine):** Human and agent continuously co-evolve the **protocols, deterministic invariants, interface boundaries, and falsification records** that govern how work is framed, executed, verified, and compressed for human understanding.

### 2.1 Asymmetric Division of Cognitive Labor

Human cognitive bandwidth — not token generation — is the binding constraint:

| Dimension | Human Sovereignty (Irreducible) | Agent Compute (Scalable) |
| :--- | :--- | :--- |
| **Epistemic Role** | Problem framing, non-negotiable invariants, taste/value trade-offs, and final acceptance (`LIT-016`, `D-014`) | Externalized state maintenance (`Repo-as-State`), multi-path search, mechanical self-checking, and trace compression |
| **Feedback Duty** | Emit high-signal negative feedback (interrupts, boundary challenges, binary judgments) when intent drifts | Localize the earliest unrecoverable fault edge (`docs/taxonomy.md`) and compile recurring friction into testable constraints |

### 2.2 Three Structural Fault-Lines of Long-Horizon Interaction

Longitudinal forensic analysis across `1,100+` real sessions (`reports/2026-12-12-comprehension-debt-mechanisms.md`, `reports/2026-12-12-longitudinal-evolution-study.md`) shows that human–agent breakdowns concentrate along three structural fault-lines:

1. **Entry Fault-Line (Intent & Environment Drift):** Ambiguous/ASR-noisy initial prompts launched without freezing target scope, data-source isolation, and working-directory identity (`--private-tmp--` sessions exhibit `1.6×–2.2×` higher tool failure rates across runtimes, and natural-language prohibitions alone fail to curb the habit; `H-017`, `F-008`).
2. **In-Flight Fault-Line (Context Entropy & Channel Multiplexing):**
   - *Silent Payload Tax & Entropy:* Unscoped tool schemas (`+61.8%` Turn-1 bloat; `F-002`), unverified prompt-rewriting plugins (`+9,667` chars; `F-001`), and uncompacted `150k–740k` token swamps erode instruction fidelity.
   - *Linear-Chat Channel Multiplexing:* Blind 20-session human calibration (`EXP-0018`, `F-007`) revealed that linear chat interfaces force humans to use the exact same `Esc (abort) + message` action for **two opposite intents** — *corrective negative feedback* ("stop, wrong repository") and *additive in-flight context appends* ("here is one more URL / requirement") — making naive abort/keyword heuristics statistically uncalibrated (`Cohen's κ = 0.30`).
3. **Exit Fault-Line (Comprehension Debt & Verification Illusions):** Extreme reasoning-to-text compression (`150:1`), raw probe dumps (`INC-0001`), hedged non-verdicts, mixed internal/external audience artifacts, and vacuous negative assertions that pass because the guarded component died (`INC-0006`, `F-004`).

## 3. Normative Four-Stage Research Workflow (Theory Before Tooling)

To prevent premature over-engineering (building heavy infrastructure before the underlying interaction hypothesis is tested), all work in Akribeia follows a strict four-stage sequence:

1. **Stage I — First-Principles Hypothesis Formulation:** State a clear, falsifiable claim about human–harness–agent interaction — naming the mechanism, interaction edge, metric, and falsifier (`claims/`). Pure reasoning and Markdown; no speculative tooling bloat.
2. **Stage II — Longitudinal Session Corpus Mining:** Test the theoretical lens against `1,100+` real longitudinal interaction traces (`OMP`, `Claude Code`) and blind human calibration samples to extract both corroborating regularities and refuting counter-examples.
3. **Stage III — Minimal Deterministic Crystallization:** Translate validated insights into the smallest zero-dependency check, contract, or live harness simplification (`D-006`, `D-013`). Code exists strictly as a **minimal epistemic instrument** when a check must be mechanical.
4. **Stage IV — Empirical Evolution & Falsification Back-Feed:** Measure longitudinal movement on real work (`reports/2026-12-12-longitudinal-evolution-study.md`), recording both genuine improvements and refuted hypotheses (`reports/falsification-register.md`, `ledger/belief_updates.jsonl`) to feed the next Stage I cycle.

## 4. Lived Interaction as the Negative-Feedback Engine

Static benchmarks saturate and omit longitudinal human comprehension cost. Akribeia treats **daily real-world collaboration** as an open-ended negative-feedback stream governed by a six-stage scientific loop:

```mermaid
flowchart TD
  S1["1. Lived Long-Horizon Co-Work<br/>1,100+ real research & engineering sessions"] --> S2["2. Privacy-Safe Signal Extraction<br/>analyze_traces.py + human calibration<br/>tool friction, cache/context entropy, aborts"]
  S2 --> S3["3. Earliest-Fault Localization<br/>incidents/incidents.toml<br/>edge · fault · mode (taxonomy.md)"]
  S3 --> S4["4. Falsifiable Claim & Wire Delivery Proof<br/>claims/ + experiments/ + payload_gate.py<br/>requires_witness + tool_budget + cache SHA-256"]
  S4 -->|"Undelivered / dead extension"| FIX["Halt Measurement<br/>Never attribute metrics to an undelivered rule"]
  FIX --> S4
  S4 -->|"Verified on the wire"| S5["5. Autocorrelation-Safe N-of-1 Evaluation<br/>nof1_power.py / randomized alternating design<br/>or explicitly bounded quasi-experiment"]
  S5 -->|"Clears falsifier"| PROMOTE["6a. Promote & Update Belief Ledger<br/>human sovereignty (D-014) + belief_updates.jsonl"]
  S5 -->|"Fails falsifier / inflates cost"| FALSIFY["6b. Roll Back & Archive Falsification<br/>reports/falsification-register.md (F-001..F-008)"]
  PROMOTE --> S1
  FALSIFY --> S1
```

## 5. Three Epistemic Brakes Against Self-Flattering Complexity

Without hard epistemological brakes, "self-evolving agent systems" degenerate into unfalsifiable complexity spirals:

1. **Deterministic Runtime Guards; Calibrated-Only Judges (`D-002`, `H-016`):** No probabilistic LLM judge runs in the interactive path. Heuristic or judge-derived friction labels are outlawed from promoting claims unless they clear human calibration (`κ >= 0.60`, `Spearman >= 0.70` on `N >= 20` blind samples; `EXP-0018` failed at `κ = 0.30` and was publicly refuted as `F-007`).
2. **Deletion Beats Addition at Equal Evidence (`D-006`, `H-015`):** Every negative check requires a live positive witness (`requires_witness`), and any popular mechanism that bloats Turn-1 context or adds false-block friction is deleted and preserved in [`reports/falsification-register.md`](../reports/falsification-register.md).
3. **Human Sovereignty Over Acceptance (`D-014`, `LIT-016`):** Scripts collect telemetry, validate wire delivery, simulate N-of-1 false-positive risk (`41.6% → 5.6%`), and audit ledger integrity; the human owns problem framing and every claim promotion.

## 6. Three-Layer Decoupled Architecture

- **L0 — Epistemic & Protocol Layer (Akribeia, this repository):** Runtime-agnostic interaction theory, failure taxonomy, falsification ledger, N-of-1 experimental methodology, and zero-dependency verification instruments. Portable across any agent runtime.
- **L1 — Execution Dynamometer (OMP, Claude Code, Codex CLI):** Interchangeable daily execution engines that run real workloads and emit raw JSONL traces and serialized wire payloads.
- **L2 — Comprehension-Preserving Interaction Primitives (research frontier, `H-018`):** Post-chat collaboration protocols — entry intent-contract cards, typed in-flight append vs. corrective interrupt channels, and dual-track `delivery/` vs. `audit/` output separation — built only on top of falsifiable L0 measurements.

See [`docs/theory.md`](theory.md) for literature anchors, [`docs/method.md`](method.md) for experimental promotion rules, and [`docs/program.md`](program.md) for the live research status.
