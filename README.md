# Akribeia (ἀκρίβεια)

[![validate](https://github.com/iridyne/akribeia/actions/workflows/validate.yml/badge.svg)](https://github.com/iridyne/akribeia/actions/workflows/validate.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776ab)
![Zero runtime dependencies](https://img.shields.io/badge/dependencies-zero%20runtime-16a34a)
[![License: MIT](https://img.shields.io/badge/license-MIT-black)](LICENSE)

**Deterministic guardrails and N-of-1 experimental rigor for long-horizon coding and research agents.**  
*Keep 500-turn autonomous runs under human comprehension, and stop tuning agent harnesses by vibes.*

<p align="center">
  <img src="docs/assets/co-evolution-model.svg" alt="Akribeia Two-Loop Architecture and 1,104-Session Empirical Ledger" width="100%">
</p>

---

## What Problem Does Akribeia Solve?

When developers move from single-turn chat to letting agents (`Claude Code`, `OpenAI Codex CLI`, `OMP`) run **hundreds of autonomous turns**, two things break silently:

1. **Single-Run Comprehension Debt (AI finishes the run; you lose track of what it actually did):**
   - Without an **entry check**, a terse or voice prompt launches `400+` turns in a rootless `/tmp` directory (`2.16×` higher tool error rate) or mixes external draft files into canonical repo data.
   - Without an **on-the-wire check**, broken plugins silently drop your rules from the API request while negative assertions (`!payload.includes(old_str)`) pass **vacuously** for the wrong reason, or a global MCP server eats **`+61.8%`** of Turn-1 context before work begins.
   - Without an **exit check**, `150:1` internal-reasoning compression dumps `26,000` mixed words on the human or hides behind coined hedged non-verdicts (`"credible-undecidable"` / `可信-不能判定`).
2. **Cross-Session Tuning Illusions (changing rules and fooling yourself that they helped):**
   - A single developer's daily tasks are strongly autocorrelated ($\rho \approx 0.7$). Comparing "two weeks before vs. two weeks after" a config tweak produces **`41.6%` false positives** on completely useless changes (`8×` nominal $\alpha = 0.05$).
   - Even automated "frustration keyword / `Esc`-abort counters" fail blind human calibration (`Cohen's κ = 0.30 < 0.60`), because `60%` of mid-stream `Esc` interrupts in linear chat are simply the human **appending an extra link or requirement**, not fixing an error.

**Akribeia** solves both with **zero runtime dependencies** (pure Python 3.12+ standard library) and a **machine-checked falsification ledger** backed by **`1,104` real sessions (`131,687` tool calls, `24.58B` prompt tokens)**.

---

## 1-to-1 Map: Every Principle Has an Executable Check

Nothing here is abstract prose without code. Every guardrail in Akribeia maps directly to one subcommand of `scripts/akribeia.py`:

| Loop | Stage | What It Enforces | Command |
| :--- | :--- | :--- | :--- |
| **Loop 1: Single-Run Guardrails** | **Before Launch** | Rejects rootless `/tmp` runs (`F-008`), freezes data-source isolation boundaries, assumptions, and completion witness | `akribeia contract --mode entry` |
| | **On the Wire** | Verifies serialized `Anthropic` / `OpenAI` / `OMP` request JSON: live rules, `requires_witness` anti-vacuous guard, cache `SHA-256`, MCP `tool_budget` | `akribeia gate` |
| | **At Handoff** | Enforces dual-track `delivery/` (concise binary decision brief) vs. `audit/` (evidence trail); blocks hedged non-verdicts & dangling `[E*]` citations | `akribeia contract --mode exit` |
| **Loop 2: Cross-Session Evolution** | **Local Telemetry** | Privacy-safe structural metrics from local `OMP`, `Claude Code`, and `Codex CLI` JSONL logs (`0` raw prompts or paths exported) | `akribeia trace` |
| | **N-of-1 Experiment** | Generates seeded alternating schedules (`max_run <= 2`) and evaluates paired sign-flip permutation tests + token-cost caps (`5.6%` FP vs. `41.6%` naive A/B) | `akribeia experiment` / `power` |
| | **Falsification Ledger** | Enforces `100%` claim-to-change mapping, secret/path scanning, and preserves refuted tweaks (`F-001`–`F-008`) so they are never repeated | `akribeia audit` / `report` |

---

## What It Catches in Practice (30-Second Zero-Install Demo)

### 1. Blocking a Hedged, Unanchored Exit & a Dead-Extension Vacuous Green (`exit 1`)

```text
$ python3 scripts/akribeia.py contract --mode exit \
    --delivery examples/demo-contracts/delivery_bad_hedged.md \
    --audit examples/demo-contracts/audit_good.md

Akribeia comprehension gate (exit): FAIL (2/5)
  [OK] bandwidth-budget: delivery brief within cap (243/4500 chars)
  [OK] audit-separation: distinct audit trail present (425 chars)
  [FAIL] binary-verdict: blocked hedged evasion: coined hedged non-verdict '可信-不能判定'; hedged straddle verdict
  [FAIL] evidence-anchors: dangling evidence anchor(s) missing from audit trail: E99
  [FAIL] canonical-deliverable: missing explicit 'Deliverable: <path>' (or '交付物：<path>') line
```

```text
$ python3 scripts/akribeia.py gate \
    --contract contracts/example-harness-contract.toml \
    --payload examples/demo-payloads/anthropic_dead_extension.json

Akribeia payload gate: FAIL (provider=anthropic, system_sha256=f415869f0b9f)
  [FAIL] rule-closure (must_contain/system): missing literal 'Never end a turn on raw tool output.' in scope=system
  [FAIL] rule-permission-path (must_contain/system): missing literal 'Use the sanctioned read escalation path instead of eval open().' in scope=system
  [OK] tool-read-present (tool_present/tools): present
  [FAIL] no-legacy-placeholder (must_not_contain/any): blocked vacuous pass: witness 'rule-closure' failed (INC-0006 anti-vacuous guard)
```

### 2. Run the Complete Suite Locally (No `pip install` Required)

```bash
# Full stdlib test suite (25 unit tests, < 0.3 s)
python3 -m unittest discover -s tests

# Loop 1: Entry intent contract + Dual-track exit comprehension gate + Wire-payload gate
python3 scripts/akribeia.py contract --selftest
python3 scripts/akribeia.py contract --mode entry --contract examples/demo-contracts/entry_good.toml
python3 scripts/akribeia.py contract --mode exit  --delivery examples/demo-contracts/delivery_good.md \
                                                  --audit examples/demo-contracts/audit_good.md
python3 scripts/akribeia.py gate     --contract contracts/example-harness-contract.toml \
                                     --payload examples/demo-payloads/anthropic_good.json

# Loop 2: Multi-runtime trace audit + N-of-1 paired permutation experiment + Ledger audit
python3 scripts/akribeia.py trace      examples/demo-sessions --markdown
python3 scripts/akribeia.py experiment schedule --name EXP-0020 --pairs 8 --seed 42 --markdown
python3 scripts/akribeia.py experiment analyze  --input examples/demo-experiments/paired_ab_demo.json --markdown
python3 scripts/akribeia.py power      --seed 42 --trials 1000 --markdown
python3 scripts/akribeia.py audit --selftest && python3 scripts/akribeia.py audit
```

---

## Six Empirical Findings & Refutations (`1,104` Real Sessions · `24.58B` Tokens)

Dogfooding Akribeia across `1,031` OMP sessions and `73` Claude Code sessions produced both measurable engineering gains and eight public falsifications ([`reports/falsification-register.md`](reports/falsification-register.md)):

| Common Assumption | Measured Reality in This Corpus | Outcome & Primary Report |
| :--- | :--- | :--- |
| **"Compare 2 weeks before vs. 2 weeks after editing rules."** | Under single-user AR(1) serial dependence ($\rho = 0.7, N = 40$), naive `Before/After` yields **`41.6%` false positives**. Seeded alternating paired permutation holds false positives at **`5.6%`** (`78.3%` power). | **Refuted (`F-005`)** · [`2026-11-24-nof1-power-study.md`](reports/2026-11-24-nof1-power-study.md) |
| **"Token-saving prompt plugins & global MCP mounts are free."** | An upstream "token-saving" plugin **added `+6,918` to `+9,667` Turn-1 chars** (`F-001`); a global 171-tool MCP mount imposed a **`+61.8%` (`+60,223`-char)** Turn-1 tax on every unrelated repo (`F-002`). | **Rolled back & gated** · [`falsification-register.md`](reports/falsification-register.md) |
| **"Write a rule in `AGENTS.md` to stop `/tmp` launches."** | Markdown-only `/tmp` prohibitions left **`63.0%`** rootless launches with **`2.16×` higher tool error rates** (`9.94%` vs. `4.60%`; `F-008`), because directory selection happens *before* prompt reading. | **Text ban refuted (`F-008`)**; fixed mechanically by `akribeia contract --mode entry` |
| **"Aligning tool schemas matters more than nagging prompts."** | Switching file editing from `sloppy` patches to deterministic `hashline` anchors cut `edit` failures **`8.9×` (`7.21% → 0.81%`)**; scoping MCP bloat + `150k` compaction cut tokens/completed session by **`-57.1%` (`28.55M → 12.24M`)** at **`94.06%`** cache hit rate. | **Longitudinal gain** · [`2026-12-12-longitudinal-evolution-study.md`](reports/2026-12-12-longitudinal-evolution-study.md) |
| **"Count frustration words or `Esc` aborts as a friction score."** | English detectors missed **`97.6%` (`207/212`)** of bilingual cues (`F-006`), and blind `20`-session human calibration **refuted** keyword + `Esc`-abort heuristics (**$\kappa = 0.30$**, sensitivity band `[0.10, 0.40] < 0.60`; `F-007`): **`60%` of non-keyword `Esc` interrupts were mid-stream context appends**, not error halts. | **Refuted (`F-007`)** · [`2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md) |
| **"Unbounded `400+`-turn autonomy saves human time."** | At **`150:1` reasoning-to-output compression** (`465` turns, `146.9M` tokens), unfrozen assumptions, cross-source mixing, and `26k`-word mixed dumps shift cost into **human comprehension debt** — directly motivating dual-track `delivery/` vs. `audit/` exit gating. | **Mechanisms localized** · [`2026-12-12-comprehension-debt-mechanisms.md`](reports/2026-12-12-comprehension-debt-mechanisms.md) |

> **Positioning alongside automated harness optimizers (`Meta-Harness`, `arXiv:2603.28052`):** Outer-loop search shows why optimizers need raw trace filesystems instead of scalar summaries. Akribeia provides the human-in-the-loop verification layer underneath: entry/exit comprehension contracts, anti-vacuous wire gates, N-of-1 autocorrelation control, and human sovereignty over acceptance (`D-014`).

---

## Repository Map

| Path | Role |
| :--- | :--- |
| [`scripts/akribeia.py`](scripts/akribeia.py) | Unified zero-dependency CLI (`contract`, `gate`, `trace`, `experiment`, `power`, `audit`, `report`) |
| [`scripts/comprehension_gate.py`](scripts/comprehension_gate.py) | Pre-flight entry intent contract gate + dual-track (`delivery/` vs. `audit/`) exit comprehension & anti-hedging gate |
| [`scripts/payload_gate.py`](scripts/payload_gate.py) | Provider-agnostic wire-payload gate (`Anthropic` / `OpenAI` / `OMP`), `requires_witness`, cache `SHA-256`, MCP `tool_budget` |
| [`scripts/analyze_traces.py`](scripts/analyze_traces.py) | Privacy-safe multi-runtime JSONL trace analyzer (`OMP`, `Claude Code`, `Codex CLI`) with bootstrap 95% CIs |
| [`scripts/nof1_experiment.py`](scripts/nof1_experiment.py) & [`scripts/nof1_power.py`](scripts/nof1_power.py) | Seeded N-of-1 alternating schedule generator, exact/Monte-Carlo paired sign-flip permutation evaluator, and AR(1) power simulator |
| [`scripts/audit.py`](scripts/audit.py) & [`scripts/report.py`](scripts/report.py) | Fail-closed ledger validator (`--selftest`, `100%` claim mapping, secret/path scan) and deterministic `reports/ledger.md` renderer |
| [`docs/co-evolution.md`](docs/co-evolution.md) & [`docs/program.md`](docs/program.md) | Two-loop architecture, error-aware evaluation principles, metric definitions, and roadmap status |
| [`docs/theory.md`](docs/theory.md), [`docs/method.md`](docs/method.md), [`docs/taxonomy.md`](docs/taxonomy.md), [`docs/prior-art.md`](docs/prior-art.md) | Theoretical commitments, `edge · fault · mode` failure localization, promotion rules, and review of 15 prior frameworks |
| [`reports/`](reports/) | [`falsification-register.md`](reports/falsification-register.md) (`F-001`–`F-008`), [`ledger.md`](reports/ledger.md), `150:1` comprehension-debt study, Stage IV longitudinal study, cross-runtime study, N-of-1 power study |
| `claims/`, `experiments/`, `incidents/`, `mapping/`, `ledger/` | Machine-checked TOML ledgers (`49` claims, `20` experiments, `7` incidents, `32` mapped changes) and `belief_updates.jsonl` |

---

## Etymology & Literature Anchors

*Akribeia* (Ancient Greek ἀκρίβεια: *disciplined exactness calibrated to the nature of the subject*, Aristotle *Nicomachean Ethics* I.3, 1094b12–27) reflects a practical engineering stance: neither agent metrics nor rapid human impressions are zero-error truth, so every guardrail must carry a concrete witness and every failed idea stays recorded in the ledger.

Core references (`claims/literature.toml`): Macedo (2026, `arXiv:2606.10106`), Lee, Khattab, Finn et al. *Meta-Harness* (2026, `arXiv:2603.28052`), Raj et al. (2026, `arXiv:2607.28802`), Gu (2026, `arXiv:2605.26112`), Pan et al. (2026, `arXiv:2603.25723`), Ren et al. (2026, `arXiv:2607.13104`), Cemri et al. (2025, `arXiv:2503.13657`), Yang et al. *SWE-agent* (2024), Xia et al. *Agentless* (2024), METR (2024), Liu et al. *Lost in the Middle* (2024), Khattab et al. *DSPy* (2023), Horvitz (1999).

## License

MIT. See [`LICENSE`](LICENSE).
