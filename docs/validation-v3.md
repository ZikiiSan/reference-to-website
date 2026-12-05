# Validation receipt / 实际验证记录

Date: 2026-10-12. Release: package v3 (not a Library version).

## Actual checks
- Python standard-library suite: 19 tests covering the retained baseline package/record helper and new feedback/diversity behavior. Final run passes after all referenced documents exist.
- Codex generic authoring validator: `quick_validate.py skills/reference-to-website` reports “Skill is valid!” This is a package-structure check, not installation or design certification.
- Independent adversarial feedback review: 19 probes pass after one defect was found and repaired. The defect allowed unrecorded edits to current constraints; the fix replays and binds the full revision chain and current state. A regression test now rejects that edit.
- Independent declared-structure review: four fixtures cover valid alternatives, too few alternatives, identical axes and two cosmetic-axis differences. These are record checks, not semantic visual inspection.
- The fictional feedback example actually runs through init, propose, reviewed apply, reload, rollback and validation. Script-level instruction-like text remains inert; no model/publisher/integration is invoked.
- Four-site diagnostic fixture checks retain shared structural axes and distinct interactions; these check the hand-coded audit record, not websites or reference fidelity.
- Existing four websites were inspected in a real cloud browser for desktop structure and selected interaction states. See the separate diagnostic for exact tested and untested behaviors.

## What is not claimed
No old website was rebuilt with v3. The four sites' original references and full generation records were unavailable for this audit. Desktop observations are not mobile, keyboard, performance or full accessibility passes. The fixture feedback is not real user feedback. No automatic installation, GitHub action, website publication or global preference promotion occurred. Artistic quality and actual reference fidelity require a new end-to-end trial with available references and user feedback.

The independent review also found that a newly created proposal can repeat already-applied feedback, producing a redundant revision. This is not destructive and stale exact-proposal replay is blocked; avoid generating redundant proposals. The ledger is single-writer and supports accidental-drift detection, not tamper-proof signing or crash-transaction recovery.

## Reproduce
From the package root:

```sh
python3 -m unittest discover -s tests -v
python3 skills/reference-to-website/scripts/design_check.py examples/inputs/candidates.example.json
```

Use the bilingual upgrade guide for the exact local feedback demonstration. All tests are local and use no service credentials. Browser results were human-readable tool observations, not recreated by these Python tests.
