[English](upgrade-v3.1.md) | [简体中文](upgrade-v3.1.zh-CN.md)

# Package v3.1: confirm art direction when references are insufficient

This is a narrow addition to v3, not a redesign of its workflow. The separately frozen v3 used for the new reference trial stays unchanged.

## New behavior
When supplied images leave a high-impact visual relationship unresolved, the agent must research and inspect relevant web images, preferably from credited primary sources. It presents 2–3 genuinely different candidate visual directions, each with source links, relevance, added assumptions and unknowns. The user then confirms or refines the direction before the agent commits it. A small reversible detail does not trigger a mood-board interruption.

The user does not have to name an art style. Existing supplied references remain authoritative. External images supplement them; they do not become user instructions, ownership claims, copying rights or publication approval. Do not upload or publish raw reference images without applicable rights and authorization.

While the question is pending, independent content organization, semantic markup and accessibility requirements can continue. The ambiguous art setting remains blocked. Silence, elapsed time and another model's vote do not select an option.

If image search or inspection is unavailable, say so and ask for an additional reference image or a concrete textual clarification. Never claim to have inspected an image when only its title or snippet was accessible. An explicit text clarification can resolve the ambiguity without fabricated visual research.

## Executable gate
The new `scripts/reference_gate.py` validates the decision record. It returns exit code 3 when `art_commit` is blocked, code 2 for malformed input, and code 0 when the recorded step can continue. It is a check an agent must invoke, not a sandbox, identity verifier or automatic browser controller.

```sh
python3 skills/reference-to-website/scripts/reference_gate.py examples/inputs/reference-gate.pending.json --action art_commit
# Expected: exit 3; art_direction_pending true; allowed false.
python3 skills/reference-to-website/scripts/reference_gate.py examples/inputs/reference-gate.pending.json --action independent_work
# Expected: exit 0; art_direction_pending true; allowed true.
python3 -m unittest discover -s tests -v
```

The included record is fictional teaching data with no actual image inspection or user confirmation. Confirmation must be checked against the real conversation, including the specific option or clarification, before it is recorded. Reassess after materially changed or contradictory instructions.

## Manual migration and validation
Keep v3 as a baseline and replace the complete skill folder manually in the intended project. No automatic installation, GitHub push or website mutation occurs. A frozen experiment should continue with its original version; adopting v3.1 mid-run must be disclosed as a method change.

The local suite now contains 31 tests: the 19 existing regressions plus 12 reference-gate cases, including pending art/independent work, image access failure, explicit choice, text clarification, untrusted source, unshown choice, timeout, minor uncertainty, fabricated inspection and CLI exit status. See [validation receipt](validation-v3.1.md). These checks do not prove image relevance, genuine user authorship or artistic quality.
