# Cross-Runtime Empirical Trace Study: OMP vs. Claude Code (R2)

- **Date:** 2026-11-27
- **Scope:** Single developer, single workstation, privacy-safe structural trace telemetry (`scripts/analyze_traces.py`, zero raw prompts or paths)
- **Dataset:** `1,077` real coding sessions (`1,004` OMP + `73` Claude Code), `129,539` tool calls, `24.34B` prompt tokens
- **Rerun commands (local):**
  ```bash
  python3 scripts/analyze_traces.py ~/.omp/agent/sessions --format omp --markdown
  python3 scripts/analyze_traces.py ~/.omp/agent/sessions --format omp --since 2026-11-01 --markdown
  python3 scripts/analyze_traces.py ~/.claude/projects --format claude --markdown
  ```
- **Synthetic CI-verifiable fixtures:** `examples/demo-sessions/` (OMP) and `examples/demo-sessions-cc/` (Claude Code).

---

## 1. Cross-Runtime Headline Comparison

> **Observational honesty (`docs/method.md` §8):** OMP and Claude Code ran across overlapping but non-identical date windows, model backbones, and task mixes. These figures establish cross-runtime structural regularities and trade-offs — **not** a controlled causal benchmark between runtimes.

| Metric | OMP All (`N=1,004`) | OMP Nov (`N=160`) | Claude Code (`N=73`) |
| :--- | ---: | ---: | ---: |
| **Window** | `2026-08-31` – `2026-11-25` | `2026-11-01` – `2026-11-25` | `2026-10-08` – `2026-11-06` |
| **Completed sessions (proxy)** | `554` (`55.2%`) | `126` (`78.8%`) | `59` (`80.8%`) |
| **Assistant turns (P50 / P90 / P99)** | `23.0` / `241.8` / `1487.1` | `30.0` / `278.8` / `1151.8` | `34.0` / `460.0` / `1916.6` |
| **Total tool calls / errors** | `123,283` / `6,829` | `21,197` / `1,522` | `6,256` / `277` |
| **Pooled tool error rate** | `5.54%` | `7.18%` | **`4.43%`** |
| **Shell error rate (`bash` / `Bash`)** | `9.14%` (`40,387` calls) | `11.04%` (`9,558` calls) | **`4.79%`** (`4,651` calls) |
| **Edit error rate (`edit` / `Edit`)** | `6.84%` (`6,472` calls) | `7.21%` (`1,192` calls) | **`0.82%`** (`122` calls) |
| **Tool output char share (pooled)** | `70.8%` | `31.0%` | `57.3%` |
| **Prompt cache hit rate (pooled)** | `72.82%` | **`90.11%`** | `68.50%` |
| **Total prompt tokens** | `20.98B` | `3.60B` | `3.36B` |
| **Prompt tokens / completed session** | `37.87M` | **`28.55M`** | `56.90M` |
| **Ephemeral (`--private-tmp--`) share** | `29.9%` (`300`) | `78.1%` (`125`) | `11.0%` (`8`) |
| **Lexical repair cues (ZH / EN)** | `183` ZH / `5` EN | `95` ZH / `1` EN | `24` ZH / `0` EN |

---

## 2. Four Structural Findings

### Finding 1 — Missing project root hurts reliability across *both* runtimes
In both runtimes, sessions started outside a named repository (`--private-tmp--`) fail at substantially higher tool-error rates than named-project sessions:

| Runtime | Named-project tool error rate | Ephemeral (`--private-tmp--`) tool error rate | Relative increase |
| :--- | ---: | ---: | ---: |
| **OMP All** (`704` vs `300`) | `4.90%` | `7.94%` | **`+62%`** |
| **OMP Nov** (`35` vs `125`) | `6.06%` | `7.87%` | **`+30%`** |
| **Claude Code** (`65` vs `8`) | `4.22%` | `21.92%` | **`+419%`** (small ephemeral $n=8$) |

Cross-runtime replication strengthens the hypothesis that missing project identity (missing repo rules, unclear working directory) is a harness/environment-level reliability factor rather than an artifact of one runtime.

### Finding 2 — Tool-interface friction concentrates in shell & edit primitives
- **Shell (`bash` / `Bash`):** OMP November shows `11.04%` shell failure rate vs. `4.79%` in Claude Code. Forensic log analysis showed a substantial portion of OMP shell errors came from self-inflicted policy blocks (coarse default `bashInterceptor` + `tool-policy-nag` PTY refusals), directly motivating the `M-025` harness simplification (`F-003` in [`falsification-register.md`](falsification-register.md)).
- **Edit (`edit` / `Edit`):** Claude Code's exact string-replacement `Edit` failed only `0.82%` (`1 / 122`), whereas OMP's November `edit` failed `7.21%` (`86 / 1,192`) largely due to `sloppy` DSL formatting errors on DeepSeek-class models prior to the `M-025` reset.

### Finding 3 — Token efficiency vs. tool reliability forms a trade-off frontier (R5 preview)
Comparing OMP Nov against Claude Code on the two-dimensional `(prompt tokens per completed session, tool reliability)` plane shows why no single scalar ranks harnesses:
- **OMP Nov:** `28.55M` prompt tokens / completed session (`90.11%` pooled cache hit rate), `7.18%` tool error rate.
- **Claude Code:** `56.90M` prompt tokens / completed session (`68.50%` pooled cache hit rate), `4.43%` tool error rate.

OMP Nov consumed roughly **half** the prompt tokens per completed session due to higher prefix cache stability, while Claude Code exhibited lower per-call tool error rates.

### Finding 4 — Lexical human–agent friction cues are `97.6%` Chinese across *both* runtimes
Summing explicit lexical repair-turn cues across the full OMP corpus (`183` ZH vs `5` EN) and Claude Code (`24` ZH vs `0` EN) yields **`207 / 212` (`97.6%`) Chinese cues**. This independently corroborates `F-006`: any English-only friction/frustration detector is structurally blind on Chinese developer workflows.

---

## 3. Measurement Confounds & Caveats

1. **Abort telemetry asymmetry:** OMP explicitly logs `stopReason: "aborted"` (capturing `338` post-abort follow-ups across `1,004` sessions, `71` in Nov), whereas Claude Code's local JSONL transcripts do not emit an identical `stopReason: "aborted"` marker (`post_abort_followups = 0` in CC). Therefore, raw `repair_turns` totals cannot be compared directly across OMP and Claude Code without controlling for abort logging.
2. **Task mix & model confounding:** Claude Code sessions were heavily concentrated in named projects (`89.0%`) with longer tails (`P90 = 460` turns), while OMP November included many short/diagnostic ephemeral sessions (`78.1%`).
3. **Calibration status (`H-016` / `EXP-0018`):** All repair-turn figures remain explicitly stamped `uncalibrated_heuristic` until human validation establishes agreement with re-steer judgments.
