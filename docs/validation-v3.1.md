# v3.1 validation / 实际验证

Date: 2026-10-12. This release adds only the reference-insufficiency research and confirmation gate; frozen v3 remains a separate experiment baseline.

- Independent review: 15 CLI fixtures passed, including blocked/pending decisions, explicit resolutions, invalid sources, input immutability and inert instruction-like text.
- Codex generic skill validator reports “Skill is valid!”; frozen v3 still matches its original manifest hash.
- Local Python suite: 31 tests pass (19 retained + 12 new gate tests).
- Pending fictional art decision: CLI returns exit code 3 and `allowed: false`.
- Same pending record, independent-work action: exit code 0; pending status remains true.
- New tests cover explicit shown-option confirmation, explicit text clarification, search-before-confirmation, unavailable images, untrusted confirmation, unknown options, no timeout approval, low-impact/sufficient references, uninspected images, excessive options, contradictory access claims, extra fields and exact integer schema versions.
- All image and user-choice fixtures in these automated tests are synthetic. No live image search or real user confirmation is claimed by the tests.
- The script validates records only. It cannot authenticate a user, inspect an image or force another agent to obey the result.

Use the commands in the bilingual upgrade guide to reproduce the checks. See `validation-v3.1-output.txt` for actual test output. The v3 documentation and its original receipts are retained as history, not silently relabeled as v3.1 evidence.
