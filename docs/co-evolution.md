# Research Charter: Why Closed-Exam Harness Assumptions Fail in Longitudinal Human–AI Work

This charter defines the core research question of Akribeia, the three empirical findings established across `1,104` real sessions (`24.58B` prompt tokens), and the four-stage methodology connecting theory, trace forensics, and minimal reference prototypes.

## 1. Research Question

Most agent evaluation benchmarks (`SWE-bench`, `Terminal-Bench`) and outer-loop harness optimizers study a **closed-exam regime**: a clean Turn-1 prompt inside an initialized repository, zero mid-run human interaction, and an automated unit-test oracle at the end.

Akribeia studies the **open-world longitudinal regime** — one developer working continuously with multi-hundred-turn coding and research agents (`OMP`, `Claude Code`) over months where no pre-written oracle exists:

1. **Formulate falsifiable hypotheses** about human–harness–agent interaction (`claims/`, `docs/taxonomy.md`);
2. **Test and falsify them** against privacy-safe longitudinal traces (`1,104` sessions, `131,687` tool calls) and blind human calibration samples; and
3. **Encode minimal zero-dependency reference prototypes** (`scripts/`) so every statistical proof, falsification, and proposed guardrail mechanism is mechanically reproducible.

## 2. Three Empirical Findings Across `1,104` Sessions

### Finding 1 — Streaming Intent & Pre-Prompt Entry Inertia (Violates Static $t=0$ Spec)
- **Evidence:** `63.0%–78.1%` of exploratory runs launched from rootless `/tmp` workspaces (`2.16×` higher tool failure rate across runtimes), and explicit Markdown prompt prohibitions failed to halve the habit (`H-017` refuted, `F-008`) because workspace selection precedes prompt assembly. In blind `20`-session human calibration (`EXP-0018`, $\kappa = 0.30$, sensitivity band `[0.10, 0.40] < 0.60`), **`60%` of non-lexical `Esc` aborts were mid-stream additive context appends**, not error corrections (`F-007`).
- **Structural implication:** Linear chat (`one input box + Esc`) multiplexes *concurrent context appending* with *corrective halting* into a single untyped signal, while pre-session invariants require pre-flight entry contracts (`comprehension_gate.py --mode entry`).

### Finding 2 — Additive Scaffolding Decay & Deterministic Control Descent (Violates "More Prompts/Tools = Better")
- **Evidence:** Wire-payload forensics falsified popular additive habits (`F-001`–`F-004`): an upstream "token-saving" prompt rewriter **added `+9,667` Turn-1 chars**; a global 171-tool MCP mount imposed a **`+61.8%` (`+60,223`-char)** Turn-1 tax across unrelated repos; `392 KB` nag extensions false-blocked valid remote diagnostics; and `6` crashed extensions passed unpaired negative assertions **vacuously**. Conversely, **subtractive pruning + `hashline` ACI alignment** cut file-edit failures **`8.9×` (`7.21% → 0.81%`)** and lowered prompt tokens per completed session by **`-57.1%` (`28.55M → 12.24M`)**.
- **Structural implication:** Equal evidence favors deletion (`D-006`). Constraints that must hold across `150k+` tokens belong in deterministic tool schemas and positive-witness wire gates (`payload_gate.py`), rather than longer prompt prose.

### Finding 3 — The `150:1` Comprehension-Debt Cliff & `41.6%` N-of-1 Autocorrelation Illusion (Violates Post-Hoc Vibe Evaluation)
- **Evidence:** In unbounded `465`-turn autonomy (`1.23M` internal reasoning chars compressed into `8.2K` visible chars — **`149.9:1`**), generation finishes while human causal mental models fail across five localized mechanisms (`M1–M5`: unfrozen mock assumptions, cross-source provenance mixing, raw-vs-rendered observation mismatch, coined hedged non-verdicts such as `可信-不能判定`, and `26,000`-word mixed dumps). Across sessions, Monte Carlo modeling (`seed=42`, `1,000` trials) proved that realistic single-developer task autocorrelation ($\rho = 0.7, N = 40$) inflates naive `Before/After` Type I false positives to **`41.6%`**, whereas **Seeded Randomized Alternating Paired Permutation** restores **`5.6%` FP** (`78.3%` power).
- **Structural implication:** High-autonomy handoffs must separate concise binary decision briefs (`delivery/`) from anchored evidence trails (`audit/`, `comprehension_gate.py --mode exit`), and reversible harness changes require randomized paired alternation (`nof1_experiment.py`).

## 3. Epistemological Premise: Dual Measurement Error & Sensitivity Bounds

Following Aristotle's *akribeia* (*Nicomachean Ethics* I.3 — demanding the exact rigor a noisy medium permits without feigning zero error), **both** AI proxies and rapid human judgments are modeled with non-zero observation error ($\hat{y} = y^* + \varepsilon$):

- **Observer Bandwidth Trade-Off:** Slicing a 500-turn trajectory into a 1-line snippet allows fast human calibration (`20` sessions in `77` seconds) at the cost of `~5%–15%` context-loss noise (observed directly when a self-typo endorsement was clicked as an AI repair in `EXP-0018`); replaying full 18 MB transcripts preserves trajectory momentum while collapsing sample throughput ($N \to 1$).
- **Asymptotic Progress via Falsification:** Like machining a physical circle ($x^2 + y^2 = r^2$ is exact in form, always non-zero in physical tolerance), human–agent alignment has no static zero-error endpoint. Calibration is evaluated across **sensitivity intervals**, resisting both sycophantic overfitting to single human slips and Goodhart drift on uncalibrated scalars, while preserving refuted practices in [`reports/falsification-register.md`](../reports/falsification-register.md).

## 4. Normative Four-Stage Research Workflow

```mermaid
flowchart LR
  S1["Stage I · Falsifiable Claim<br/>claims/*.toml + taxonomy.md<br/>name edge · fault · mode & falsifier"] --> S2["Stage II · Corpus & Blind Audit<br/>1,104 real traces + N=20 human audit<br/>with sensitivity intervals"]
  S2 --> S3["Stage III · Reference Prototype<br/>zero-dep stdlib scripts/<br/>verify wire delivery & invariants"]
  S3 --> S4["Stage IV · Falsification Ledger<br/>promote verified gains or archive<br/>refutations in F-001..F-008"]
  S4 --> S1
```

1. **Hypothesis before code (`D-012`, `D-013`).**
2. **No probabilistic LLM judge in interactive guardrails (`D-002`);** uncalibrated heuristics ($\kappa < 0.60$) cannot promote claims.
3. **Human sovereignty over acceptance (`D-014`, `LIT-016`);** refuted hypotheses stay in the repository permanently.

See [`docs/theory.md`](theory.md) for literature anchors, [`docs/method.md`](method.md) for ledger schemas, and [`docs/program.md`](program.md) for open hypotheses.
