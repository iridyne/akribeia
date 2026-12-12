# Akribeia (ἀκρίβεια)

[![validate](https://github.com/iridyne/akribeia/actions/workflows/validate.yml/badge.svg)](https://github.com/iridyne/akribeia/actions/workflows/validate.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776ab)
![Zero runtime dependencies](https://img.shields.io/badge/dependencies-zero%20runtime-16a34a)
[![License: MIT](https://img.shields.io/badge/license-MIT-black)](LICENSE)

**A theoretical and empirical research prototype for meta-level human–AI co-evolution in long-horizon agent collaboration.**  
*Every interaction hypothesis names its falsifier; every refuted belief stays in the public ledger.*

<p align="center">
  <img src="docs/assets/co-evolution-model.svg" alt="Akribeia Meta-Level Human-AI Co-Evolution and Epistemic Verification Architecture" width="100%">
</p>

---

## The Question: How Should Humans and Autonomous Agents Co-Evolve After ChatGPT?

In single-turn chat, friction was ephemeral and "prompt engineering" ran on unverified vibes. Once coding and research agents (`Claude Code`, `OpenAI Codex CLI`, `OMP`) execute **hundreds of autonomous turns per prompt**, collaboration routinely collapses at two opposite extremes:

1. **Micro-steered scrolling chat**, where human corrections evaporate at session end and the human acts as a lossy manual router repeating context; or
2. **Unbounded "outsourced contractor" autonomy**, where `100:1` to `150:1` reasoning-to-output compression outpaces human cognitive bandwidth — creating **comprehension debt** (loss of causal mental model over frozen assumptions and crossed data boundaries) and **approval numbness** (rubber-stamping `20,000`-word dumps or silent vacuous green checks).

**Akribeia** investigates a third regime — **Dual-Layer Co-Construction & Comprehension-Preserving Autonomy**:
- At the **surface layer**, human and agent co-produce domain work; at the **meta layer**, they treat their lived stream of `1,100+` real sessions as a **negative-feedback engine** to test, promote, or falsify collaboration protocols.
- Following Aristotle's *akribeia* (*Nicomachean Ethics* I.3 — demanding the exact rigor a noisy medium permits without pretending zero error is reachable), **neither agent telemetry nor human judgment is treated as a noiseless oracle** ($\hat{y} = y^* + \varepsilon$). Progress operates asymptotically by **detecting out-of-roundness and shaving off gross eccentricities** through preregistered falsification.

> **Relation to automated outer-loop harness search (`Meta-Harness`, `arXiv:2603.28052`):** Outer-loop search shows why optimizers need raw trace filesystems rather than compressed scalar scores. Akribeia addresses the complementary human-in-the-loop half: **asymptotic dual-fallibility governance**, wire-delivery & positive-witness verification, N-of-1 autocorrelation control (`41.6% → 5.6%` false positives), and human sovereignty over acceptance.

---

## Six Counter-Intuitive Findings from `1,104` Real Sessions (`24.58B` Prompt Tokens)

Across **`1,104` longitudinal coding and research sessions** (`1,031` OMP + `73` Claude Code, `131,687` tool calls, zero raw prompts or paths exported), testing popular agent-tuning assumptions against hard falsifiers overturned six widespread habits:

| Popular Agent-Tuning Folklore | What Longitudinal & Blind-Calibrated Evidence Actually Found | Status & Primary Record |
| :--- | :--- | :--- |
| **"Compare two weeks before vs. two weeks after editing your rules."** | Under realistic single-developer AR(1) serial dependence ($\rho = 0.7, N = 40$), naive `Before/After` declares zero-effect changes "significant" **`41.6%`** of the time (`8×` nominal $\alpha = 0.05$). **Seeded Randomized Alternating Paired Permutation** restores false positives to **`5.6%`** while lifting power to **`78.3%`** (`97.2%` at $N = 80$). | **Folklore refuted (`F-005`)**; randomization supported ([`2026-11-24-nof1-power-study.md`](reports/2026-11-24-nof1-power-study.md)) |
| **"Add a token-saving prompt rewriter and mount MCP tool servers globally."** | An upstream "token-saving" prompt-rewriting plugin **increased** Turn-1 wire payloads by **`+6,918` to `+9,667` chars** (`F-001`). Mounting a 171-tool external MCP server globally imposed a **`+61.8%` (`+60,223`-char)** Turn-1 penalty across every unrelated repository (`F-002`). | **Refuted & rolled back** ([`falsification-register.md`](reports/falsification-register.md)) |
| **"Assert `!payload.includes(old_marker)` to prove a rule extension ran."** | When `6` extensions failed silently at startup (`5 / 11` mapped rules missing from the live request), the unpaired negative assertion reported **`true`** vacuously because the component it guarded was dead. | **Outlawed via `requires_witness`** ([`2026-11-23-weekly.md`](reports/2026-11-23-weekly.md)) |
| **"Higher turn autonomy automatically saves human cognitive effort."** | Forensic anatomy of a `465`-turn autonomous sprint (`1,786`-turn parent run, `345.6M` tokens, **`149.9:1` reasoning-to-output compression**) isolated five comprehension-debt breakdowns across **Entry** (unfrozen mock assumptions), **In-Flight** (cross-source provenance mixing), and **Exit** (coined hedged non-verdicts & `26k`-word mixed-audience dumps). | **Micro-mechanisms localized** ([`2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md)) |
| **"Count frustration keywords or `Esc` aborts to measure human–agent friction."** | English detectors missed **`97.6%` (`207 / 212`)** of bilingual friction cues (`F-006`). Furthermore, blind `20`-session stratified human calibration + a 4-regime sensitivity audit **refuted** bilingual lexical + post-abort heuristics (**Cohen's $\kappa = 0.3000$**, envelope `[0.10, 0.40] < 0.60`; `F-007`): **`60%` of non-lexical `Esc` aborts were additive in-flight instruction appends**, not error repairs. | **Refuted on blind human labels** ([`2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md) §3) |
| **"Write stricter Markdown rules (`never run long tasks in /tmp`) to fix bad habits."** | A written global `/tmp` ban left **`63.0%`** ephemeral rootless launches post-reset with **`2.16×` higher tool failure rates** (`9.94%` vs. `4.60%` in named projects; `F-008`). By contrast, deterministic ACI schema alignment (`sloppy → hashline`) cut `edit` failures **`8.9×` (`7.21% → 0.81%`)** and subtractive context governance cut tokens/completed session by **`-57.1%` (`28.55M → 12.24M`)**. | **Text ban refuted (`F-008`)**; longitudinal evolution measured ([`2026-12-12-longitudinal-evolution-study.md`](reports/2026-12-12-longitudinal-evolution-study.md)) |

---

## Theoretical Architecture: Four Pillars

The full theoretical charter lives in [`docs/co-evolution.md`](docs/co-evolution.md) and [`docs/theory.md`](docs/theory.md):

1. **Asymptotic Dual Fallibility & The Context–Bandwidth Conjugate Trade-Off (`docs/co-evolution.md` §1.5):**  
   Like a geometric circle ($x^2 + y^2 = r^2$) that can be defined exactly yet never machined with zero tolerance error, human–AI alignment is an asymptote. Treating human prompts or rapid labels as zero-error truth produces **sycophantic overfitting** (during `EXP-0018`, `77`-second snippet slicing induced a direct human self-slip on a surface negation); treating uncalibrated agent scalars as zero-error truth produces **Goodhart drift**. Akribeia evaluates human calibration across explicit **sensitivity envelopes** and advances via reversible falsification.
2. **Dual-Layer Co-Construction & Comprehension-Preserving Autonomy (`docs/co-evolution.md` §2):**  
   Human cognitive bandwidth is the binding resource. The **human** retains irreducible sovereignty over problem framing, hard invariants, value trade-offs, and claim acceptance; **agent compute** handles externalized state mutation, multi-path search, and trace compression across three fault-lines: **Entry** (intent & project-root identity), **In-Flight** (Turn-1 schema budgets, `150k` entropy caps, typed append vs. halt channels), and **Exit** (separating concise `delivery/` verdicts from `audit/` evidence chains).
3. **Normative Four-Stage Research Discipline (`docs/co-evolution.md` §3):**  
   *Stage I (Falsifiable First-Principles Hypothesis)* → *Stage II (`1,100+` Longitudinal Session Mining & Blind Calibration)* → *Stage III (Minimal Deterministic Crystallization)* → *Stage IV (Longitudinal Evolution & Public Falsification Back-Feed)*. Code is written strictly as a **minimal epistemic instrument** when a check must be mechanical — never ahead of the research question.
4. **Three Epistemic Brakes (`docs/method.md`, `docs/taxonomy.md`):**  
   - **Zero probabilistic LLM judges in the interactive hot path**; uncalibrated heuristics ($\kappa < 0.60$) cannot promote claims.
   - **Positive-witness wire verification & deletion-first governance**: unpaired negative checks are rejected at schema validation, and equal evidence favors deletion over addition.
   - **Backward fault localization**: every incident traces backward to the earliest unrecoverable interaction edge (`edge · fault · mode`) before proposing an intervention.

---

## Minimal Epistemic Instruments (Reproduce in 30 Seconds, Zero Dependencies)

To keep every empirical claim and ledger invariant mechanically auditable without framework bloat, Akribeia ships five pure Python 3.12+ standard-library instruments (`dependencies = []`) behind one CLI (`scripts/akribeia.py`):

### Example: Catching Silent Rule Drops & Refusing a Vacuous Pass (`exit 1`)

```text
$ python3 scripts/payload_gate.py \
    --contract contracts/example-harness-contract.toml \
    --payload examples/demo-payloads/anthropic_dead_extension.json

Akribeia payload gate: FAIL (provider=anthropic, system_sha256=f415869f0b9f)
  [FAIL] rule-closure (must_contain/system): missing literal 'Never end a turn on raw tool output.' in scope=system
  [FAIL] rule-permission-path (must_contain/system): missing literal 'Use the sanctioned read escalation path instead of eval open().' in scope=system
  [OK] tool-read-present (tool_present/tools): present
  [FAIL] no-legacy-placeholder (must_not_contain/any): blocked vacuous pass: witness 'rule-closure' failed (INC-0006 anti-vacuous guard)
```

### Run the Full Verification & Reproduction Suite

```bash
# 1. Full zero-dependency unit test suite (20 tests, < 0.3 s)
python3 -m unittest discover -s tests

# 2. Fail-closed ledger audit (49 claims, 31/31 mapped 100%, secret/path scan + oracle selftest)
python3 scripts/akribeia.py audit --selftest
python3 scripts/akribeia.py audit
python3 scripts/akribeia.py report --check

# 3. Provider-agnostic wire-payload gate (Anthropic, OpenAI, OMP + MCP tool_budget + cache SHA-256)
python3 scripts/payload_gate.py --selftest
python3 scripts/akribeia.py gate --contract contracts/example-harness-contract.toml \
                                 --payload examples/demo-payloads/anthropic_good.json \
                                 --baseline-payload examples/demo-payloads/anthropic_good.json

# 4. Privacy-safe multi-runtime trace telemetry (OMP, Claude Code, OpenAI Codex CLI)
python3 scripts/akribeia.py trace examples/demo-sessions --markdown
python3 scripts/akribeia.py trace examples/demo-sessions-cc --markdown
python3 scripts/akribeia.py trace examples/demo-sessions-codex --markdown

# 5. N-of-1 AR(1) serial-dependence false-positive & statistical power simulation
python3 scripts/akribeia.py power --seed 42 --trials 1000 --markdown
```

### Scope Boundary: What Akribeia Is, and Is Not

- **Is** — a runtime-agnostic (`L0`) theoretical framework, machine-checked falsification ledger, and minimal zero-dependency instrument set for studying long-horizon human–harness–agent co-evolution.
- **Is not** — another agent runtime, a multi-agent orchestrator, a hosted observability SaaS, or a multi-user leaderboard. Every empirical figure is scoped to a single-developer longitudinal N-of-1 arena with confounds stated explicitly (`docs/method.md` §8).

---

## Reading Guide & Repository Map

| Layer | Path | What It Contains |
| :--- | :--- | :--- |
| **Meta-Level Theory** | [`docs/co-evolution.md`](docs/co-evolution.md) | Master charter: asymptotic dual fallibility, comprehension-preserving autonomy, three fault-lines, four-stage research discipline |
| **Epistemic Foundations** | [`docs/theory.md`](docs/theory.md), [`docs/taxonomy.md`](docs/taxonomy.md) | Four-element harness definition, six-factor system framing, six-tier evidence hierarchy, `edge · fault · mode` backward attribution |
| **Experimental Method** | [`docs/method.md`](docs/method.md), [`docs/program.md`](docs/program.md), [`docs/prior-art.md`](docs/prior-art.md) | Promotion/falsification gates, threats to validity, active research program, critical review of 15 prior frameworks |
| **Falsification Ledger** | [`reports/falsification-register.md`](reports/falsification-register.md), [`reports/ledger.md`](reports/ledger.md) | Public record of `F-001`–`F-008` refuted practices + deterministically rendered `49`-claim, `20`-experiment, `31`-change ledger |
| **Empirical Studies** | [`reports/2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md) | `150:1` comprehension-debt micro-mechanism anatomy + blind `20`-session human calibration & 4-regime sensitivity audit |
| | [`reports/2026-12-12-longitudinal-evolution-study.md`](reports/2026-12-12-longitudinal-evolution-study.md) | Stage IV pre/post longitudinal study (`edit` `7.21% → 0.81%`, `-57.1%` tokens/completed session, text-rule decay refutation) |
| | [`reports/2026-11-27-cross-runtime-study.md`](reports/2026-11-27-cross-runtime-study.md), [`reports/2026-11-24-empirical-trace-study.md`](reports/2026-11-24-empirical-trace-study.md), [`reports/2026-11-24-nof1-power-study.md`](reports/2026-11-24-nof1-power-study.md) | Cross-runtime OMP vs. Claude Code comparison (`1,077` sessions), `995`-session baseline trace audit, N-of-1 Monte Carlo study |
| **Machine Ledgers** | `claims/`, `experiments/`, `incidents/`, `mapping/`, `ledger/` | Source-of-truth TOML schemas and chronological `belief_updates.jsonl` audited fail-closed in CI |
| **Minimal Instruments** | `scripts/`, `contracts/`, `examples/`, `tests/` | Zero-dependency Python 3.12+ verification gates, multi-runtime trace parsers, N-of-1 simulator, passing/failing fixtures, `unittest` suite |

---

## Etymology & Core Literature Anchors

*Akribeia* (Ancient Greek ἀκρίβεια: *exactness, disciplined precision calibrated to the nature of the inquiry*) takes its name from Aristotle's methodological principle in *Nicomachean Ethics* (I.3, 1094b12–27): rigor consists neither in vague hand-waving nor in pretending stochastic human–machine systems admit zero-tolerance Platonic certainty, but in bounding error honestly and refusing assertions that lack a witness.

**Selected literature anchors (`claims/literature.toml`):**

- Macedo (2026) *What makes a harness a harness* (`arXiv:2606.10106`) — four necessary & sufficient conditions (`LIT-001`)
- Lee, Khattab, Finn et al. (2026) *Meta-Harness: End-to-End Optimization of Model Harnesses* (`arXiv:2603.28052`) — raw filesystem trace access for outer-loop search (`LIT-017`)
- Raj et al. (2026) *Model or Harness? An Interaction-Centric Taxonomy for Localizing Agent Failures* (`arXiv:2607.28802`) — earliest-unrecoverable interaction-edge attribution (`LIT-007`)
- Gu (2026) *From Model Scaling to System Scaling: Scaling the Harness in Agentic AI* (`arXiv:2605.26112`) — six-factor system framing & stale-memory failure modes (`LIT-002`, `LIT-011`, `LIT-012`)
- Pan et al. (2026) *Natural-Language Agent Harnesses* (`arXiv:2603.25723`) & Ren et al. (2026) *Self-Improvements in Modern Agentic Systems* (`arXiv:2607.13104`) (`LIT-009`, `LIT-010`)
- Cemri et al. (2025) *Why Do Multi-Agent LLM Systems Fail?* (`arXiv:2503.13657`), Yang et al. (2024) *SWE-agent*, Xia et al. (2024) *Agentless*, METR (2024), Liu et al. (2024) *Lost in the Middle*, Khattab et al. (2023) *DSPy*, Horvitz (1999) *Principles of Mixed-Initiative User Interfaces*.

Fifteen prior evaluation, ledger, N-of-1, and optimization frameworks — and what Akribeia adopted or deliberately rejected from each — are reviewed in [`docs/prior-art.md`](docs/prior-art.md).

## License

MIT. See [`LICENSE`](LICENSE).
