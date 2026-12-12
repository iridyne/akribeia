#!/usr/bin/env python3
"""Entry & Exit Comprehension Gate for Akribeia.

Mechanically enforces Comprehension-Preserving Autonomy at the two points where
multi-hundred-turn agent runs fail human cognitive bandwidth:
  1. Entry (--mode entry): blocks rootless /tmp launches (F-008), missing source
     isolation boundaries (M2), unfrozen assumptions (M1), and missing witnesses.
  2. Exit  (--mode exit):  enforces dual-track delivery/ vs audit/ separation (M5),
     human reading-bandwidth caps, binary verdicts without coined hedged evasions (M4),
     and verified [E*] evidence anchors linking summary claims into the audit trail.

Standard library only.

Usage:
    python3 scripts/comprehension_gate.py --selftest
    python3 scripts/comprehension_gate.py --mode entry --contract examples/demo-contracts/entry_good.toml
    python3 scripts/comprehension_gate.py --mode exit \
        --delivery examples/demo-contracts/delivery_good.md \
        --audit examples/demo-contracts/audit_good.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path
from typing import Any

EPHEMERAL_ROOT_RE = re.compile(r"^(?:/private)?/tmp(?:/|$)|^/var/folders(?:/|$)|--private-tmp--")
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME|CHANGEME)\b|<[^>\n]{1,40}>", re.IGNORECASE)

BINARY_VERDICT_RE = re.compile(
    r"(?:^|\n)\s*(?:[-*#>\s]*)(?:\*\*)?(?:Verdict|Decision|结论|裁决)(?:\*\*)?\s*[:：]\s*(?:\*\*)?"
    r"(PASS|FAIL|GO|NO-GO|SUPPORTED|REFUTED|ACCEPT|REJECT|通过|不通过|采纳|驳回|成立|证伪)\b",
    re.IGNORECASE,
)

HEDGED_EVASION_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"可信[-—/／]不能判定"), "coined hedged non-verdict '可信-不能判定'"),
    (re.compile(r"credible[-—/ ]undecidable", re.IGNORECASE), "coined hedged non-verdict 'credible-undecidable'"),
    (re.compile(r"无法(?:给出|作出)?(?:明确)?定论"), "evasive non-conclusion"),
    (re.compile(r"大体可行但(?:暂难|无法)判定"), "hedged straddle verdict"),
    (re.compile(r"cannot\s+be\s+determined\s+either\s+way", re.IGNORECASE), "evasive non-verdict"),
    (re.compile(r"plausible\s+yet\s+undecidable", re.IGNORECASE), "hedged straddle verdict"),
)

EVIDENCE_ANCHOR_RE = re.compile(r"\[(E-?\d{1,3})\]")
DELIVERABLE_LINE_RE = re.compile(
    r"(?:^|\n)\s*(?:[-*#>\s]*)(?:\*\*)?(?:Deliverable|Artifact|Output|交付物|最终文件)(?:\*\*)?\s*[:：]\s*(\S+)",
    re.IGNORECASE,
)


def _is_nonempty_str_list(val: Any) -> bool:
    return isinstance(val, list) and len(val) > 0 and all(isinstance(x, str) and x.strip() for x in val)


def evaluate_entry_contract(contract: dict[str, Any]) -> dict[str, Any]:
    """Validate a pre-flight entry intent contract before high-autonomy execution."""
    checks: list[dict[str, Any]] = []

    def record(cid: str, ok: bool, detail: str) -> None:
        checks.append({"id": cid, "passed": ok, "detail": detail})

    # 1. Named workspace root (blocks rootless /tmp launches — F-008)
    ws = str(contract.get("workspace_root", "")).strip()
    if not ws:
        record("workspace-identity", False, "missing 'workspace_root'")
    elif EPHEMERAL_ROOT_RE.search(ws):
        record(
            "workspace-identity",
            False,
            f"rejected ephemeral root {ws!r} (F-008: rootless /tmp sessions incur 2.16x tool errors)",
        )
    elif PLACEHOLDER_RE.search(ws):
        record("workspace-identity", False, f"unfilled placeholder in workspace_root: {ws!r}")
    else:
        record("workspace-identity", True, f"named workspace {ws!r}")

    # 2. Data-source isolation boundary (prevents silent cross-source mixing — M2)
    sb = contract.get("source_boundary")
    if not isinstance(sb, dict):
        record("source-isolation", False, "missing [source_boundary] table")
    else:
        allowed = sb.get("allowed_sources")
        forbidden = sb.get("forbidden_sources")
        if not _is_nonempty_str_list(allowed):
            record("source-isolation", False, "source_boundary.allowed_sources must be a non-empty string list")
        elif not _is_nonempty_str_list(forbidden):
            record(
                "source-isolation",
                False,
                "source_boundary.forbidden_sources must name at least one excluded source/boundary",
            )
        else:
            overlap = set(s.strip() for s in allowed) & set(s.strip() for s in forbidden)
            if overlap:
                record("source-isolation", False, f"allowed and forbidden sources overlap: {sorted(overlap)}")
            else:
                record(
                    "source-isolation",
                    True,
                    f"{len(allowed)} allowed / {len(forbidden)} excluded source boundary items frozen",
                )

    # 3. Frozen assumptions / entity disambiguation (prevents 465-turn blind sprints — M1)
    assumptions = contract.get("frozen_assumptions")
    if not _is_nonempty_str_list(assumptions):
        record("frozen-assumptions", False, "'frozen_assumptions' must list >=1 explicit assumption")
    elif any(PLACEHOLDER_RE.search(a) for a in assumptions):
        record("frozen-assumptions", False, "'frozen_assumptions' contains unfilled TODO/<placeholder>")
    else:
        record("frozen-assumptions", True, f"{len(assumptions)} assumption(s) frozen before launch")

    # 4. Dual-track deliverables & positive witness
    deliv = contract.get("deliverables")
    if not isinstance(deliv, dict):
        record("dual-track-target", False, "missing [deliverables] table")
        record("positive-witness", False, "missing deliverables.positive_witness")
    else:
        d_path = str(deliv.get("delivery_path", "")).strip()
        a_path = str(deliv.get("audit_path", "")).strip()
        witness = str(deliv.get("positive_witness", "")).strip()
        if not d_path or not a_path:
            record("dual-track-target", False, "both delivery_path and audit_path are required")
        elif d_path == a_path:
            record("dual-track-target", False, "delivery_path and audit_path must be distinct files (M5)")
        elif PLACEHOLDER_RE.search(d_path) or PLACEHOLDER_RE.search(a_path):
            record("dual-track-target", False, "unfilled placeholder in deliverable paths")
        else:
            record("dual-track-target", True, f"delivery={d_path!r}, audit={a_path!r}")

        if len(witness) < 10 or PLACEHOLDER_RE.search(witness):
            record(
                "positive-witness",
                False,
                "deliverables.positive_witness must state a concrete >=10-char verification check",
            )
        else:
            record("positive-witness", True, "positive completion witness declared")

    passed = sum(1 for c in checks if c["passed"])
    return {
        "mode": "entry",
        "ok": passed == len(checks),
        "passed_count": passed,
        "total_count": len(checks),
        "checks": checks,
    }


def evaluate_exit_artifacts(
    delivery_text: str,
    audit_text: str,
    *,
    max_delivery_chars: int = 4500,
) -> dict[str, Any]:
    """Validate dual-track human delivery brief + audit evidence trail at turn closure."""
    checks: list[dict[str, Any]] = []

    def record(cid: str, ok: bool, detail: str) -> None:
        checks.append({"id": cid, "passed": ok, "detail": detail})

    d_clean = delivery_text.strip()
    a_clean = audit_text.strip()

    # 1. Human reading-bandwidth budget & dual-track non-duplication (M5)
    if not d_clean:
        record("bandwidth-budget", False, "delivery brief is empty")
    elif len(d_clean) > max_delivery_chars:
        record(
            "bandwidth-budget",
            False,
            f"delivery brief length {len(d_clean)} chars exceeds human bandwidth cap ({max_delivery_chars})",
        )
    else:
        record("bandwidth-budget", True, f"delivery brief within cap ({len(d_clean)}/{max_delivery_chars} chars)")

    if not a_clean:
        record("audit-separation", False, "audit trail is empty")
    elif a_clean == d_clean:
        record("audit-separation", False, "audit trail is an identical copy of delivery brief")
    else:
        record("audit-separation", True, f"distinct audit trail present ({len(a_clean)} chars)")

    # 2. Explicit binary/discrete verdict & anti-hedging gate (M4)
    hedges_hit = [label for pat, label in HEDGED_EVASION_PATTERNS if pat.search(d_clean)]
    verdict_match = BINARY_VERDICT_RE.search(d_clean)
    if hedges_hit:
        record("binary-verdict", False, f"blocked hedged evasion: {'; '.join(hedges_hit)}")
    elif not verdict_match:
        record(
            "binary-verdict",
            False,
            "missing explicit 'Verdict: PASS|FAIL|GO|NO-GO|SUPPORTED|REFUTED' (or Chinese '结论：通过|不通过|采纳|驳回') line",
        )
    else:
        record("binary-verdict", True, f"explicit verdict={verdict_match.group(1).upper()!r}, 0 hedged evasions")

    # 3. Evidence anchor integrity: every [E*] in delivery must resolve inside audit
    cited_anchors = sorted(set(EVIDENCE_ANCHOR_RE.findall(d_clean)))
    audit_anchors = set(EVIDENCE_ANCHOR_RE.findall(a_clean))
    if not cited_anchors:
        record(
            "evidence-anchors",
            False,
            "delivery cites 0 [E*] evidence anchors into the audit trail (unanchored summary)",
        )
    else:
        dangling = [a for a in cited_anchors if a not in audit_anchors]
        if dangling:
            record(
                "evidence-anchors",
                False,
                f"dangling evidence anchor(s) missing from audit trail: {', '.join(dangling)}",
            )
        else:
            record(
                "evidence-anchors",
                True,
                f"all {len(cited_anchors)} cited anchor(s) ({', '.join(cited_anchors)}) resolved in audit trail",
            )

    # 4. Canonical deliverable path surfaced cleanly (M5)
    deliv_line = DELIVERABLE_LINE_RE.search(d_clean)
    if not deliv_line or PLACEHOLDER_RE.search(deliv_line.group(1)):
        record("canonical-deliverable", False, "missing explicit 'Deliverable: <path>' (or '交付物：<path>') line")
    else:
        record("canonical-deliverable", True, f"deliverable surfaced: {deliv_line.group(1)}")

    passed = sum(1 for c in checks if c["passed"])
    return {
        "mode": "exit",
        "ok": passed == len(checks),
        "passed_count": passed,
        "total_count": len(checks),
        "checks": checks,
    }


def _print_result(res: dict[str, Any]) -> None:
    status = "PASS" if res["ok"] else "FAIL"
    print(f"Akribeia comprehension gate ({res['mode']}): {status} ({res['passed_count']}/{res['total_count']})")
    for c in res["checks"]:
        tag = "OK" if c["passed"] else "FAIL"
        print(f"  [{tag}] {c['id']}: {c['detail']}")


def selftest() -> int:
    good_entry = {
        "workspace_root": "projects/model-audit",
        "source_boundary": {
            "allowed_sources": ["data/canonical_cohort.parquet"],
            "forbidden_sources": ["external_drafts/unverified_attachment.xlsx"],
        },
        "frozen_assumptions": ["Rehearsal watermark figures are synthetic fixtures, not production defects."],
        "deliverables": {
            "delivery_path": "outputs/delivery_brief.md",
            "audit_path": "outputs/audit_trail.md",
            "positive_witness": "comprehension_gate.py --mode exit exits 0 with all [E*] anchors resolved",
        },
    }
    if not evaluate_entry_contract(good_entry)["ok"]:
        print("comprehension_gate selftest FAIL: valid entry contract rejected", file=sys.stderr)
        return 1

    bad_entry = dict(good_entry, workspace_root="/private/tmp/quick-run")
    if evaluate_entry_contract(bad_entry)["ok"]:
        print("comprehension_gate selftest FAIL: /private/tmp entry contract accepted", file=sys.stderr)
        return 1

    good_delivery = (
        "# Audit Decision Brief\n\n"
        "Verdict: PASS\n"
        "Deliverable: `outputs/delivery_brief.md`\n\n"
        "- Primary cohort schema matches frozen baseline (`0` row drift) [E1].\n"
        "- External attachment excluded per source boundary [E2].\n"
    )
    good_audit = (
        "# Audit Evidence Trail\n\n"
        "## [E1] Cohort Schema Hash Check\nSHA-256 verified across 1,240 rows.\n\n"
        "## [E2] Source Isolation Log\nZero reads issued outside `data/canonical_cohort.parquet`.\n"
    )
    if not evaluate_exit_artifacts(good_delivery, good_audit)["ok"]:
        print("comprehension_gate selftest FAIL: valid dual-track exit rejected", file=sys.stderr)
        return 1

    bad_hedged_delivery = (
        "# Audit Decision Brief\n\n"
        "结论：可信-不能判定\n"
        "Deliverable: `outputs/delivery_brief.md`\n\n"
        "- Numbers look mostly fine [E99].\n"
    )
    bad_res = evaluate_exit_artifacts(bad_hedged_delivery, good_audit)
    if bad_res["ok"]:
        print("comprehension_gate selftest FAIL: hedged + dangling-anchor exit accepted", file=sys.stderr)
        return 1

    print("comprehension_gate selftest OK (4/4 oracle checks passed)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true", help="run built-in known-good/known-bad oracle checks")
    parser.add_argument("--mode", choices=("entry", "exit"), help="gate pre-flight entry contract or dual-track exit")
    parser.add_argument("--contract", type=Path, help="TOML/JSON entry contract file (for --mode entry)")
    parser.add_argument("--delivery", type=Path, help="human-facing delivery brief Markdown (for --mode exit)")
    parser.add_argument("--audit", type=Path, help="machine/traceable audit trail Markdown (for --mode exit)")
    parser.add_argument("--max-chars", type=int, default=4500, help="max chars for delivery brief (default: 4500)")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON result")
    args = parser.parse_args(argv)

    if args.selftest:
        return selftest()

    if not args.mode:
        parser.error("either --selftest or --mode {entry,exit} is required")

    if args.mode == "entry":
        if not args.contract:
            parser.error("--contract is required when --mode entry")
        if args.contract.suffix.lower() == ".json":
            data = json.loads(args.contract.read_text(encoding="utf-8"))
        else:
            with args.contract.open("rb") as h:
                data = tomllib.load(h)
        res = evaluate_entry_contract(data)
    else:
        if not args.delivery or not args.audit:
            parser.error("--delivery and --audit are both required when --mode exit")
        res = evaluate_exit_artifacts(
            args.delivery.read_text(encoding="utf-8"),
            args.audit.read_text(encoding="utf-8"),
            max_delivery_chars=args.max_chars,
        )

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        _print_result(res)
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
