# Stage IV Longitudinal Evolution Study: Post-Simplification Telemetry & Text-Rule Decay

- **Date:** 2026-12-12
- **Scope:** Single developer, single workstation, longitudinal before/after quasi-experiment on real OMP sessions (`D-005`: privacy-safe structural aggregates only)
- **Cumulative Cross-Runtime Corpus:** **`1,104` sessions** (`1,031` OMP + `73` Claude Code), **`131,687` tool calls**, **`24.58B` prompt tokens**
- **Rerun commands (local):**
  ```bash
  python3 scripts/analyze_traces.py ~/.omp/agent/sessions --format omp --since 2026-11-27 --markdown
  python3 scripts/analyze_traces.py ~/.omp/agent/sessions --format omp --since 2026-11-01 --markdown
  ```
- **Linked Claims & Records:** `M-025` (bundled simplification reset), `D-006`, `D-008`, `H-017` (`EXP-0019`, refuted as `F-008`), `EXP-0015` (weekly delivery gate cycles 1–4)

---

## 1. Methodological Framing & Epistemic Boundaries

On `2026-11-26` (`M-025`), guided by Stage II empirical findings ([`2026-11-27-cross-runtime-study.md`](2026-11-27-cross-runtime-study.md)) and falsifications `F-001`–`F-003` ([`falsification-register.md`](falsification-register.md)), the live OMP execution harness underwent a **subtractive baseline reset**:
1. **Interface alignment:** Switched file-editing schema from `edit.mode = sloppy` (high formatting error rate on DeepSeek-class models) to deterministic `hashline` anchoring.
2. **Turn-1 payload & context-entropy governance:** Removed global 171-tool external MCP mounting (`-60,223` Turn-1 chars; scoped strictly to its single target project), rejected `tool-topics` (`+9,667` chars; `F-001`), and enabled a `150k`-token proactive compaction threshold.
3. **Guardrail simplification:** Deleted the `392 KB` multi-lane `tool-policy-nag` extension (`F-003`) in favor of `7` deterministic `bashInterceptor.patterns` + `delete-guard` (with `/tmp` literal-path exemption).
4. **Natural-language entry rule (control observation for `H-017`):** Retained an explicit written prohibition in global agent instructions against running multi-turn tasks in ephemeral `/tmp` directories, **without** adding a mechanical entry-point blocker.

> **Quasi-experimental honesty (`docs/method.md` §5, §8 & `D-008`):** Because `M-025` bundled multiple live improvements simultaneously in a non-randomized `Before/After` sequence (`Nov 1–25` vs. `Nov 27–Dec 10`), **positive movements below are exploratory/corroborative system evidence and cannot promote individual bundled hypotheses to causal `supported` status** (`H-014` showed `41.6%` Type I false positives for naive `AB` under $\rho = 0.7$). Conversely, **where an explicit natural-language prohibition failed to move its target behavior by even half the preregistered threshold (`H-017` / `EXP-0019`), the negative evidence directly refutes pure text-rule efficacy (`F-008`)**.

---

## 2. Pre-Reset vs. Post-Reset Longitudinal Telemetry

| Metric | Pre-Reset OMP Nov (`2026-11-01` – `11-25`, `N=160`) | Post-Reset OMP (`2026-11-27` – `12-10`, `N=27`) | Claude Code Reference (`N=73`) | Observed Direction & Interpretation |
| :--- | ---: | ---: | ---: | :--- |
| **Completed sessions (proxy)** | `126` (`78.8%`) | `20` (`74.1%`) | `59` (`80.8%`) | Comparable completion share across smaller post-reset sample |
| **Premature ending rate** | tracked in baseline | **`0.0%` (`0 / 27`)** | `0.0%` | Zero turns terminated on raw tool output while closure fragment verified live |
| **Assistant turns (P50 / P90 / P99)** | `30.0` / `278.8` / `1,151.8` | `11.0` / `106.6` / `397.9` | `34.0` / `460.0` / `1,916.6` | Extreme `1,000+`-turn runaway tails curbed under `150k` compaction governance |
| **Context shake ratio (`shaken ~`)** | `17.69%` (Nov 20 window) | **`7.53%` (`493 / 6,545`)** | n/a | **`-57.4%` relative reduction** in emergency context shaking |
| **Pooled prompt-cache hit rate** | `90.11%` (`3.60B` tokens) | **`94.06%` (`244.9M` tokens)** | `68.50%` (`3.36B` tokens) | **`+3.95 pp`** cache stability gain after removing dynamic Turn-1 MCP bloat |
| **Prompt tokens / completed session** | `28.55M` | **`12.24M`** | `56.90M` | **`-57.1%` token cost per completed session** (confounded with shorter P90 turn tail) |
| **`edit` tool error rate** | `7.21%` (`86 / 1,192`) | **`0.81%` (`2 / 247`)** | `0.82%` (`1 / 122`) | **`-88.8%` relative drop (`8.9×` reduction)**; converges to Claude Code's `0.82%` |
| **`read` tool error rate** | `~1.89%` (corpus mean) | **`1.90%` (`11 / 579`)** | `~1.8%` | Stable low-friction structured ACI baseline (`61.0%` of tool output chars) |
| **`bash` shell error rate** | `11.04%` (`9,558` calls) | **`16.27%` (`129 / 793`)** | `4.79%` (`4,651` calls) | **Increased `+5.23 pp`** (dissected in §3.2: deterministic routing blocks + `/tmp` mix) |
| **Named-project tool error rate** | `6.06%` (`n=35`) | **`4.60%` (`n=10`, `739` calls)** | `4.22%` (`n=65`) | Named-project reliability improved `-24.1%` relative (`4.60%` vs. CC `4.22%`) |
| **Ephemeral (`--private-tmp--`) share** | `78.1%` (`125 / 160`) | **`63.0%` (`17 / 27`)** | `11.0%` (`8 / 73`) | **Text prohibition failed (`H-017` refuted)**: `9.94%` error rate (`2.16×` named projects) |

---

## 3. Three Structural Findings

### 3.1 ACI Schema Alignment Outperforms Prompt Admonitions by an Order of Magnitude
Prior to `M-025`, `edit` failed on `7.21%` of calls (`14.1%` in heavy research sessions) because `sloppy` patch formatting mismatched the active model's generation habits. Switching the deterministic tool interface to `hashline` reduced `edit` failures to **`0.81%` (`2 / 247`)**, matching Claude Code's `0.82%` (`LIT-003` corroboration). Meanwhile, named-project pooled tool error rates fell from `6.06%` to **`4.60%`**.

### 3.2 Honest Counter-Movement: Why `bash` Errors Rose (`11.04% → 16.27%`) While Overall Named-Project Errors Fell
In an honest ledger, unfavorable metric shifts are investigated rather than smoothed away:
1. **Intentional deterministic routing rejections:** Replacing soft post-hoc nagging (`tool-policy-nag`) with hard pre-execution `bashInterceptor.patterns` converts silent routing drift (`grep`/`cat`/`find` inside `bash`) into immediate deterministic tool-error returns that force the model onto structured `read` (`1.90%` error) and `grep` (`2.92%` error).
2. **Concentration in ephemeral `--private-tmp--` sessions:** Post-reset sessions inside named repositories achieved a **`4.60%`** overall tool error rate (`34 / 739`), whereas ephemeral `--private-tmp--` sessions suffered **`9.94%`** (`140 / 1,409` — **`2.16×` higher**) and `47.1%` aborts vs. `30.0%` in named projects.

### 3.3 Refutation of Pure Natural-Language Entry Bans (`H-017` / `EXP-0019` / `F-008`)
Global agent instructions explicitly forbade running multi-turn tasks in `/tmp`. Yet across two weeks of post-reset work, **`63.0%` (`17 / 27`)** of sessions still launched in `--private-tmp--` (only a `-19.3%` relative shift from `78.1%`, missing the `>= 50%` reduction threshold). Why? Because **session working directory is chosen by the human/launcher *before* the model reads repository rules**. A rule placed inside the prompt cannot govern an action that precedes prompt construction — a textbook boundary between natural-language policy (`LIT-009`) and environment/launcher protocol (`LIT-001`).

---

## 4. Operational Audit of the Scheduled Delivery Gate (`EXP-0015`, Cycles 1–4)

The scheduled Monday `09:00` delivery gate (`scripts/weekly.sh` → `scripts/delivery-check.sh`) has now completed four real operational checks:

| Cycle / Date | Assertion Probe (`10` mapped rules) | Extension Startup Health | Gate Action | Operational Lesson |
| :--- | :--- | :--- | :--- | :--- |
| **Cycle 1 (`2026-11-23`)** | `5 / 11` false (`INC-0005`) | `6` extension load errors | **Aborted (`exit 1`)** | Prevented attributing metrics to an undelivered harness; exposed vacuous negative check (`INC-0006`). |
| **Cycle 2 (`2026-11-30`)** | `9 / 10` true (`repo-rules-relative=false`) | Upstream `19.4.0` removed `@oh-my-pi/pi-tui` export | **Aborted (`exit 1`)** | Caught upstream runtime API drift within days; motivated `2026-12-01` extension import repairs. |
| **Cycle 3 (`2026-12-07`)** | **`10 / 10` true** | Unasserted plugin load error (`Failed to load extension`) | **Aborted (`exit 1`)** | Proved startup-health check catches broken extensions outside the 10 asserted rules, **but** exposed that `delivery-check.sh` swallowed the failing extension's basename (`INC-0007`). |
| **Live Verification (`2026-12-12`)** | **`10 / 10` true** | **`0` errors** (clean `env -i` launchd reproduction) | **Passed (`exit 0`)** | Full delivery restored; `delivery-check.sh` upgraded to emit redacted extension basenames and `prompts/weekly-review.md` aligned with `D-014`. |

Across all three degraded Mondays, **`undetected_delivery_lapses = 0`**: zero corrupted weekly metric runs reached the ledger.
