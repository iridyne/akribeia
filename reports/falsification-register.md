# Continuous Falsification Register (R3)

> **Purpose:** Popular coding-agent harness practices are easy to add and rarely falsified. This register preserves every mechanism, convention, or evaluation habit tested in this research loop that **failed its falsifier, inflated cost without gain, or created verification illusions** — so neither the human nor future agent sessions re-introduce them.

All entries obey `D-005` (no secrets, raw prompts, private hosts, or local paths) and `D-006` (deletion beats addition at equal evidence).

---

## Summary Table

| ID | Date | Tested Practice / Assumption | Expected Gain | Observed Failure / Falsification | Verdict & Ledger Ref |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **F-001** | 2026-11-26 | `tool-topics` prompt rewriting (`SURFACE-*.md` + `help://` catalog) on OMP 19.2.1 | Shrink Turn-1 tool description token tax | Broken upstream runtime import (`@oh-my-pi/pi-tui/tools/tool-errors`); no-op with 7 warnings/turn under `inlineToolDescriptors: auto`; even after patching import and forcing `inlineToolDescriptors: "on"`, same-directory Turn-1 wire payload **increased by `+6,918` to `+9,667` chars** (`97,408 → 107,075`) | **Falsified & rolled back** (`M-025`) |
| **F-002** | 2026-11-26 | Global mounting of a heavy external MCP server (171 tools) across all workspaces | Always-available external integration | Added **`+60,223` chars (`+61.8%`)** to Turn-1 wire payload (`157,631` vs `97,408` chars; `202` vs `31` active tools) in every unrelated project, despite near-zero usage outside its dedicated repo | **Falsified; scoped to single repo + encoded as E6 `tool_budget` gate** (`M-025`, `M-026`, `D-001`) |
| **F-003** | 2026-11-26 | Multi-lane heuristic/PTY nagging extension (`tool-policy-nag`, 392 KB / 11 files) alongside built-in shell guards | Stronger shell/tool routing compliance | Heaviest extension surface with weakest witness; heuristic lane conflicted with native `bashInterceptor`, and PTY lane repeatedly false-blocked legitimate remote SSH commands | **Retired & deleted**; unified onto 7 deterministic `bashInterceptor.patterns` + `delete-guard` (`M-025`, `D-006`) |
| **F-004** | 2026-11-23 | Unpaired negative wire-payload assertion (`!payload.includes(old_marker)`) | Verify prompt-replacement extension is active | Reported `true` **vacuously** when the guarded extension crashed at startup (`5/11` mapped rules absent from live request) | **Falsified & outlawed** via schema-level `requires_witness` (`INC-0006`, `H-015`, `EXP-0017`, `M-020`) |
| **F-005** | 2026-11-24 | Naive Before/After (`AB`) and unrandomized `ABAB` comparisons on single-developer coding sessions | Detect real harness gains from weekly metrics | Under realistic AR(1) serial dependence ($\rho=0.7, N=40$), zero-effect changes are declared significant **`41.6%`** of the time in `AB` (`35.3%` in `ABAB`), vs **`5.6%`** under Randomized Alternating Paired Permutation | **Falsified as causal proof**; before/after restricted to exploratory/quasi-experimental labels (`H-014`, `EXP-0016`, `D-008`) |
| **F-006** | 2026-11-26 | English-only frustration / friction heuristics on a Chinese-dominant developer trace corpus | Automatic detection of human–agent friction | Built-in English-only telemetry recorded `0 / 4,591` frustration events across the corpus, whereas bilingual (ZH/EN + post-abort) detection surfaced `166` candidate repair turns in `48 / 160` recent sessions (`95` ZH cues vs `1` EN cue, `71` post-abort follow-ups) | **Falsified**; bilingual detector subsequently subjected to blind human calibration (`F-007`) |
| **F-007** | 2026-12-12 | Uncalibrated trace heuristics (`post_tool_error`, bilingual lexical cues, `Esc` post-abort follow-ups) as promotion-grade human-friction metrics | Steer harness experiments automatically without human labeling | Blind `20`-session stratified human calibration + 4-regime sensitivity audit (`EXP-0018`): `post_tool_error` `κ = -0.1650`; `lexical_only` `κ = +0.2941`; `combined` `κ = +0.3000` (sensitivity band `[0.1000, 0.4000]`, `φ = +0.3145 < 0.70`). `60%` of non-lexical `Esc`-aborts were *additive in-flight instruction appends*, not error repairs | **Falsified for claim promotion** (`H-016` refuted); restricted to diagnostic flag; `tool_error_rate` stays primary |
| **F-008** | 2026-12-12 | Natural-language prompt prohibition alone (*"do not run multi-turn tasks in `/tmp`"*) to eliminate ephemeral rootless sessions | Cut `--private-tmp--` session share by `>=50%` via documentation | Post-reset longitudinal audit (`EXP-0019`, `N=27` post vs `N=160` pre): `--private-tmp--` share moved only `78.1% → 63.0%` (`-19.3%` relative) and retained a **`2.16×` higher tool error rate** (`9.94%` vs `4.60%` in named projects) | **Falsified** (`H-017` refuted); prompt text cannot govern pre-session working-directory launch habits |

---

## Detailed Falsification Records

### F-001: `tool-topics` Increases Turn-1 Wire Payload on OMP 19.2.1
- **Setup:** Same repository working directory, OMP `19.2.1`, same model, capturing full serialized provider request JSON via `AKRIBEIA_DUMP_PAYLOAD`.
- **Measurements:**
  - `inlineToolDescriptors: auto` (no `tool-topics`): **`97,408` chars** (baseline, zero warnings).
  - `inlineToolDescriptors: "on"` (no `tool-topics`): `100,157` chars (`+2,749`).
  - `inlineToolDescriptors: "on"` + patched `tool-topics`: **`107,075` chars** (**`+6,918`** vs `"on"` alone; **`+9,667`** vs `auto`).
- **Root cause:** Native OMP `19.2.1` descriptions for `bash`/`read` are already shorter than upstream `SURFACE-*.md` files plus 45 appended `help://` topic index lines, and `eval` (the largest native descriptor) had no `SURFACE-eval.md` shrinker.
- **Lesson:** Never adopt an upstream "token-saving" prompt-rewriting extension without measuring the serialized wire payload before and after on the exact target runtime version.

### F-002: Global MCP Mounting Imposes a Silent `+61.8%` Turn-1 Tax
- **Setup:** Live OMP `19.2.1` wire-payload capture comparing a standard workspace (only lightweight 12-tool local knowledge MCP) against a workspace mounting an additional 171-tool external messaging MCP.
- **Measurements:** `97,408` chars (`31` active tools) vs `157,631` chars (`202` active tools) — a **`+60,223`-char Turn-1 penalty** paid on every turn of every unrelated repository when mounted globally.
- **Fix encoded in Akribeia:** Implemented `tool_budget` in `scripts/payload_gate.py` (E6) covering both API `tools[]` schemas and prompt-mounted MCP command catalogs, paired with failing fixture `examples/demo-payloads/anthropic_mcp_bloat.json`.

### F-003: Heavy Multi-Lane Nag Extensions Create Self-Inflicted Friction
- **Setup:** Longitudinal session audit (`1,056` sessions) plus SSOT witness review of `tool-policy-nag` (11 TypeScript files, 392 KB).
- **Observation:** Read-only post-hoc reminders produced weak compliance evidence, while the heuristic lane disabled native `bashInterceptor` and the PTY lane repeatedly false-blocked remote SSH diagnostics.
- **Lesson:** Prefer small, deterministic, built-in regex/AST guards (`bashInterceptor.patterns` + `delete-guard`) over layered post-hoc nagging extensions.

### F-004: Unpaired Negative Assertions Pass When the Guarded Component Is Dead (`INC-0006`)
- **Setup:** Weekly delivery probe (`adapters/omp/prompt-assert.ts`) during `INC-0005` (6 extensions failing to load at startup).
- **Observation:** `spr-direct-edit` asserted `!payload.includes("omp-config/system-prompt-replace")` and reported `true` precisely because `system-prompt-replace` had crashed and never ran.
- **Fix encoded in Akribeia:** `scripts/payload_gate.py` rejects any `must_not_contain` or `tool_absent` rule lacking a positive `requires_witness` assertion (`EXP-0017`, `H-015`).

### F-005: Naive Before/After Single-Developer Evaluation Is an Illusion Generator (`EXP-0016`)
- **Setup:** Deterministic Monte Carlo simulation (`scripts/nof1_power.py --seed 42 --trials 1000`, full report in [`reports/2026-11-24-nof1-power-study.md`](2026-11-24-nof1-power-study.md)).
- **Observation:** Under $\rho = 0.7$ autocorrelation and $N = 40$ sessions, naive `AB` yields `41.6%` Type I false positives (8× nominal $\alpha = 0.05$). Randomized Alternating Paired Permutation restores Type I error to `5.6%` while raising power (`0.5 SD`) from `54.2%` to `78.3%`.

### F-006: English-Only Frustration Detectors Are Blind on Chinese Developer Workflows
- **Setup:** Comparison of runtime built-in frustration telemetry vs bilingual (`ZH/EN + post-abort`) trace scanning across local November 2026 sessions (`N = 160`).
- **Observation:** Built-in English-only classification yielded `0 / 4,591` flagged messages; bilingual scanning surfaced `166` candidate repair turns across `48` sessions (`95` Chinese cues, `1` English cue, `71` post-abort follow-ups).
- **Status:** Bilingual lexical cues proved necessary to see Chinese friction at all, **but not sufficient** for calibrated promotion — see `F-007`.

### F-007: Surface Lexical & Post-Abort Trace Heuristics Fail Blind Human Calibration (`EXP-0018`)
- **Setup:** Preregistered blind calibration across `20` distinct interactive OMP sessions (`>= 5` assistant turns, `seed=42`, `5` sessions each from `lexical`, `post_abort`, `post_tool_error`, and `neutral` strata), paired with an independent 4-regime sensitivity audit accounting for rapid-labeling human micro-slips ([`reports/2026-12-12-comprehension-debt-mechanisms.md`](2026-12-12-comprehension-debt-mechanisms.md) §3).
- **Measurements:**
  - `post_tool_error`: Precision `27.3%`, Recall `42.9%`, **Cohen's $\kappa = -0.1650$** ($\phi = -0.1791$) — agents routinely recover from mid-run tool errors before yielding.
  - `lexical_only` (`ZH/EN` regex): Precision `60.0%`, Recall `42.9%`, **$\kappa = +0.2941$** ($\phi = +0.3026$) — misses pragmatic/Socratic human re-steers while false-triggering on proactive specifications (`"use Y instead of X"`).
  - `combined` (`lexical OR post_abort`): Precision `50.0%`, Recall `71.4%`, **$\kappa = +0.3000$** ($\phi = +0.3145$; full sensitivity envelope $\kappa \in [0.1000, 0.4000]$), missing both $\kappa \ge 0.60$ and $\rho \ge 0.70$ gates.
- **Root cause (Linear-Chat Channel Multiplexing):** `60%` (`3 / 5`) of non-lexical `Esc`-aborts were **additive in-flight instruction appends** (dropping an extra URL or constraint mid-stream) rather than corrective interrupts. Raw trace inspection also exposed runtime async callbacks (`[async-result]`, `[launch-completion]`) serialized as `role="user"`, now filtered out in `scripts/analyze_traces.py`.
- **Verdict:** `H-016` **refuted**. Uncalibrated text/abort heuristics must never promote harness claims; deterministic `tool_error_rate` and `premature_end_rate` remain the promotion metrics until typed interaction channels exist.

### F-008: Natural-Language Document Prohibitions Decay Under High-Inertia Entry Habits (`EXP-0019`)
- **Setup:** Longitudinal trace comparison ([`reports/2026-12-12-longitudinal-evolution-study.md`](2026-12-12-longitudinal-evolution-study.md)) testing whether an explicit written ban in global agent instructions reduces rootless `--private-tmp--` sessions by `>= 50%` (`Nov 1–25` `N = 160` vs. `Nov 27–Dec 10` `N = 27`).
- **Observation:** Ephemeral `--private-tmp--` share moved only from `78.1%` (`125 / 160`) to **`63.0%` (`17 / 27`, `-19.3%` relative)**, while ephemeral sessions continued to incur **`2.16×` higher tool failure rates** (`9.94%` vs. `4.60%` in named repositories).
- **Lesson:** Prompt instructions cannot regulate human/launcher decisions made *prior* to session initialization. Entry-point reliability requires launcher/environment defaults or an explicit entry-contract gate (`H-018`), not longer Markdown prohibitions.
