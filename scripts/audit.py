#!/usr/bin/env python3
"""Secret, private-IP, and home-path scan for this public repository (D-005).

Standard library only. Exit code 1 on any hit.

    python3 scripts/audit.py
    python3 scripts/audit.py --selftest
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path


def resolve_root() -> Path:
    """Repo root: AKRIBEIA_ROOT, else the nearest ancestor of cwd holding claims/.

    Needed because an installed console script lives in site-packages, where the
    repository is not; the scan belongs to whichever checkout you are standing in.
    """
    override = os.environ.get("AKRIBEIA_ROOT", "").strip()
    if override:
        return Path(override).expanduser().resolve()
    here = Path(__file__).resolve().parent
    for candidate in (here.parent, Path.cwd(), *Path.cwd().parents):
        if (candidate / "claims").is_dir():
            return candidate
    return here.parent


ROOT = resolve_root()

SECRET_PATTERNS = [
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API key"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
    (re.compile(r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"), "private IPv4"),
    (re.compile(r"/Users/[A-Za-z0-9._-]+"), "home-directory path"),
]
TEXT_SUFFIXES = {".md", ".toml", ".jsonl", ".py", ".sh", ".yml", ".yaml", ".cff", ".txt", ".svg"}


def find_secret(text: str) -> tuple[str, str] | None:
    for pattern, label in SECRET_PATTERNS:
        match = pattern.search(text)
        if match:
            return label, match.group(0)[:24]
    return None


def scan_secrets(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        if ".git" in path.parts or "data" in path.parts:
            continue
        hit = find_secret(path.read_text(encoding="utf-8", errors="ignore"))
        if hit:
            errors.append(f"{path.relative_to(root)}: possible {hit[0]}: {hit[1]!r}")
    return errors


def selftest() -> int:
    # Fixtures are assembled at runtime so this file never matches its own scan.
    known_bad = [
        "sk-" + "a" * 24,
        "ghp_" + "b" * 24,
        "AKIA" + "C" * 16,
        "-----BEGIN RSA " + "PRIVATE KEY-----",
        "10." + "0.0.1",
        "/Users/" + "someone/repo",
    ]
    missed = [sample for sample in known_bad if find_secret(sample) is None]
    false_hit = find_secret("see docs/method.md and ~/repo; version 10.2")
    if missed or false_hit:
        print(f"selftest FAIL: missed {missed!r}, false hit {false_hit!r}", file=sys.stderr)
        return 1
    print("selftest OK")
    return 0


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    errors = scan_secrets()
    if errors:
        print("FAIL", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print("secret scan OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
