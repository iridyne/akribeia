# Akribeia (ἀκρίβεια)

<p>
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> &nbsp;|&nbsp;
  <a href="https://github.com/iridyne/akribeia/actions/workflows/validate.yml"><img src="https://github.com/iridyne/akribeia/actions/workflows/validate.yml/badge.svg" alt="validate"/></a>
  <img src="https://img.shields.io/badge/corpus-1%2C104%20sessions%20%C2%B7%2024.58B%20tokens-0969da" alt="Corpus: 1,104 Real Sessions"/>
  <img src="https://img.shields.io/badge/python-3.12%2B%20stdlib%20(0%20deps)-16a34a" alt="Python 3.12+ Stdlib"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-black" alt="License: MIT"/></a>
</p>

**Why Benchmark-Era Agent Harness Assumptions Collapse in Real Longitudinal Human–AI Collaboration.**  
*An empirical trace study, machine-checked falsification ledger, and zero-dependency reference prototype across `1,104` coding and research sessions (`131,687` tool calls, `24.58B` prompt tokens).*

<p align="center">
  <img src="docs/assets/co-evolution-model.svg" alt="Akribeia Research Framework: Three Closed-Exam Benchmark Assumptions vs. Longitudinal Empirical Findings" width="100%">
</p>

---

## Abstract & Core Thesis

Most agent benchmarks and automated harness optimizers (`SWE-bench`, `Terminal-Bench`, outer-loop prompt search) assume a **closed-exam setting**:
1. a clean, complete specification is given at Turn 1 inside an initialized repository;
2. adding scaffolding (rules, skills, prompt rewriters, MCP tool servers) monotonically improves performance; and
3. multi-hundred-turn autonomy reduces human effort, while harness edits can be evaluated by pre-written test oracles or naive before/after comparisons.

**Akribeia** tests those three assumptions against **multi-month, open-world human–agent collaboration** where no pre-written test oracle exists (`1,031` OMP + `73` Claude Code sessions, single-developer N-of-1 longitudinal arena). All three assumptions failed systematically:

| Closed-Exam Benchmark Assumption | Longitudinal & Blind-Calibrated Reality (`1,104` Sessions) | Empirical Finding & Reference Mechanism |
| :--- | :--- | :--- |
| **Assumption 1:**<br>*"Human intent is static at $t=0$ inside a clean repo."* | **`63.0%–78.1%`** of exploratory runs launched in rootless `/tmp` directories (`2.16×` higher tool failure rate), and written Markdown bans failed (`F-008`) because directory selection precedes prompt assembly. In blind `20`-session human calibration ($\kappa = 0.30$, sensitivity band `[0.10, 0.40] < 0.60`), **`60%` of non-lexical `Esc` aborts were mid-stream context appends**, not error repairs (`F-007`). | **Finding 1 — Streaming Intent & Entry Inertia:**<br>Linear chat conflates *concurrent context appends* with *corrective halts*, and pre-session habits require structural entry contracts (`scripts/comprehension_gate.py --mode entry`). |
| **Assumption 2:**<br>*"Adding rules, plugins, and MCP tools monotonically helps."* | Wire-payload forensics falsified `8` widespread practices ([`falsification-register.md`](reports/falsification-register.md)): a "token-saving" prompt rewriter **added `+9,667` Turn-1 chars** (`F-001`), a global 171-tool MCP mount imposed a **`+61.8%` (`+60,223`-char) Turn-1 tax** (`F-002`), `392 KB` nag extensions false-blocked valid SSH work (`F-003`), and `6` dead extensions passed unpaired negative checks **vacuously** (`F-004`). Conversely, **subtractive pruning + `hashline` ACI alignment** cut `edit` failures **`8.9×` (`7.21% → 0.81%`)** and cut tokens/completed session by **`-57.1%` (`28.55M → 12.24M`)**. | **Finding 2 — Additive Decay & Control Descent:**<br>Prompt prose decays under context entropy; durable gains come from **deleting scaffolding** and moving invariants into tool schemas and positive-witness wire gates (`scripts/payload_gate.py`). |
| **Assumption 3:**<br>*"400-turn autonomy saves effort, and before/after vibes prove gains."* | Dissecting a `465`-turn sprint (`1,786`-turn parent run, **`149.9:1` internal-reasoning-to-visible-output compression**) exposed five **comprehension-debt** collapses (`M1–M5`), including cross-source data contamination, `26,000`-word mixed dumps, and coined hedged evasions (`可信-不能判定`). Meanwhile, Monte Carlo modeling ($\rho = 0.7, N = 40$) proved single-developer task autocorrelation inflates naive `Before/After` false positives to **`41.6%` (`8×` nominal $\alpha = 0.05$)** (`F-005`). | **Finding 3 — The `150:1` Comprehension Cliff & N-of-1 Illusion:**<br>High autonomy requires dual-track `delivery/` vs. `audit/` exit separation (`comprehension_gate.py --mode exit`), and single-user tuning requires seeded alternating paired permutation (`5.6%` FP, `78.3%` power; `nof1_experiment.py`). |

> **Scope & Relation to `Meta-Harness` (`arXiv:2603.28052`):** Quantitative proportions (`63.0%` `/tmp`, `60%` mid-run appends) are scoped to one developer's longitudinal corpus (`docs/method.md` §8), whereas the underlying mechanisms (pre-prompt launch ordering, untyped `Esc` multiplexing, vacuous negative assertions, and AR(1) false-positive inflation) are structural properties of current agent harnesses. While outer-loop search (`Meta-Harness`) optimizes harnesses against static benchmark oracles, Akribeia addresses open-world human–harness co-evolution under bounded comprehension and noisy feedback ($\hat{y} = y^* + \varepsilon$).

---

## Empirical Studies & Falsification Register

All measurements, negative results, and methodological confounds are published in [`reports/`](reports/) and verified against machine-checked TOML ledgers (`49` claims, `20` experiments, `34` mapped changes):

1. **[`reports/2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md) — *`150:1` Autonomy Micro-Mechanisms & Blind Human Calibration***
   - Localizes five interaction-edge breakdowns across `1.23M` reasoning characters compressed into `8.2K` visible characters (`M1` uncontracted launch, `M2` cross-source provenance mixing, `M3` raw-container vs. rendered-output mismatch, `M4` coined hedged non-verdicts & parametric-memory guessing, `M5` `26k`-word mixed-audience dumps).
   - Evaluates blind `20`-session stratified human calibration (`EXP-0018`) across a 4-regime sensitivity envelope ($\kappa \in [0.1000, 0.4000]$), exposing both linear-chat channel multiplexing and `~5%–15%` human rapid-labeling noise under 1-line snippet compression.
2. **[`reports/2026-12-12-longitudinal-evolution-study.md`](reports/2026-12-12-longitudinal-evolution-study.md) — *Stage IV Longitudinal Quasi-Experiment & Text-Rule Decay***
   - Compares pre- and post-simplification telemetry (`edit` failures `7.21% → 0.81%`, tokens/completed session `28.55M → 12.24M`, cache hit rate `90.11% → 94.06%`, context shakes `17.69% → 7.53%`), explicitly bounding bundled before/after confounds and refuting Markdown-only `/tmp` bans (`H-017` / `F-008`).
3. **[`reports/2026-11-27-cross-runtime-study.md`](reports/2026-11-27-cross-runtime-study.md) & [`reports/2026-11-24-empirical-trace-study.md`](reports/2026-11-24-empirical-trace-study.md) — *Cross-Runtime Regularities (`OMP` vs. `Claude Code`)***
   - Shows across `1,077` sessions that tool outputs dominate context (`70.8%` of chars vs. `2.3%` user prompts), structured `read`/`grep` tools fail **5–6× less** than raw `bash` (`1.5%–1.9%` vs. `9.1%–11.0%`), rootless launches degrade reliability in both runtimes, and `97.6%` (`207 / 212`) of explicit lexical friction cues in this bilingual corpus are Chinese.
4. **[`reports/2026-11-24-nof1-power-study.md`](reports/2026-11-24-nof1-power-study.md) — *N-of-1 Serial Dependence & Statistical Power (`seed=42`, `1,000` Trials/Cell)***
   - Quantifies Type I error inflation under single-developer autocorrelation (`41.6%` in `AB`, `35.3%` in `ABAB` at $\rho = 0.7, N = 40$) vs. seeded alternating paired sign-flip permutation (`5.6%` FP, `78.3%` power at $N = 40$, `97.2%` at $N = 80$).
5. **[`reports/falsification-register.md`](reports/falsification-register.md) — *Continuous Falsification Register (`F-001`–`F-008`)***
   - Archives every refuted mechanism, heuristic, and evaluation habit with its exact measurements and rollback record.

---

## Theoretical Framework (`docs/`)

- **[`docs/co-evolution.md`](docs/co-evolution.md)** — Master research charter: closed-exam vs. open-world collaboration, dual human–AI observation error (Aristotle's *akribeia* and the geometric circle tolerance analogy), and the four-stage *Hypothesis → Corpus Proof → Reference Prototype → Falsification Back-Feed* workflow.
- **[`docs/theory.md`](docs/theory.md) & [`docs/taxonomy.md`](docs/taxonomy.md)** — Four-element harness definition (`LIT-001`), six-factor system framing (`LIT-002`), six-tier evidence hierarchy, sensitivity bounds, and backward `edge · fault · mode` attribution (`LIT-007`).
- **[`docs/method.md`](docs/method.md), [`docs/program.md`](docs/program.md), [`docs/prior-art.md`](docs/prior-art.md), [`docs/playground.md`](docs/playground.md)** — Ledger schemas, promotion gates, eight threats to validity, open hypotheses (`H-001`–`H-018`), and critical review of 15 prior frameworks.

---

## Reproducible Instruments & Reference Prototypes (`scripts/`)

All verification, trace-parsing, power-simulation, and reference gate scripts use the **Python 3.12+ standard library only (`dependencies = []`)**:

| Module | Role | Reproduction Command |
| :--- | :--- | :--- |
| **`audit.py` & `report.py`** | Validates `100%` claim-to-change mapping, cross-references, oracle `--selftest`, and secret/home-path hygiene | `python3 scripts/akribeia.py audit --selftest && python3 scripts/akribeia.py audit` |
| **`analyze_traces.py`** | Privacy-safe structural trace parser for `OMP`, `Claude Code`, and `OpenAI Codex CLI` JSONL logs (`0` raw prompts emitted) | `python3 scripts/akribeia.py trace examples/demo-sessions --markdown` |
| **`nof1_power.py` & `nof1_experiment.py`** | Reproduces the `41.6% → 5.6%` AR(1) Monte Carlo study and evaluates seeded paired sign-flip permutation tests | `python3 scripts/akribeia.py power --seed 42 --trials 1000 --markdown`<br>`python3 scripts/akribeia.py experiment analyze --input examples/demo-experiments/paired_ab_demo.json --markdown` |
| **`payload_gate.py`** | Reference mechanism for **Finding 2**: `Anthropic` / `OpenAI` / `OMP` wire-payload gate, `requires_witness` anti-vacuous guard, cache `SHA-256`, MCP `tool_budget` | `python3 scripts/akribeia.py gate --contract contracts/example-harness-contract.toml --payload examples/demo-payloads/anthropic_dead_extension.json` *(exits 1)* |
| **`comprehension_gate.py`** | Reference mechanism for **Findings 1 & 3**: pre-flight entry contract check (blocking `/tmp` & unfrozen sources) and dual-track `delivery/` vs. `audit/` exit check | `python3 scripts/akribeia.py contract --selftest`<br>`python3 scripts/akribeia.py contract --mode exit --delivery examples/demo-contracts/delivery_bad_hedged.md --audit examples/demo-contracts/audit_good.md` *(exits 1)* |

Run the full `25`-test verification suite (`< 0.3s`):

```bash
python3 -m unittest discover -s tests -v
```

---

## Etymology & Selected References

*Akribeia* (Ancient Greek ἀκρίβεια: *exactness calibrated to the nature of the inquiry*, Aristotle *Nicomachean Ethics* I.3, 1094b12–27): neither stochastic agent runs nor rapid human judgments are zero-error truth, so claims require concrete witnesses and negative results stay in the ledger.

**Core literature (`claims/literature.toml`):** Macedo (2026, `arXiv:2606.10106`), Lee, Khattab, Finn et al. *Meta-Harness* (2026, `arXiv:2603.28052`), Raj et al. (2026, `arXiv:2607.28802`), Gu (2026, `arXiv:2605.26112`), Pan et al. (2026, `arXiv:2603.25723`), Ren et al. (2026, `arXiv:2607.13104`), Cemri et al. (2025, `arXiv:2503.13657`), Yang et al. *SWE-agent* (2024), Xia et al. *Agentless* (2024), METR (2024), Liu et al. *Lost in the Middle* (2024), Khattab et al. *DSPy* (2023), Horvitz (1999).

## License

MIT. See [`LICENSE`](LICENSE).
