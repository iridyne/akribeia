# Pull request

## What this changes

<!-- One paragraph. Name the claim IDs. -->

## Evidence

- Claim(s):
- Experiment:
- Result / expected result:
- Falsifier:

## Verification

- [ ] `python3 scripts/audit.py --selftest` and `python3 scripts/audit.py`
- [ ] `python3 -m unittest discover -s tests`
- [ ] OMP prompt assertion probe, if a rule changed
- [ ] No secrets, raw prompts, private hosts, or home paths

## Rollback

<!-- How to undo this in one step. -->

## Risks

<!-- Confounds, cost, and what would make you revert. -->