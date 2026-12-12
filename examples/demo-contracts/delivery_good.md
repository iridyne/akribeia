# Release Verification Decision Brief

Verdict: PASS
Deliverable: `outputs/release_verification_v1.md`

## Core Decisions & Causal Summary

- **Schema & Row Integrity:** Canonical cohort tables (`1,240` records) passed deterministic hash and null-rate checks with `0` cross-source contamination [E1].
- **Rendered Visual Check:** Rendered PDF pages (`3/3`) show zero clipped figures or overlapping captions [E2].
- **Action Required from Human:** Safe to approve release tag; no open trade-offs remain.
