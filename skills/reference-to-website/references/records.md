# Small records that improve reproducibility

Use these formats in project-local files; adapt size to the task. Never store credentials or private reasoning. Protect exact prompts containing private user information; redact only the shareable export, mark the redaction, and never claim its hash is the original's.

## Evidence contract
Each claim: `id`, `label` (observed/user_explicit/hypothesis/unknown), `claim`, `source` (file/frame/timestamp/message), `scope` (artifact/preference), `strength` (hard/soft/none), `uncertainty`, `check`.

For hypotheses, identify a test or reversible assumption; for unknowns, identify what is missing. User-explicit must have actual user provenance. Hard requirements must trace to an explicit requirement or a justified technical/safety constraint.

## Iteration record
`baseline_hash`, `candidate_hash`, `target_claims`, `allowed_changes`, `preserved_invariants`, `actual_action_or_prompt_file`, `tool_receipt`, `observed_results`, `regressions`, `decision`, `human_preference_status`.

## Optional helper
Python 3.9+ standard library, local filesystem only; run from any directory. Paths below are illustrative. Use one writer, not concurrent captures.

```
python /path/to/skill/scripts/experiment.py init /path/to/run
python /path/to/skill/scripts/experiment.py capture /path/to/run --kind prompt --file actual-prompt.txt --note "Saved before dispatch; target builder A"
# Send these exact bytes using the available authorized builder tool.
python /path/to/skill/scripts/experiment.py capture /path/to/run --kind receipt --file tool-result.json --note "Actual response to builder A invocation"
python /path/to/skill/scripts/experiment.py capture /path/to/run --kind output --file build.zip --note "Returned source archive; screenshots recorded separately"
python /path/to/skill/scripts/experiment.py validate /path/to/run
python /path/to/skill/scripts/experiment.py freeze /path/to/method /path/to/separate-snapshot-v0
python /path/to/skill/scripts/experiment.py verify /path/to/separate-snapshot-v0
```

Write the actual prompt to a file before dispatch, then capture it. If prompts are assembled dynamically, save the final sent string, not the template. A hash only identifies bytes; a tool receipt establishes execution more directly. Captures record capture time, not presumed creation or dispatch time. Outputs should include source archive/hash, rendered screenshots and applicable test receipts.

The helper checks record structure and artifact hashes only. It does not validate semantic evidence, permission, truth, human taste, dispatch or record completeness. The freeze refuses overwrite and symlinks, preserves the complete source tree and detects accidental drift. It is not a security boundary or signed attestation. Keep snapshots out of the source tree and exclude secrets, dependencies and irrelevant files by preparing a minimal source folder before freezing. No automatic installation, publication, API calls or credential setup occurs.
