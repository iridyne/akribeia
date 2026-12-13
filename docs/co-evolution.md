# Research Charter: Why Closed-Exam Harness Assumptions Fail in Longitudinal Human–AI Work

This charter defines the **meta-level research thesis** of Akribeia, the three empirical laws established across `1,104` real sessions (`24.58B` prompt tokens), and the strict subsidiary role of code in this repository.

## 1. Research Positioning: Wind Tunnel, Not Commercial Winglet

Akribeia is **not** a SaaS product, a DevOps CLI marketed for daily installation, or another agent framework.

Like an aerodynamics wind-tunnel study (or empirical trace studies such as Cemri et al. 2025 on multi-agent failure modes and METR 2024 on scaffolding variance), **its primary contribution is theoretical and empirical**:
1. **Propose falsifiable meta-level hypotheses** about what happens when a real human works longitudinally with a multi-hundred-turn autonomous agent;
2. **Test and falsify those hypotheses** against a massive, privacy-safe corpus of real daily collaboration (`1,031` OMP + `73` Claude Code sessions; `131,687` tool calls); and
3. **Provide minimal, zero-dependency reference prototypes** (`scripts/`) solely so every statistical proof, falsification, and proposed mechanism can be audited and reproduced in seconds.

Once a law is proved in the wind tunnel, it directly informs how live harnesses are architected and pruned — without turning the wind tunnel itself into bloatware.

## 2. The Thesis: Collapse of the Three "Unmanned Closed-Exam" Assumptions

Benchmark-driven agent research implicitly models an **Unmanned Closed Exam** (*clean Turn-1 repo & spec → additive prompt/tool scaffolding → automated test oracle at completion*). Real-world longitudinal collaboration violates all three premises simultaneously:

### Law 1 — Streaming Intent & Pre-Prompt Entry Inertia (Shatters Static $t=0$ Spec)
- **Empirical finding:** Humans launched `63.0%–78.1%` of exploratory runs from rootless `/tmp` workspaces (`2.16×` higher tool failure rate across runtimes), and explicit Markdown prompt prohibitions failed to halve the habit (`H-017` refuted, `F-008`) because workspace selection precedes prompt construction. Furthermore, blind `20`-session human calibration (`EXP-0018`, $\kappa = 0.30$, sensitivity band `[0.10, 0.40] < 0.60`) revealed that **`60%` of non-lexical `Esc` aborts were mid-stream additive context appends**, not error corrections (`F-007`).
- **Architectural consequence:** Linear chat (`one text box + Esc`) is an underspecified interaction primitive that multiplexes *concurrent context appending* with *corrective halting*, while pre-session invariants require pre-flight entry contracts (`comprehension_gate.py --mode entry`).

### Law 2 — Additive Scaffolding Decay & Deterministic Control Descent (Shatters "More Prompts/Tools = Better")
- **Empirical finding:** Wire-payload forensics overturned popular additive habits (`F-001`–`F-004`): an upstream "token-saving" prompt rewriter **inflated** Turn-1 payloads by `+9,667` chars; a global 171-tool MCP mount imposed a **`+61.8%` (`+60,223`-char)** Turn-1 tax across unrelated repos; `392 KB` nag extensions false-blocked valid remote diagnostics; and `6` crashed extensions passed unpaired negative assertions **vacuously**. By contrast, **subtractive pruning + descending control into deterministic ACI schemas (`sloppy → hashline`)** cut file-edit failures **`8.9×` (`7.21% → 0.81%`)** and lowered prompt tokens per completed session by **`-57.1%` (`28.55M → 12.24M`)**.
- **Architectural consequence:** Equal evidence favors deletion (`D-006`). Constraints that must hold across `150k+` tokens belong in deterministic schemas and positive-witness wire gates (`payload_gate.py`), not longer prompt prose.

### Law 3 — The `150:1` Comprehension-Debt Cliff & `41.6%` N-of-1 Autocorrelation Illusion (Shatters Post-Hoc Vibe Evaluation)
- **Empirical finding:** In unbounded `465`-turn autonomy (`1.23M` internal reasoning chars compressed into `8.2K` visible chars — **`149.9:1`**), generation succeeds while human causal mental models collapse across five localized mechanisms (`M1–M5`: unfrozen mock assumptions, cross-source provenance mixing, raw-vs-rendered observation mismatch, coined hedged non-verdicts such as `可信-不能判定`, and `26,000`-word mixed dumps). At the cross-session level, Monte Carlo modeling (`seed=42`, `1,000` trials) proved that realistic single-developer task autocorrelation ($\rho = 0.7, N = 40$) inflates naive `Before/After` Type I false positives to **`41.6%`**, whereas **Seeded Randomized Alternating Paired Permutation** restores **`5.6%` FP** (`78.3%` power).
- **Architectural consequence:** Autonomous handoffs must separate concise binary decision briefs (`delivery/`) from anchored evidence trails (`audit/`, `comprehension_gate.py --mode exit`), and reversible harness changes must be evaluated via randomized paired alternation (`nof1_experiment.py`).

## 3. Epistemological Premise: Dual Measurement Error & The Geometric Circle

Following Aristotle's *akribeia* (*Nicomachean Ethics* I.3 — demanding the exact rigor a noisy medium permits without feigning Platonic zero error), this program models **both** AI proxies and rapid human judgments as carrying irreducible error ($\hat{y} = y^* + \varepsilon$):

- **Observer Bandwidth Trade-Off:** Slicing a 500-turn trajectory into a 1-line snippet allows fast human calibration (`20` sessions in `77` seconds) at the cost of `~5%–15%` context-loss noise (directly observed when a self-typo endorsement was clicked as an AI repair in `EXP-0018`); replaying full 18 MB transcripts preserves trajectory momentum but collapses human sample throughput ($N \to 1$).
- **Asymptotic Progress via Falsification:** Like machining a physical circle ($x^2 + y^2 = r^2$ is exact in definition, never zero-tolerance in matter), human–agent alignment has no static "solved" endpoint. Progress operates by testing calibration across **sensitivity intervals**, resisting both sycophantic overfitting to single human slips and Goodhart drift on uncalibrated scalars, and **permanently archiving falsified practices** (`reports/falsification-register.md`).

## 4. Normative Four-Stage Research Workflow

```mermaid
flowchart LR
  S1["Stage I · Falsifiable Hypothesis<br/>claims/*.toml + taxonomy.md<br/>name edge · fault · mode & falsifier"] --> S2["Stage II · Corpus & Blind Calibration<br/>1,104 real traces + N=20 human audit<br/>with sensitivity intervals"]
  S2 --> S3["Stage III · Minimal Reference Prototype<br/>zero-dep stdlib scripts/<br/>verify wire delivery & invariants"]
  S3 --> S4["Stage IV · Longitudinal Check & Ledger<br/>promote verified gains or archive<br/>refutations in F-001..F-008"]
  S4 --> S1
```

1. **No speculative tooling ahead of the research question (`D-012`, `D-013`).**
2. **No probabilistic LLM judge in interactive guardrails (`D-002`);** uncalibrated heuristics ($\kappa < 0.60$) cannot promote claims.
3. **Human sovereignty over acceptance (`D-014`, `LIT-016`);** refuted hypotheses stay in the repository permanently.

See [`docs/theory.md`](theory.md) for literature anchors, [`docs/method.md`](method.md) for ledger schemas, and [`docs/program.md`](program.md) for open hypotheses.
