# Repository rules for agents

This repository is a small, theory-level research prototype. Read `README.zh-CN.md` and `theory.zh-CN.md` before editing.

1. Write only claims the maintainer can source: a page in a cited paper, a file in the `v0-archive` tag, or a log. If you cannot point to the source, do not write the claim.
2. Never invent a citation, a page number, a version, or a score. If you did not read the source, label the claim unverified.
3. Do not change the two claims or their failure criteria in `theory.zh-CN.md`. Record any change in its revision log, with the date and the reason.
4. Never commit raw logs, prompts, private hosts, home paths, or secrets. Run `python3 scripts/audit.py` before you finish.
5. This repository has a single maintainer: commit and push directly to `main`. Force-push is forbidden.
