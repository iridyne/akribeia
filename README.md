# Akribeia (ἀκρίβεια)

[![validate](https://github.com/iridyne/akribeia/actions/workflows/validate.yml/badge.svg)](https://github.com/iridyne/akribeia/actions/workflows/validate.yml)
![Corpus: 1,104 Real Sessions](https://img.shields.io/badge/corpus-1%2C104%20sessions%20%C2%B7%2024.58B%20tokens-0969da)
![Python 3.12+ Stdlib Prototype](https://img.shields.io/badge/prototype-python%203.12%2B%20stdlib%20(0%20deps)-16a34a)
[![License: MIT](https://img.shields.io/badge/license-MIT-black)](LICENSE)

**Why Benchmark-Era Agent Harness Assumptions Collapse in Real Longitudinal Human–AI Collaboration.**  
*An empirical study, machine-checked falsification ledger, and minimal reference prototype across `1,104` real coding and research sessions (`131,687` tool calls, `24.58B` prompt tokens).*

<p align="center">
  <img src="docs/assets/co-evolution-model.svg" alt="Akribeia Meta-Level Research Framework: Three Shattered Benchmark Assumptions and Empirical Laws" width="100%">
</p>

---

## Abstract & Core Thesis

Most agent architectures and optimization studies (`SWE-bench`, `Terminal-Bench`, outer-loop prompt search) model an **"Unmanned Closed Exam"**:
1. the human provides a clean, static specification at Turn 1 inside an initialized repository;
2. adding scaffolding (rules, skills, prompt rewriters, MCP tool servers) monotonically improves capability; and
3. longer autonomous execution saves human effort, while harness changes can be judged by pre-written unit tests or simple before/after comparisons.

**Akribeia** is a **meta-level research prototype** — not a commercial SaaS product or daily CLI utility — created to test those assumptions against **multi-month, real-world human–agent co-work** where no pre-written test oracle exists. Across **`1,104` longitudinal sessions** (`1,031` OMP + `73` Claude Code, `24.58B` prompt tokens, zero raw prompts or private paths exported), all three closed-exam assumptions failed systematically:

| Closed-Exam Benchmark Assumption | What `1,104` Real Human–Agent Sessions Actually Showed | Empirical Law & Reference Prototype Mechanism |
| :--- | :--- | :--- |
| **Assumption 1:**<br>*"Human intent is static at $t=0$ inside a clean repo."* | **`63.0%–78.1%`** of exploratory runs launched in rootless `/tmp` directories (`2.16×` higher tool failure rate), and Markdown prompt bans failed (`F-008`) because launch precedes prompt assembly. In blind `20`-session human calibration ($\kappa = 0.30$, sensitivity band `[0.10, 0.40] < 0.60`), **`60%` of non-lexical `Esc` aborts were mid-stream additive context appends**, not error repairs (`F-007`). | **Law 1 — Streaming Intent & Entry Inertia:**<br>Linear chat conflates *concurrent context appends* with *corrective halts*, and pre-session habits require structural entry contracts (`scripts/comprehension_gate.py --mode entry`). |
| **Assumption 2:**<br>*"Adding rules, plugins, and MCP tools monotonically helps."* | Wire-payload forensics falsified `8` popular practices ([`falsification-register.md`](reports/falsification-register.md)): a "token-saving" prompt rewriter **added `+9,667` Turn-1 chars** (`F-001`), a global 171-tool MCP mount imposed a **`+61.8%` (`+60,223`-char) Turn-1 tax** (`F-002`), `392 KB` nag extensions false-blocked valid SSH work (`F-003`), and `6` dead extensions passed unpaired negative checks **vacuously** (`F-004`). Conversely, **subtractive pruning + deterministic ACI schema alignment (`sloppy → hashline`)** cut `edit` failures **`8.9×` (`7.21% → 0.81%`)** and cut tokens/completed session by **`-57.1%` (`28.55M → 12.24M`)**. | **Law 2 — Additive Decay & Control Descent:**<br>Prompt prose decays under context entropy; durable gains come from **deleting scaffolding** and descending invariants into zero-token schemas and positive-witness wire gates (`scripts/payload_gate.py`). |
| **Assumption 3:**<br>*"400-turn autonomy saves effort, and before/after vibes prove gains."* | Dissecting a `465`-turn sprint (`1,786`-turn parent trajectory, **`149.9:1` internal-reasoning-to-visible-output compression**) exposed five **comprehension-debt** collapses (`M1–M5`), including cross-source data contamination, `26,000`-word mixed dumps, and coined hedged evasions (`可信-不能判定`). Meanwhile, Monte Carlo modeling ($\rho = 0.7, N = 40$) proved single-developer task autocorrelation inflates naive `Before/After` false positives to **`41.6%` (`8×` nominal $\alpha = 0.05$)** (`F-005`). | **Law 3 — The `150:1` Comprehension Cliff & N-of-1 Illusion:**<br>High autonomy requires dual-track `delivery/` vs. `audit/` exit separation (`comprehension_gate.py --mode exit`), and single-user tuning requires seeded alternating paired permutation (`5.6%` FP, `78.3%` power; `nof1_experiment.py`). |

> **Relation to `Meta-Harness` (`arXiv:2603.28052`):** Automated outer-loop harness search demonstrates why agent optimizers need raw filesystem traces rather than scalar scores on static benchmarks. Akribeia investigates the complementary open-world regime where **a real human with bounded comprehension bandwidth and noisy feedback ($\hat{y} = y^* + \varepsilon$) co-evolves with the harness over months**.

---

## Primary Research Findings & Reports

All empirical claims, negative results, and methodological confounds are published as standalone studies in [`reports/`](reports/) and cross-checked against machine-readable TOML ledgers (`49` claims, `20` preregistered/completed experiments, `33` mapped changes):

1. **[`reports/2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md) — *`150:1` Autonomy Micro-Mechanisms & Blind Human Calibration***
   - Traces how `1.23M` internal reasoning characters compressed into `8.2K` visible characters across `465` turns generate five localized interaction-edge failures (`M1` uncontracted launch, `M2` cross-source provenance contamination, `M3` raw-container vs. rendered-output mismatch, `M4` coined hedged non-verdicts & parametric-memory guessing, `M5` `26k`-word audience-conflated exit dumps).
   - Reports the blind `20`-session stratified human calibration (`EXP-0018`) across a 4-regime error-aware sensitivity envelope ($\kappa \in [0.1000, 0.4000]$), demonstrating both **linear-chat channel multiplexing** (`60%` of `Esc` aborts are mid-run appends) and the **context–bandwidth observer trade-off** (`~5%–15%` human rapid-labeling noise under 1-line snippet compression).
2. **[`reports/2026-12-12-longitudinal-evolution-study.md`](reports/2026-12-12-longitudinal-evolution-study.md) — *Stage IV Longitudinal Quasi-Experiment & Text-Rule Decay***
   - Evaluates live post-simplification telemetry (`edit` failures `7.21% → 0.81%`, prompt tokens per completed session `28.55M → 12.24M`, pooled cache hit rate `90.11% → 94.06%`, emergency context shakes `17.69% → 7.53%`), while explicitly bounding bundled before/after confounds and refuting pure Markdown `/tmp` prohibitions (`H-017` / `F-008`).
3. **[`reports/2026-11-27-cross-runtime-study.md`](reports/2026-11-27-cross-runtime-study.md) & [`reports/2026-11-24-empirical-trace-study.md`](reports/2026-11-24-empirical-trace-study.md) — *Cross-Runtime Structural Regularities (`OMP` vs. `Claude Code`)***
   - Establishes across `1,077` sessions that tool outputs dominate context (`70.8%` of characters vs. `2.3%` user prompts), structured file/search tools fail **5–6× less** than raw shell `bash` (`1.5%–1.9%` vs. `9.1%–11.0%`), missing project identity hurts reliability across *both* runtimes, and `97.6%` (`207 / 212`) of explicit lexical friction cues in this bilingual workflow are Chinese.
4. **[`reports/2026-11-24-nof1-power-study.md`](reports/2026-11-24-nof1-power-study.md) — *N-of-1 Serial Dependence & Statistical Power (`seed=42`, `1,000` Trials/Cell)***
   - Proves why single-developer evaluation breaks standard i.i.d. testing (`41.6%` Type I error in `AB`, `35.3%` in `ABAB` at $\rho = 0.7, N = 40$) and validates seeded balanced alternating paired sign-flip permutation (`5.6%` Type I error, `78.3%` power at $N = 40$, `97.2%` at $N = 80$).
5. **[`reports/falsification-register.md`](reports/falsification-register.md) — *Continuous Falsification Register (`F-001`–`F-008`)***
   - Preserves every popular mechanism or evaluation habit tested and refuted during this research program so neither future sessions nor readers re-adopt them.

---

## Epistemological Framework & Reading Map

The theoretical architecture is documented across seven focused monographs in [`docs/`](docs/):

- **[`docs/co-evolution.md`](docs/co-evolution.md) — *Master Research Charter***: Closed-exam vs. open-world collaboration, the three empirical laws, dual human–AI observation error (Aristotle's *akribeia* and the geometric circle tolerance analogy), and the four-stage *Hypothesis → Corpus Proof → Minimal Prototype → Falsification Back-Feed* research method.
- **[`docs/theory.md`](docs/theory.md)** — Four-element harness definition (`LIT-001`), six-factor system framing (`LIT-002`), bounded/negative scaffolding variance (`LIT-004`–`LIT-006`), six-tier evidence hierarchy, and sensitivity bounds under dual fallibility.
- **[`docs/taxonomy.md`](docs/taxonomy.md)** — Interaction-centric fault attribution (`edge · fault · mode`, `LIT-007`): tracing backward to the earliest unrecoverable failure rather than patching downstream symptoms.
- **[`docs/method.md`](docs/method.md) & [`docs/program.md`](docs/program.md)** — Preregistration schemas, promotion/rollback rules, eight threats to validity, and active open hypotheses (`H-001`–`H-018`).
- **[`docs/prior-art.md`](docs/prior-art.md) & [`docs/playground.md`](docs/playground.md)** — Critical synthesis of 15 prior evaluation, research-ledger, N-of-1, and prompt-optimization frameworks, plus privacy-safe single-developer arena norms (`D-005`).

---

## Reproducing the Evidence & Minimal Reference Prototypes

In keeping with `docs/co-evolution.md` (*code exists strictly as a minimal epistemic instrument, never as framework bloat*), the Python 3.12+ scripts in [`scripts/`](scripts/) require **zero third-party packages (`dependencies = []`)** and exist solely to verify ledger integrity, reproduce the empirical analyses, and demonstrate reference mechanisms for the three laws:

| Research Instrument / Reference Prototype | Purpose in the Study | Reproduction Command |
| :--- | :--- | :--- |
| **`scripts/audit.py` & `scripts/report.py`** | Validates `100%` claim-to-change mapping, cross-references, oracle `--selftest`, and secret/home-path hygiene across ledgers | `python3 scripts/akribeia.py audit --selftest && python3 scripts/akribeia.py audit` |
| **`scripts/analyze_traces.py`** | Privacy-safe structural trace parser for `OMP`, `Claude Code`, and `OpenAI Codex CLI` JSONL logs with bootstrap 95% CIs | `python3 scripts/akribeia.py trace examples/demo-sessions --markdown` |
| **`scripts/nof1_power.py` & `nof1_experiment.py`** | Reproduces the `41.6% → 5.6%` AR(1) Monte Carlo study and executes seeded paired sign-flip permutation tests | `python3 scripts/akribeia.py power --seed 42 --trials 1000 --markdown`<br>`python3 scripts/akribeia.py experiment analyze --input examples/demo-experiments/paired_ab_demo.json --markdown` |
| **`scripts/payload_gate.py`** | Reference mechanism for **Law 2**: wire-payload verification (`Anthropic` / `OpenAI` / `OMP`), `requires_witness` anti-vacuous guard, cache `SHA-256`, MCP `tool_budget` | `python3 scripts/akribeia.py gate --contract contracts/example-harness-contract.toml --payload examples/demo-payloads/anthropic_dead_extension.json` *(exits 1, blocking vacuous pass)* |
| **`scripts/comprehension_gate.py`** | Reference mechanism for **Laws 1 & 3**: pre-flight entry contract check (blocking `/tmp` & unfrozen sources) and dual-track `delivery/` vs. `audit/` exit check (blocking hedged non-verdicts) | `python3 scripts/akribeia.py contract --selftest`<br>`python3 scripts/akribeia.py contract --mode exit --delivery examples/demo-contracts/delivery_bad_hedged.md --audit examples/demo-contracts/audit_good.md` *(exits 1)* |

Run the complete `25`-test zero-dependency verification suite in `< 0.3s`:

```bash
python3 -m unittest discover -s tests -v
```

---

## Etymology & Core Literature Anchors

*Akribeia* (Ancient Greek ἀκρίβεια: *exactness calibrated to the nature of the subject*, Aristotle *Nicomachean Ethics* I.3, 1094b12–27) expresses the epistemological commitment of this study: neither stochastic agent trajectories nor rapid human judgments are zero-error Platonic truth, so progress proceeds by bounding observation error honestly and shaving off falsified practices.

**Selected literature anchors (`claims/literature.toml`):** Macedo (2026, `arXiv:2606.10106`), Lee, Khattab, Finn et al. *Meta-Harness* (2026, `arXiv:2603.28052`), Raj et al. (2026, `arXiv:2607.28802`), Gu (2026, `arXiv:2605.26112`), Pan et al. (2026, `arXiv:2603.25723`), Ren et al. (2026, `arXiv:2607.13104`), Cemri et al. *Why Do Multi-Agent LLM Systems Fail?* (2025, `arXiv:2503.13657`), Yang et al. *SWE-agent* (2024), Xia et al. *Agentless* (2024), METR (2024), Liu et al. *Lost in the Middle* (2024), Khattab et al. *DSPy* (2023), Horvitz (1999).

## License

MIT. See [`LICENSE`](LICENSE).
