[English](method.md) | [简体中文](method.zh-CN.md) · [Home](../README.md)

# Method: evidence-linked website iteration

## What changes, and what does not

The model's parameters stay fixed. Each iteration updates the website, observations, explicit design constraints, and revisable hypotheses. This is in-context adaptation, not reinforcement learning, gradient training, a fitted preference model, or a calibrated aesthetic reward.

[GPT-Policy: In-Context Robot Learning with VLM Agents](https://cheng-haha.github.io/GPT-Policy/) motivates preserving task-relevant transitions and feeding actual execution results back into the next decision. Its robotics experiments do not establish website quality or designer satisfaction. [Author-provided paper](https://cheng-haha.github.io/GPT-Policy/paper.pdf?v=20260915-repository-rename).

Separating multiple objectives from human utility is also informed by [Multi-Objective Bayesian Optimization with Active Preference Learning](https://arxiv.org/abs/2311.13460). This package does not implement that paper's Bayesian optimization or utility estimator. Active clarification and the website-specific contract below are engineering proposals, not conclusions demonstrated by those papers.

## Four evidence labels

- `observed`: visible or measured in an identified file, frame, timestamp, or browser state
- `user_explicit`: actual user requirement or feedback with provenance
- `hypothesis`: an interpretation/adaptation, labelled as revisable
- `unknown`: unavailable, unsampled, unmeasured, or unspecified

Keep **artifact state** separate from **human preference**. A panel currently being transparent does not prove the user wants it transparent. A reference containing sound does not authorize adding sound everywhere. A style adjective is not a buildable contract.

## The practical loop

1. Inspect tools, references, existing project and permissions. Use local/private preview by default.
2. Compile a short contract: purpose/actions, composition/hierarchy, type, color/material/light, interaction states/transitions, responsive translation, preserved invariants, editable scope and assumptions. Trace important requirements to evidence.
3. Ask only high-value questions: would the answer change architecture, major composition, content or publication? Can existing evidence answer it? Is a wrong assumption reversible? Necessary authorization is never skipped to meet a question budget.
4. Preserve a baseline. Implement the smallest coherent hypothesis, keeping unrelated features fixed.
5. Build and inspect actual rendered states. Compare at matching viewport, zoom and interaction phase; repair or revert. A accepted tool request is not a successful artifact.
6. Report six axes separately: function, accessibility, reference conformance, motion, measured performance, human preference. Unknown tests are not passes; machine review is not designer approval.
7. Deliver runnable output, checked facts, gaps and the next decision. Stop when further progress requires human taste, unavailable capability, or new scope/authority.

Material translation may require background, thickness, highlight width, light direction, blur, roughness and shadow softness together. Changing opacity alone can miss the causal relationship. For video, sample meaningful start/trigger/intermediate/end/return states. Camera movement and editorial cuts are not automatically web interactions. These are generic diagnostic examples, not prescriptions for every site.

## Records without private reasoning

Keep short visible records: question → observation → assumption → decision → actual outcome. Preserve exact dispatched prompts and actual outputs/receipts when appropriate; for direct edits retain the real action/diff. Never reconstruct a missing historical prompt as original. Protect private logs; this public repository intentionally contains compact summaries rather than private histories.

The optional helper validates structure and file hashes only. A hash does not prove truth, authorship, completeness, permission or dispatch. A freeze prevents unnoticed drift but cannot undo prior exposure to a test case. Use separate snapshots, a declared evaluation protocol, and independent review when meaningful.

## Version boundary

The two demonstration cases used the frozen method v0. The included recommended helper v0.1 changes UTF-8 file handling; the generic skill and method instructions are unchanged. Public-facing explanations are new bilingual documentation, not a rewrite of historical evidence. No universal visual motif was added based on the two demos.
