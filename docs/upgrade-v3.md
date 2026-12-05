[English](upgrade-v3.md) | [简体中文](upgrade-v3.zh-CN.md)

# Upgrade to package v3

## What changed, and why
The earlier package already required evidence, browser checks and bounded iterations, and expressly rejected universal intros, sound and motifs. It did not require structurally different candidates, operationalize artistic/mixed-style interpretation, or provide a working feedback-to-constraints update. Those are concrete method gaps. Four similar-looking outputs alone do not prove that the skill caused the similarity: original references and complete execution logs are missing for that diagnosis.

v3 adds:
- Evidence → artistic principle → composition/space/narrative/motion/interaction → implementation and acceptance checks.
- Eleven source-backed art families/lenses and layer-specific mixed-influence hypotheses, with confidence and alternatives. The user need not name styles.
- Three structurally different hypotheses before a major design, and cross-case diversity review. This is not three palettes or three required full builds.
- A project-local feedback CLI that validates inputs, proposes reviewed constraints, rejects stale baselines, records revisions and restores earlier constraints.
- Tests for state/revision behavior, source types, inert instruction-like text, path boundaries, tampering and cosmetic-only candidate duplication.

## Manual migration
Keep your current package and any approved website source as a baseline. Review the new folder, then manually replace the complete `skills/reference-to-website` folder in your chosen project's skill location. Keep all its supporting references and scripts. No installer, account access, GitHub push, skill-directory synchronization or publication is performed by this package. The package label v3 is independent of Library version numbers. Existing example websites and historical records remain unchanged.

The shortest input is: `$reference-to-website 用这个参考做网站。` Attach the images/video. Add purpose or real content only if you already know it. The agent should infer and test design hypotheses; it should ask a few consequential questions rather than demand an art-history diagnosis.

## Feedback demo
The included `examples/inputs/feedback.example.json` is fictional teaching data, not the user's actual preference. It asks for a continuous viewing path instead of an equal-weight card index. Run from this repository root, creating an isolated demo project first:

```sh
mkdir feedback-demo
python3 skills/reference-to-website/scripts/feedback.py init feedback-demo --name fictional-feedback-demo
python3 skills/reference-to-website/scripts/feedback.py propose feedback-demo --feedback examples/inputs/feedback.example.json --out feedback-demo/.reference-design/proposal-01.json
# Review the proposed interpretation and checks, then:
python3 skills/reference-to-website/scripts/feedback.py apply feedback-demo --proposal feedback-demo/.reference-design/proposal-01.json --reviewed
python3 skills/reference-to-website/scripts/feedback.py show feedback-demo
python3 skills/reference-to-website/scripts/feedback.py rollback feedback-demo --to 0 --reviewed
python3 skills/reference-to-website/scripts/feedback.py validate feedback-demo
```

Revision 1 remembers this project's proposed architecture/navigation constraint; revision 2 restores the empty initial constraints. Read it at the next iteration. Website source is changed separately, with actual browser testing. Rollback here restores learned constraints, not website code. No model weights or global skill instructions change. Source identity and meaningful interpretation still require the agent's review; JSON labels cannot authenticate a user.

To propose a general skill improvement, gather independent evidence, counterexamples and regressions, then request a separate explicit promotion review. The helper deliberately has no global promotion or publication command.

## Verification and limits
Run `python3 -m unittest discover -s tests -v` and `python3 skills/reference-to-website/scripts/design_check.py examples/inputs/candidates.example.json`. See [validation receipt](validation-v3.md) for what was actually run, [four-site diagnostic](audit-four-sites.md) for observed baseline failures/differences, and [art reference](../skills/reference-to-website/references/art-principles.md) for sources.

A passing structural-record check only means declared descriptions differ; a synonym can evade it. Browser and human review must verify actual difference. Tests do not prove artistic quality, user satisfaction or fidelity to missing references. Old sites are diagnostic inputs, not rebuilt v3 outputs. An unseen-reference end-to-end test is a separate evaluation and must retain the frozen skill version and real evidence.
