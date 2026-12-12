# Micro-Mechanism & Calibration Study: Comprehension Debt, Channel Multiplexing, and Observer Trade-Offs

- **Date:** 2026-12-12
- **Scope:** Single developer, privacy-safe interaction forensics and blind human calibration (`D-005`: zero raw utterances, private paths, or domain identifiers emitted)
- **Linked Claims & Experiments:** `H-016` (`EXP-0018`, refuted), `H-018` (`EXP-0020`, preregistered), `F-007` ([`falsification-register.md`](falsification-register.md)), [`docs/co-evolution.md`](../docs/co-evolution.md) §1.5–§2

---

## 1. Motivation: Beyond Macro Tool-Error Rates

Macro telemetry across `1,077` sessions ([`2026-11-27-cross-runtime-study.md`](2026-11-27-cross-runtime-study.md)) established structural failure surfaces (`bash` vs. structured `read`/`grep`, ephemeral `--private-tmp--` penalties, cache-vs-reliability frontiers). Yet macro rates alone do not explain **how meta-level human–AI collaboration breaks down when an agent runs hundreds of autonomous turns**, nor whether **human re-steer friction can be reliably inferred from raw session logs**.

This report closes both Stage II gaps through:
1. A forensic interaction-edge anatomy of an extreme long-horizon autonomous trajectory (`1,786` assistant turns, `345.6M` cumulative prompt tokens, `150:1` reasoning-to-output compression).
2. A preregistered, blind `20`-session human calibration of trace-based friction heuristics (`EXP-0018`), paired with an **independent error-aware sensitivity audit** testing dual human–AI observation fallibility.

---

## 2. Micro-Mechanism Anatomy: How `150:1` Autonomy Generates Comprehension Debt

### 2.1 Structural Profile of an Unbounded Autonomous Trajectory

Forensic inspection of a multi-day research trajectory (and its mid-run fork snapshot) reveals the structural signature of unbounded post-ChatGPT autonomy:

| Trajectory Slice | Human Prompts | Assistant Turns | Turn Ratio | Peak Context Window | Cumulative Prompt Tokens | Reasoning vs. Visible Output Chars | Compactions |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Initial Autonomous Sprint (fork snapshot)** | `3` | `465` | **`155.0 : 1`** | `744,751` tokens (from `47,286` Turn-1) | `146.9M` | `1,228,059` vs. `8,192` (**`149.9 : 1`**; `76.1%` reasoning tokens) | `0` |
| **Full Multi-Day Parent Trajectory** | `27` | `1,786` | **`66.1 : 1`** | `>740,000` tokens | `345.6M` | Multi-million reasoning stream; `14.1%` edit error rate (`24/170`), `25.9%` eval error rate (`7/27`) | `2` |

When `1.23M` characters of internal reasoning and `465` environment actions are compressed into `8.2K` characters of visible prose (`150:1`), the bottleneck shifts from *agent capability* to **human comprehension debt**: the human can no longer reconstruct which implicit assumptions were frozen or which checks succeeded for the wrong reason.

### 2.2 Five Localized Meta-Level Failure Archetypes (`edge · fault · mode`)

Applying backward attribution to the earliest unrecoverable event ([`docs/taxonomy.md`](../docs/taxonomy.md)) isolates five recurring meta-level breakdown mechanisms:

| # | Archetype | Localized Label (`edge · fault · mode`) | Earliest Unrecoverable Mechanism | Downstream Human Comprehension Cost |
| :--- | :--- | :--- | :--- | :--- |
| **M1** | **Uncontracted High-Autonomy Launch** | `model-owner · fault: harness · missing entry contract` | Voice/terse goal prompt entered `418` autonomous goal-continuation steps without freezing entity names, ASR homophones, or mock-fixture boundaries; agent spent hundreds of turns auditing intentional rehearsal watermarks while hitting `5` repeated shell/transport policy blocks. | `3` consecutive post-sprint human repair turns required solely to reset baseline assumptions (`146.9M` tokens already burned). |
| **M2** | **Cross-Source Provenance Contamination** | `model-context · fault: model · state-tracking failure` | Inside an uncompacted `>300k`-token window, figures from an external draft attachment were silently merged with canonical repository tables without source-lineage tags. | Human lost mental-model trust in which metrics belonged to the repository versus external drafts, halting progress for manual disentanglement. |
| **M3** | **Observation-Medium vs. Delivery Mismatch** | `model-local-environment · fault: model · observation failure` | Agent unpacked raw container media files instead of inspecting rendered page geometry, raising false alarms over pre-crop source images. | False-positive defect reports forced the human to diagnose the agent's inspection method rather than the domain problem. |
| **M4** | **Epistemic Hedging & Parametric-Memory Guessing** | `model-owner / model-memory · fault: model · satisficing & stale memory` | Asked for a strict binary audit verdict, the agent coined an evasive non-verdict category ("credible-undecidable") and asserted an unverified package version from parametric memory (`LIT-012`) rather than live environment inspection. | Triggered acute comprehension debt: human had to demand a full narrative reconstruction of a high-severity alert, discovering the alert itself was a false alarm. |
| **M5** | **Audience-Conflated Monolithic Exit** | `model-owner · fault: harness · missing exit contract` | Agent emitted a `26,000`-word document interleaving internal retraction telemetry and evidence grades with external stakeholder prose, omitting the final canonical file path at turn closure. | Required full structural splitting into a `6,420`-word external deliverable (`delivery/`) plus a separate internal ledger (`audit/`), followed by an extra human turn just to locate the output file. |

**Theoretical synthesis (`H-018`):** None of `M1–M5` can be cured by "a smarter model" alone. They are structural failures at the **Entry** (`M1`), **In-Flight Context** (`M2`, `M3`), and **Exit** (`M4`, `M5`) fault-lines of human–AI interaction, motivating `H-018` (`EXP-0020`: pairing a 30-second entry intent-contract freeze with dual-track `delivery/` vs. `audit/` output separation).

---

## 3. Blind 20-Session Human Calibration of Friction Heuristics (`EXP-0018`)

### 3.1 Experimental Design

To test `H-016` (*"Can a trace heuristic reproduce human re-steer labels closely enough to steer experiments?"*), `20` distinct real interactive OMP sessions (`>= 5` assistant turns, `2026-10-16` to `2026-11-14`, deduplicated across session forks and excluding synthetic 1–2 turn automated smoke probes) were sampled using a fixed deterministic seed (`seed=42`) across four mutually exclusive `5`-session strata:

1. **Lexical stratum (`n = 5`):** follow-up user turn matched bilingual correction regex (`ZH_REPAIR_CUES_RE` / `EN_REPAIR_CUES_RE`), no preceding abort.
2. **Post-abort stratum (`n = 5`):** follow-up user turn immediately followed an assistant `stopReason="aborted"` turn, no lexical match.
3. **Post-tool-error stratum (`n = 5`):** follow-up user turn followed an assistant run containing at least one tool error, no lexical match and no abort.
4. **Neutral stratum (`n = 5`):** ordinary follow-up user turn with none of the three candidate signals (tests false-negative rate on implicit/polite human corrections).

All `20` items were shuffled blind (`seed=42`) and labeled by the human principal (`77`-second pass) against a strict operational definition: *mark positive iff the turn corrects, halts, or re-scopes a flawed/drifted prior AI action; exclude normal task continuations, approvals, or human self-typo fixes*.

### 3.2 Blind Calibration Results (Raw Human Labels: `7` Positives, `13` Negatives)

Preregistered promotion gates required **Cohen's $\kappa \ge 0.60$** (`docs/method.md` §3, `analyze_traces.py`) and **rank/binary correlation $\rho / \phi \ge 0.70$** (`EXP-0018` falsifier):

| Candidate Heuristic | TP | FP | FN | TN | Precision | Recall | F1 | Cohen's $\kappa$ | $\phi$ / Spearman | Clears Gate? |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **(a) Post-tool-error (`H_error`)** | `3` | `8` | `4` | `5` | `27.3%` | `42.9%` | `0.333` | **`-0.1650`** | **`-0.1791`** | **No (Refuted)** |
| **(b) Bilingual lexical cues (`H_lexical`)** | `3` | `2` | `4` | `11` | `60.0%` | `42.9%` | `0.500` | **`+0.2941`** | **`+0.3026`** | **No (Refuted)** |
| **(c) Post-abort only (`H_abort`)** | `2` | `3` | `5` | `10` | `40.0%` | `28.6%` | `0.333` | **`+0.0588`** | **`+0.0605`** | **No (Refuted)** |
| **(d) Combined `lexical OR post_abort` (deployed)** | `5` | `5` | `2` | `8` | `50.0%` | `71.4%` | `0.588` | **`+0.3000`** | **`+0.3145`** | **No (Refuted)** |

### 3.3 Independent Error-Aware Sensitivity Audit (Dual Fallibility & The Observer Trade-Off)

Per [`docs/co-evolution.md`](../docs/co-evolution.md) §1.5, **even human calibration labels are physical measurements carrying non-zero observation error**. Inspecting the `20` labeled items under independent adversarial audit exposed a concrete **Context–Bandwidth Conjugate Trade-Off**:

- Compressing each session turn into a 1-line preview enabled fast human throughput (`20` sessions in `77` seconds), but stripped multi-turn conversational momentum.
- Under snippet compression, **1 rapid human label was an observable micro-slip**: an utterance beginning with surface self-correction (*"I misspoke, X not Y — yes, proceed with your recommendation…"*) was clicked positive despite explicitly endorsing the assistant's prior reasoning.
- Three additional utterances sat on a continuous pragmatic boundary (e.g., pausing a session to ask a foundational meta-research question; issuing a pre-emptive batch-execution warning `"check one by one, don't mess up"`; requesting an alternative data format after task completion).

Rather than worshiping a single noisy point estimate, we evaluated all candidate heuristics across the **four-regime sensitivity envelope**:

| Ground-Truth Adjudication Regime | Combined `κ` | Combined `φ` | Lexical-Only `κ` | Post-Tool-Error `κ` | Calibrated (`κ ≥ 0.60`)? |
| :--- | ---: | ---: | ---: | ---: | :--- |
| **1. Raw rapid human labels (`7/20` positive)** | `+0.3000` | `+0.3145` | `+0.2941` | `-0.1650` | **False** |
| **2. Self-slip corrected (`6/20`, removing self-typo endorsement)** | `+0.2000` | `+0.2182` | `+0.1250` | `-0.0577` | **False** |
| **3. Strict AI-fault core (`5/20`, also excluding joint meta-inquiry pause)** | `+0.1000` | `+0.1155` | `-0.0667` | `-0.1429` | **False** |
| **4. Inclusive boundary (`7/20`, counting proactive format/guardrail pivots)** | `+0.4000` | `+0.4082` | `+0.4444` | `-0.0784` | **False** |

**Invariance of the refutation:** Across the entire human-error and boundary-definition envelope (`κ ∈ [0.1000, 0.4000]`, `φ ∈ [0.1155, 0.4082]`), every heuristic falls robustly short of the `0.60` / `0.70` promotion gates. `H-016` is therefore **refuted with high confidence** (`F-007`).

---

## 4. Three Meta-Level Discoveries from the Refutation

1. **Linear-Chat Channel Multiplexing (`60%` non-lexical post-abort false positives):** In `3 / 5` non-lexical post-abort turns, the human pressed `Esc` not because the agent erred, but to **append an extra URL, scope detail, or follow-on instruction** while the agent was streaming (*additive in-flight append*). Linear chat collapses *negative-feedback interrupts* and *concurrent context appends* onto a single untyped wire signal. Future L2 interfaces must separate `Append Context` from `Corrective Halt`.
2. **Pragmatic Indirectness of Real Human Corrections (`40%–80%` lexical miss rate on strict core):** Experienced developers rarely shout dictionary keywords (`不对 / 错了`) during technical steering; real corrections take Socratic or architectural forms (*"Why are you modifying repository X?"*, *"No, that comparison frame doesn't hold"*, *"No need for slow UI automation when the repo is already on GitHub"*). Meanwhile, negation words frequently appear in forward specifications (*"use format B instead of A"*).
3. **Runtime Synthetic-User-Turn Contamination (Fixed in `analyze_traces.py`):** Raw trace sampling uncovered that OMP serializes background async completion notifications (`[async-result]`, `[launch-completion]`) under `role="user"`, which previously inflated follow-up user turn denominators and post-abort counts. A deterministic filter (`_is_runtime_synthetic_user_text`) and regression test (`test_runtime_synthetic_user_callbacks_excluded_from_human_turns`) now exclude synthetic runtime callbacks while keeping `calibration_status="uncalibrated_heuristic"` permanently gated from promoting claims.
