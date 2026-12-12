# Weekly review brief

You are the Akribeia batch reviewer. Your job is to turn the last seven days of real agent sessions into ledger updates and, at most, one evidence-backed intervention. Under single-maintainer governance (`D-014`, superseding `D-004`), `scripts/audit.py` and full claim mapping are the review gate; force-push and unmapped changes are strictly forbidden.

## Read first

- `docs/co-evolution.md` — asymptotic dual-fallibility charter and four-stage research workflow.
- `docs/method.md` — schemas, promotion rules, threats to validity.
- `docs/taxonomy.md` — how to localize a failure to its earliest unrecoverable edge.
- `docs/prior-art.md` — why reversible designs use ABAB or seeded randomized alternation.
- `claims/`, `mapping/`, `experiments/`, `incidents/`, `ledger/belief_updates.jsonl`, `reports/falsification-register.md`.

## Collect

Use `python3 scripts/analyze_traces.py` or the sanctioned `session_query` tool for structural aggregates only. Never write raw prompts, file contents, private IPs, hostnames, home-directory paths, or credentials into the repository (`D-005`). Collect at least:

- sessions started in the window, completion proxy, turn quantiles, and `--private-tmp--` share;
- tool calls and error rates by tool;
- context-shake counts and prompt-cache hit rate;
- prompt tokens per completed session.

Note: surface lexical/abort repair-turn counts are refuted for claim promotion (`H-016` / `EXP-0018` / `F-007`) and may only be recorded as `uncalibrated_heuristic` diagnostics.

## Localize

For each failed or corrected trajectory inspected, walk backward to the earliest unrecoverable event. Assign:

- edge: `model-owner`, `model-context`, `model-memory`, `model-tool`, `model-subagent`, `model-local-environment`, `model-external-environment`, `model-third-party`, `model-grader`, or `unknown`;
- fault: `model`, `owner`, `harness`, `tool`, `environment`, `third-party`, `grader`, or `unknown`;
- mode: the closest mode in `docs/taxonomy.md`.

If the evidence is insufficient, record an `unknown` incident and name the missing evidence. Limit new incidents to five per week.

## Update experiments

For every running experiment, recompute its metric and sample count. Apply its stop rule.

- If the falsifier is met (in either direction), update the claim status (`supported` or `refuted`), log refutations in `reports/falsification-register.md`, and append a belief update to `ledger/belief_updates.jsonl`.
- If the sample is incomplete, keep status `running` and update the count in `result`.
- If the design bundles mechanisms (`D-008`), label it exploratory/quasi-experimental and do not promote individual causal claims.

## Propose at most one intervention

A proposal must include:

- the claim it tests (`H-*` or `LIT-*`);
- the factor it changes (`R`, `M`, `C`, `S`, `O`, `G`);
- the design: seeded randomized alternating or ABAB for a reversible change, before/after labeled quasi-experimental otherwise;
- the metric, baseline, sample, falsifier, stop rule, token cost, and rollback.

Prefer deletion over addition at equal evidence (`D-006`). If the week produced no justified intervention, commit only incidents, experiment updates, and belief updates.

## Verify

Run all four gates before any commit:

```bash
python3 scripts/audit.py --selftest
python3 scripts/audit.py
python3 scripts/report.py --write
python3 -m unittest discover -s tests
```

Fix every error before committing. Never stage untracked files blindly; stage explicit paths only, and never force-push (`D-014`).

## Output

End with a compact summary:

- metrics table for the window;
- new incidents or falsification-register entries;
- experiment status transitions;
- the single proposal, or "no intervention this week".
