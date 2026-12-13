# Akribeia (ἀκρίβεια)

<p>
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> &nbsp;|&nbsp;
  <a href="https://github.com/iridyne/akribeia/actions/workflows/validate.yml"><img src="https://github.com/iridyne/akribeia/actions/workflows/validate.yml/badge.svg" alt="validate"/></a>
  <img src="https://img.shields.io/badge/corpus-1%2C104%20sessions%20%C2%B7%2024.58B%20tokens-0969da" alt="Corpus: 1,104 Real Sessions"/>
  <img src="https://img.shields.io/badge/claims-51%20falsifiable%20%C2%B7%208%20refuted-8250df" alt="51 Falsifiable Claims"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-black" alt="License: MIT"/></a>
</p>

**Why Benchmark-Era Agent Harness Assumptions Collapse in Real Longitudinal Human–AI Collaboration — and Four Falsifiable Proposals for What Comes Next.**  
*A meta-level empirical study, active hypothesis ledger, and minimal reference prototype grounded in `1,104` coding and research sessions (`131,687` tool calls, `24.58B` prompt tokens).*

<p align="center">
  <img src="docs/assets/co-evolution-model.svg" alt="Akribeia Research Framework: Three Closed-Exam Benchmark Assumptions vs. Longitudinal Empirical Findings" width="100%">
</p>

---

## 1. Empirical Departure: Where Closed-Exam Assumptions Collapse

Most agent benchmarks and outer-loop harness optimizers (`SWE-bench`, `Terminal-Bench`, automated prompt search) assume a **closed-exam setting**: a complete specification at Turn 1 inside a clean repo, monotonic gains from adding prompt/MCP scaffolding, and evaluation via pre-written test oracles or naive before/after comparisons.

Testing those premises against **multi-month, open-world human–agent collaboration** (`1,031` OMP + `73` Claude Code sessions, single-developer N-of-1 longitudinal arena) overturned all three:

| Closed-Exam Benchmark Assumption | Longitudinal & Blind-Calibrated Reality (`1,104` Sessions) | Empirical Finding |
| :--- | :--- | :--- |
| **Assumption 1:**<br>*"Human intent is static at $t=0$ inside a clean repo."* | **`63.0%–78.1%`** of exploratory runs launched in rootless `/tmp` directories (`2.16×` higher tool failure rate), and written Markdown bans failed (`F-008`) because launch precedes prompt assembly. In blind `20`-session human calibration ($\kappa = 0.30$, sensitivity band `[0.10, 0.40] < 0.60`), **`60%` of non-lexical `Esc` aborts were mid-stream context appends**, not error repairs (`F-007`). | **Finding 1 — Streaming Intent & Entry Inertia:**<br>Linear chat conflates *concurrent context appends* with *corrective halts* into one untyped signal, and prompt text cannot regulate pre-session launch habits. |
| **Assumption 2:**<br>*"Adding rules, plugins, and MCP tools monotonically helps."* | Wire-payload forensics falsified `8` widespread practices ([`falsification-register.md`](reports/falsification-register.md)): a "token-saving" prompt rewriter **added `+9,667` Turn-1 chars** (`F-001`), a global 171-tool MCP mount imposed a **`+61.8%` (`+60,223`-char) Turn-1 tax** (`F-002`), `392 KB` nag extensions false-blocked valid SSH work (`F-003`), and `6` dead extensions passed unpaired negative checks **vacuously** (`F-004`). Conversely, **subtractive pruning + `hashline` ACI alignment** cut `edit` failures **`8.9×` (`7.21% → 0.81%`)** and cut tokens/completed session by **`-57.1%` (`28.55M → 12.24M`)**. | **Finding 2 — Additive Decay & Control Descent:**<br>Prompt prose decays under context entropy; durable gains come from **deleting scaffolding** and moving invariants into tool schemas and positive-witness wire gates. |
| **Assumption 3:**<br>*"400-turn autonomy saves effort, and before/after vibes prove gains."* | Dissecting a `465`-turn sprint (`1,786`-turn parent run, **`149.9:1` internal-reasoning-to-visible-output compression**) exposed five **comprehension-debt** collapses (`M1–M5`), including cross-source data contamination, `26,000`-word mixed dumps, and coined hedged evasions (`可信-不能判定`). Meanwhile, Monte Carlo modeling ($\rho = 0.7, N = 40$) proved single-developer task autocorrelation inflates naive `Before/After` false positives to **`41.6%` (`8×` nominal $\alpha = 0.05$)** (`F-005`). | **Finding 3 — The `150:1` Comprehension Cliff & N-of-1 Illusion:**<br>Unbounded compression shifts the bottleneck to human mental-model maintenance, while daily autocorrelation invalidates naive before/after harness tuning. |

> **Scope & Relation to `Meta-Harness` (`arXiv:2603.28052`):** Specific proportions (`63.0%` `/tmp`, `60%` mid-run appends) belong to one developer's longitudinal corpus (`docs/method.md` §8), whereas the underlying mechanisms (pre-prompt launch ordering, untyped `Esc` multiplexing, vacuous negative assertions, and AR(1) false-positive inflation) are structural properties of current agent harnesses. While outer-loop search (`Meta-Harness`) optimizes harnesses against static benchmark oracles, Akribeia investigates open-world human–harness co-evolution under bounded comprehension and noisy dual feedback ($\hat{y} = y^* + \varepsilon$).

---

## 2. Active Hypothesis Proposals: The Forward Research Agenda

Each empirical failure mode above motivates a preregistered, falsifiable architectural hypothesis ([`claims/hypotheses.toml`](claims/hypotheses.toml), [`experiments/experiments.toml`](experiments/experiments.toml)). Every proposal locks its mechanism, experimental schedule, and refutation threshold before promotion:

| Proposal | Core Hypothesis & Proposed Interaction Primitive | Experimental Design | Explicit Falsifier (What Proves Us Wrong) |
| :--- | :--- | :--- | :--- |
| **Proposal I (`H-018`)**<br>*Comprehension-Preserving Autonomy* | Pairing a `<30s` pre-flight boundary freeze (workspace identity, allowed/forbidden data sources, frozen assumptions) with dual-track `delivery/` (concise binary decision brief) vs. `audit/` (anchored evidence trail) exit separation curbs `150:1` comprehension debt. | `EXP-0020`: `10` seeded alternating pairs (`20` high-autonomy `>=50`-turn sessions; reference prototype in `comprehension_gate.py`). | Less than `50%` reduction in post-run multi-turn human repair cascades, or `>15%` increase in prompt tokens per completed session. |
| **Proposal II (`H-019`)**<br>*Typed Streaming-Intent Channels* | Splitting linear chat's single `Esc + message` interrupt into two typed interaction primitives — **non-destructive in-flight context append** vs. **corrective rollback halt** — resolves channel multiplexing (`F-007`) and makes human–agent friction directly observable. | `EXP-0021`: `20` interactive sessions (`>=10` turns) + blind `20`-event human calibration across 4 sensitivity regimes. | Blind human agreement stays below **Cohen's $\kappa = 0.60$**, or mid-stream context appends still force full stream restarts on `>50%` of events. |
| **Proposal III (`H-006` / `H-001`)**<br>*Prompt-vs-Schema Leverage Crossover* | Tests our contested early prompt-leverage hypothesis (`H-006`) against deterministic control descent: discourse shaping (`H-001` closure rule) stays viable in prompt prose, whereas structural and pre-session invariants require schema/hook enforcement (`LIT-003`, `F-008`). | `EXP-0006` & `EXP-0011`: `5` paired rule-layer vs. schema/code interventions (`effect_size_per_1k_prompt_tokens`) + seeded `ABAB` closure-fragment ablation. | Extension/schema changes beat prompt edits in median effect at equal token cost across `5` pairs (refuting `H-006`), or toggling `H-001` fails to beat phase variation. |
| **Proposal IV (`H-020`)**<br>*Darwinian TTL Rule Selection* | Assigning every candidate rule, skill, or memory module a mandatory `20`-session randomized alternating trial **Time-to-Live (TTL)** — with automatic retirement upon failing paired sign-flip permutation ($\alpha = 0.05$) — prevents the monotonic context bloat of additive agent memory systems. | `EXP-0022`: `3` consecutive `10`-pair candidate trials (`>=60` sessions / `90`-day horizon via `nof1_experiment.py`). | Cumulative Turn-1 payload grows `>15%` over `90` days without a `>=20%` relative tool-error drop, or automatic retirements worsen named-project error rate by `>1.5 pp`. |

---

## 3. Published Empirical Studies & Falsification Register (`reports/`)

All measurements, negative results, and confounds are published in [`reports/`](reports/) and verified against machine-checked ledgers (`51` claims, `22` experiments, `35` mapped changes):

1. **[`reports/2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md)** — *`150:1` Autonomy Micro-Mechanisms (`M1–M5`) & Blind `20`-Session Human Calibration (`EXP-0018`, 4-regime sensitivity envelope $\kappa \in [0.10, 0.40]$).*
2. **[`reports/2026-12-12-longitudinal-evolution-study.md`](reports/2026-12-12-longitudinal-evolution-study.md)** — *Stage IV Longitudinal Quasi-Experiment (`edit` `7.21% → 0.81%`, `-57.1%` tokens/session, `94.06%` cache hit) & Markdown `/tmp` Ban Refutation (`F-008`).*
3. **[`reports/2026-11-27-cross-runtime-study.md`](reports/2026-11-27-cross-runtime-study.md) & [`reports/2026-11-24-empirical-trace-study.md`](reports/2026-11-24-empirical-trace-study.md)** — *Cross-Runtime Structural Regularities (`OMP` vs. `Claude Code`, `1,077` sessions: `70.8%` tool-output context share, 5–6× lower structured ACI failure rate, `97.6%` Chinese lexical friction cues).*
4. **[`reports/2026-11-24-nof1-power-study.md`](reports/2026-11-24-nof1-power-study.md)** — *N-of-1 AR(1) Serial Dependence & Statistical Power (`41.6%` naive `AB` false positives vs. `5.6%` under seeded alternating paired permutation).*
5. **[`reports/falsification-register.md`](reports/falsification-register.md)** — *Continuous Falsification Register (`F-001`–`F-008`): permanent public archive of refuted mechanisms and heuristics.*

---

## 4. Theoretical Monograph Index (`docs/`)

- **[`docs/co-evolution.md`](docs/co-evolution.md)** — Master research charter: closed-exam vs. open-world collaboration, dual human–AI observation error (Aristotle's *akribeia* and the geometric circle tolerance analogy), and the four-stage *Hypothesis → Corpus Proof → Reference Prototype → Falsification Back-Feed* workflow.
- **[`docs/theory.md`](docs/theory.md) & [`docs/taxonomy.md`](docs/taxonomy.md)** — Four-element harness definition (`LIT-001`), six-factor system framing (`LIT-002`), six-tier evidence hierarchy, sensitivity bounds, and backward `edge · fault · mode` fault localization (`LIT-007`).
- **[`docs/program.md`](docs/program.md), [`docs/method.md`](docs/method.md), [`docs/prior-art.md`](docs/prior-art.md), [`docs/playground.md`](docs/playground.md)** — Active hypothesis roadmap, preregistration & promotion schemas, eight threats to validity, and synthesis of 15 prior evaluation, ledger, N-of-1, and optimization frameworks.

---

## 5. Artifact Reproducibility & Reference Prototypes (`scripts/`)

Every ledger invariant, statistical simulation, and proposed control primitive is accompanied by a zero-dependency **Python 3.12+ standard-library** script (`dependencies = []`) for immediate verification:

```bash
# Run all 25 oracle & unit tests (< 0.3s) + fail-closed ledger audit (51 claims, 35/35 mapped 100%)
python3 -m unittest discover -s tests -v
python3 scripts/akribeia.py audit --selftest && python3 scripts/akribeia.py audit

# Reproduce N-of-1 AR(1) power simulation (41.6% -> 5.6% FP) & paired sign-flip permutation test
python3 scripts/akribeia.py power --seed 42 --trials 1000 --markdown
python3 scripts/akribeia.py experiment analyze --input examples/demo-experiments/paired_ab_demo.json --markdown

# Exercise reference mechanisms for Proposals I & III (anti-vacuous wire gate + dual-track comprehension gate)
python3 scripts/akribeia.py gate --contract contracts/example-harness-contract.toml \
                                 --payload examples/demo-payloads/anthropic_dead_extension.json   # exits 1 (blocks vacuous pass)
python3 scripts/akribeia.py contract --mode exit --delivery examples/demo-contracts/delivery_bad_hedged.md \
                                                 --audit examples/demo-contracts/audit_good.md     # exits 1 (blocks hedged non-verdict)
```

---

## Etymology & Selected References

*Akribeia* (Ancient Greek ἀκρίβεια: *exactness calibrated to the nature of the inquiry*, Aristotle *Nicomachean Ethics* I.3, 1094b12–27): neither stochastic agent runs nor rapid human judgments are zero-error truth, so every hypothesis must state how it can fail and every refutation stays on the record.

**Core literature (`claims/literature.toml`):** Macedo (2026, `arXiv:2606.10106`), Lee, Khattab, Finn et al. *Meta-Harness* (2026, `arXiv:2603.28052`), Raj et al. (2026, `arXiv:2607.28802`), Gu (2026, `arXiv:2605.26112`), Pan et al. (2026, `arXiv:2603.25723`), Ren et al. (2026, `arXiv:2607.13104`), Cemri et al. (2025, `arXiv:2503.13657`), Yang et al. *SWE-agent* (2024), Xia et al. *Agentless* (2024), METR (2024), Liu et al. *Lost in the Middle* (2024), Khattab et al. *DSPy* (2023), Horvitz (1999).

## License

MIT. See [`LICENSE`](LICENSE).
