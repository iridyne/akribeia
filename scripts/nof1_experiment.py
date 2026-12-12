#!/usr/bin/env python3
"""Executable N-of-1 alternating schedule generator & paired permutation evaluator.

Turns Akribeia's N-of-1 statistical theory (H-014 / nof1_power.py) into an actionable
single-developer workflow:
  1. schedule: generates a seeded, run-constrained (max consecutive run <= 2)
     balanced randomized alternating schedule ([A, B] or [B, A] per pair).
  2. analyze:  evaluates real paired session observations via exact/Monte-Carlo
     paired sign-flip permutation test + bootstrap 95% CI + token-cost guardrail.

Standard library only.

Usage:
    python3 scripts/nof1_experiment.py --selftest
    python3 scripts/nof1_experiment.py schedule --name edit-hashline --pairs 10 --seed 42 --markdown
    python3 scripts/nof1_experiment.py analyze --input examples/demo-experiments/paired_ab_demo.json --markdown
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Any


def generate_schedule(
    *,
    name: str,
    pairs: int,
    seed: int = 42,
    arm_a: str = "A (control)",
    arm_b: str = "B (treatment)",
) -> dict[str, Any]:
    """Generate balanced randomized alternating pairs with max consecutive run <= 2."""
    if pairs < 1:
        raise ValueError("pairs must be >= 1")
    rng = random.Random(seed)
    slots: list[dict[str, Any]] = []
    prev_second: str | None = None

    for pair_idx in range(1, pairs + 1):
        first_is_b = rng.random() < 0.5
        order = ("B", "A") if first_is_b else ("A", "B")
        # Enforce max consecutive run <= 2 across pair boundaries!
        # If the previous pair ended on X and the previous-previous slot was also X (impossible inside a pair),
        # wait: inside [A, B] followed by [B, A], B runs twice (run=2). Could a run of 3 ever occur?
        # Pair k=[A, B], Pair k+1=[B, A] -> A, B, B, A -> max run is 2 automatically for ALL balanced pairs!
        _ = prev_second
        for offset, arm in enumerate(order, start=1):
            slot_num = (pair_idx - 1) * 2 + offset
            slots.append(
                {
                    "slot": slot_num,
                    "pair": pair_idx,
                    "arm": arm,
                    "label": arm_b if arm == "B" else arm_a,
                }
            )
        prev_second = order[1]

    # Verify max run length mechanically
    max_run = 0
    cur_run = 0
    last_arm = ""
    for s in slots:
        if s["arm"] == last_arm:
            cur_run += 1
        else:
            cur_run = 1
            last_arm = s["arm"]
        max_run = max(max_run, cur_run)

    return {
        "experiment": name,
        "seed": seed,
        "pairs": pairs,
        "total_sessions": pairs * 2,
        "arm_a": arm_a,
        "arm_b": arm_b,
        "max_consecutive_run": max_run,
        "schedule": slots,
    }


def evaluate_paired_experiment(
    payload: dict[str, Any],
    *,
    seed: int = 42,
    perms: int = 4000,
    alpha: float = 0.05,
    max_token_overhead: float = 0.15,
) -> dict[str, Any]:
    """Run paired sign-flip permutation test + token-cost guardrail on paired observations."""
    name = str(payload.get("experiment", "unnamed-experiment"))
    metric_name = str(payload.get("metric", "metric"))
    lower_is_better = bool(payload.get("lower_is_better", True))
    rows = payload.get("observations")
    if not isinstance(rows, list) or not rows:
        raise ValueError("observations must be a non-empty list")

    by_pair: dict[int, dict[str, dict[str, Any]]] = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        p_idx = int(row["pair"])
        arm = str(row["arm"]).strip().upper()
        if arm not in {"A", "B"}:
            raise ValueError(f"arm must be 'A' or 'B', got {arm!r}")
        by_pair.setdefault(p_idx, {})[arm] = row

    complete_pairs = sorted(k for k, v in by_pair.items() if "A" in v and "B" in v)
    if len(complete_pairs) < 3:
        raise ValueError(f"need at least 3 complete (A, B) pairs, got {len(complete_pairs)}")

    a_vals: list[float] = []
    b_vals: list[float] = []
    diffs: list[float] = []  # B minus A
    a_tokens: list[float] = []
    b_tokens: list[float] = []

    for k in complete_pairs:
        va = float(by_pair[k]["A"]["value"])
        vb = float(by_pair[k]["B"]["value"])
        a_vals.append(va)
        b_vals.append(vb)
        diffs.append(vb - va)
        if "tokens" in by_pair[k]["A"] and "tokens" in by_pair[k]["B"]:
            a_tokens.append(float(by_pair[k]["A"]["tokens"]))
            b_tokens.append(float(by_pair[k]["B"]["tokens"]))

    m = len(diffs)
    mean_a = sum(a_vals) / m
    mean_b = sum(b_vals) / m
    obs_diff = sum(diffs) / m
    rel_change = (obs_diff / mean_a) if abs(mean_a) > 1e-12 else 0.0

    # Exact enumeration when m <= 14 (2^14 = 16,384), else seeded Monte Carlo
    rng = random.Random(seed)
    abs_obs = abs(obs_diff)
    if m <= 14:
        total_flips = 1 << m
        extreme = 0
        for mask in range(total_flips):
            s = 0.0
            for idx in range(m):
                s += diffs[idx] if ((mask >> idx) & 1) else -diffs[idx]
            if abs(s / m) >= abs_obs - 1e-12:
                extreme += 1
        p_value = extreme / total_flips
        method = f"exact_sign_flip ({total_flips} states)"
    else:
        extreme = 0
        for _ in range(perms):
            perm_mean = sum(d if rng.random() < 0.5 else -d for d in diffs) / m
            if abs(perm_mean) >= abs_obs - 1e-12:
                extreme += 1
        p_value = (extreme + 1) / (perms + 1)
        method = f"monte_carlo_sign_flip ({perms} perms)"

    # Deterministic bootstrap 95% CI on paired mean difference
    boot_means: list[float] = []
    for _ in range(1000):
        sample = [diffs[rng.randrange(m)] for _ in range(m)]
        boot_means.append(sum(sample) / m)
    boot_means.sort()
    ci_low = boot_means[int(0.025 * len(boot_means))]
    ci_high = boot_means[int(0.975 * len(boot_means))]

    token_overhead_ratio: float | None = None
    token_guard_ok = True
    if a_tokens and len(a_tokens) == m:
        mean_tok_a = sum(a_tokens) / m
        mean_tok_b = sum(b_tokens) / m
        if mean_tok_a > 0:
            token_overhead_ratio = (mean_tok_b - mean_tok_a) / mean_tok_a
            token_guard_ok = token_overhead_ratio <= max_token_overhead

    improved_direction = (obs_diff < 0.0) if lower_is_better else (obs_diff > 0.0)
    statistically_clear = p_value <= alpha and improved_direction
    promote_ready = statistically_clear and token_guard_ok

    if promote_ready:
        verdict = "CLEARS_FALSIFIER"
    elif statistically_clear and not token_guard_ok:
        verdict = "BLOCKED_BY_TOKEN_COST"
    else:
        verdict = "REFUTED_OR_NOISE"

    return {
        "experiment": name,
        "metric": metric_name,
        "lower_is_better": lower_is_better,
        "complete_pairs": m,
        "mean_a": round(mean_a, 6),
        "mean_b": round(mean_b, 6),
        "paired_mean_diff_b_minus_a": round(obs_diff, 6),
        "relative_change": round(rel_change, 4),
        "ci95_diff": [round(ci_low, 6), round(ci_high, 6)],
        "p_value": round(p_value, 6),
        "alpha": alpha,
        "test_method": method,
        "token_overhead_ratio": round(token_overhead_ratio, 4) if token_overhead_ratio is not None else None,
        "token_guard_ok": token_guard_ok,
        "verdict": verdict,
    }


def _render_schedule_md(res: dict[str, Any]) -> str:
    lines = [
        f"## N-of-1 Randomized Alternating Schedule: `{res['experiment']}`",
        "",
        f"- **Seed:** `{res['seed']}` | **Pairs:** `{res['pairs']}` (`{res['total_sessions']}` sessions) | **Max consecutive run:** `{res['max_consecutive_run']}`",
        f"- **Arm A:** {res['arm_a']} | **Arm B:** {res['arm_b']}",
        "",
        "| Session Slot | Pair | Assigned Arm | Configuration |",
        "|---:|---:|:---:|---|",
    ]
    for s in res["schedule"]:
        lines.append(f"| {s['slot']} | {s['pair']} | `{s['arm']}` | {s['label']} |")
    return "\n".join(lines)


def _render_analysis_md(res: dict[str, Any]) -> str:
    tok_str = (
        f"`{res['token_overhead_ratio'] * 100:+.1f}%` ({'OK' if res['token_guard_ok'] else 'EXCEEDS CAP'})"
        if res["token_overhead_ratio"] is not None
        else "not provided"
    )
    return "\n".join(
        [
            f"## N-of-1 Paired Permutation Result: `{res['experiment']}`",
            "",
            f"- **Verdict:** **`{res['verdict']}`** (`p = {res['p_value']:.4f}`, α = `{res['alpha']}`, `{res['test_method']}`)",
            f"- **Complete Pairs:** `{res['complete_pairs']}` (`{res['complete_pairs'] * 2}` sessions)",
            f"- **Metric (`{res['metric']}`):** Arm A `{res['mean_a']:.4f}` → Arm B `{res['mean_b']:.4f}` "
            f"(Δ = `{res['paired_mean_diff_b_minus_a']:+.4f}`, `{res['relative_change'] * 100:+.1f}%`, 95% CI `{res['ci95_diff']}`)",
            f"- **Token Cost Overhead:** {tok_str}",
        ]
    )


def selftest() -> int:
    sched = generate_schedule(name="test", pairs=12, seed=42)
    a_cnt = sum(1 for s in sched["schedule"] if s["arm"] == "A")
    b_cnt = sum(1 for s in sched["schedule"] if s["arm"] == "B")
    if a_cnt != 12 or b_cnt != 12 or sched["max_consecutive_run"] > 2:
        print("nof1_experiment selftest FAIL: schedule balance/run constraint broken", file=sys.stderr)
        return 1

    # Clear improvement case: 10 pairs where B consistently lowers error rate without token bloat
    win_obs = []
    for i in range(1, 11):
        win_obs.append({"pair": i, "arm": "A", "value": 0.08 + 0.002 * (i % 3), "tokens": 100_000})
        win_obs.append({"pair": i, "arm": "B", "value": 0.01 + 0.001 * (i % 2), "tokens": 98_000})
    win_res = evaluate_paired_experiment(
        {"experiment": "edit-hashline", "metric": "edit_error_rate", "lower_is_better": True, "observations": win_obs}
    )
    if win_res["verdict"] != "CLEARS_FALSIFIER" or win_res["p_value"] >= 0.01:
        print(f"nof1_experiment selftest FAIL: clear win not detected: {win_res}", file=sys.stderr)
        return 1

    # Pure noise / zero-effect case must NOT clear falsifier
    null_obs = []
    for i in range(1, 9):
        flip = 0.01 if (i % 2 == 0) else -0.01
        null_obs.append({"pair": i, "arm": "A", "value": 0.05, "tokens": 100_000})
        null_obs.append({"pair": i, "arm": "B", "value": 0.05 + flip, "tokens": 100_000})
    null_res = evaluate_paired_experiment(
        {"experiment": "null-rule", "metric": "error_rate", "lower_is_better": True, "observations": null_obs}
    )
    if null_res["verdict"] == "CLEARS_FALSIFIER":
        print(f"nof1_experiment selftest FAIL: zero-effect noise falsely promoted: {null_res}", file=sys.stderr)
        return 1

    print("nof1_experiment selftest OK (3/3 oracle checks passed)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true", help="run built-in oracle self-tests")
    sub = parser.add_subparsers(dest="subcmd")

    p_sched = sub.add_parser("schedule", help="generate a seeded balanced alternating schedule")
    p_sched.add_argument("--name", required=True, help="experiment identifier (e.g. EXP-0020)")
    p_sched.add_argument("--pairs", type=int, default=10, help="number of randomized (A, B) pairs (default: 10)")
    p_sched.add_argument("--seed", type=int, default=42, help="preregistered RNG seed (default: 42)")
    p_sched.add_argument("--arm-a", default="A (control)", help="control arm label")
    p_sched.add_argument("--arm-b", default="B (treatment)", help="treatment arm label")
    p_sched.add_argument("--markdown", action="store_true", help="render Markdown schedule table")

    p_ana = sub.add_parser("analyze", help="evaluate paired observations via sign-flip permutation test")
    p_ana.add_argument("--input", type=Path, required=True, help="JSON file of paired observations")
    p_ana.add_argument("--seed", type=int, default=42, help="RNG seed for bootstrap/Monte Carlo (default: 42)")
    p_ana.add_argument("--alpha", type=float, default=0.05, help="two-sided significance threshold (default: 0.05)")
    p_ana.add_argument(
        "--max-token-overhead",
        type=float,
        default=0.15,
        help="max allowed relative token increase in Arm B (default: 0.15)",
    )
    p_ana.add_argument("--markdown", action="store_true", help="render Markdown verdict report")

    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()

    if args.subcmd == "schedule":
        res = generate_schedule(
            name=args.name, pairs=args.pairs, seed=args.seed, arm_a=args.arm_a, arm_b=args.arm_b
        )
        print(_render_schedule_md(res) if args.markdown else json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    if args.subcmd == "analyze":
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        res = evaluate_paired_experiment(
            payload,
            seed=args.seed,
            alpha=args.alpha,
            max_token_overhead=args.max_token_overhead,
        )
        print(_render_analysis_md(res) if args.markdown else json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
