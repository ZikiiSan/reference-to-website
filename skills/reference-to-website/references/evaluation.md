# Evaluation and release

Agree or infer a proportional check matrix before major implementation. Record `pass`, `fail`, `not_tested` or `not_applicable`, evidence location and actual environment. Missing tests are not passes.

## Distinct axes
- Function: real navigation, primary actions, state transitions, empty/error/loading states, back/escape behavior where relevant. Avoid fake links and controls. If a backend is absent, disclose a demonstration state instead of implying submission works.
- Accessibility: semantic hierarchy, keyboard paths, visible focus, accessible names, contrast measured where possible, zoom/reflow, touch interaction, reduced-motion behavior. Automated checks cover only their scope; do not claim full conformance from a clean scan.
- Reference conformance: composition, typography roles, density, palette relationships, material/light, rhythm and spatial relationships against named evidence. A feature checklist or similarity metric is a proxy, not taste.
- Motion: intended trigger, delay/duration/easing, start/intermediate/end states, interruption/reversal, repeated entry, reduced motion and interaction responsiveness. No mandatory intro or sound. Sound requires contextual justification, permission where relevant, and user control.
- Performance: record real tested build/browser/device or emulation, network conditions, asset sizes and measured timings where available. Do not invent performance numbers or extrapolate one desktop run to all devices.
- Human preference: explicit approval, a pairwise choice, requested correction, rejection or `unverified`. An agent's rating, code correctness and a successful deployment never substitute for this axis.

## Baseline/regression
Capture comparable baseline and candidate at the same viewport, zoom, state and relevant animation time. Include both content-present and empty states if material or layout depends on content. Preserve lighting/material constants when evaluating a different variable. Keep original source and rollback path. A candidate that improves one soft target but breaks a hard requirement is not accepted.

## Feedback update
Translate “not right” into a concrete disambiguation only when necessary: offer two diagnostic crops/states, or ask which single relationship is off. Prefer a bounded instruction such as “retain the broad highlight, reduce edge contrast” over “raise beauty from 7 to 9.” Preserve feedback provenance and scope. One project correction does not become a universal aesthetic preference.

## Completion
Deliver when the requested artifact runs, important agreed checks are evidenced, remaining gaps are disclosed, and the next useful step requires human taste feedback, new scope or unavailable authority. If explicitly asked to keep tracking an in-progress deployment, continue to its terminal state. Never mark pending deployment as live. Public release must be separately authorized by the task or applicable project-specific permission. Unknown privacy/access status means do not upload or publish.

## Structural and principle-level checks (package v3)
Before judging surface polish, compare the selected hypothesis and actual browser layout: entry composition, information architecture, navigation, reading path, image/text relation, spatial rhythm and motion causality. Check whether the governing reference relationships survived, not just whether expected colors appear. Revisit the hypothesis if reference intent becomes a decorative layer over the same generic page architecture.

For cross-case comparison, record what actually differs and what repeats. Reused buttons or accessibility primitives are not evidence of overall homogeneity. Shared topology/content hierarchy across unrelated references is a diagnostic trigger, not proof of causation. Do not label old sites as products of a newly upgraded skill. Mark reference-fit unknown when original reference frames or execution records are missing.

Inspect advertised interactions: a visible “drag” instruction with disabled 3D is a misleading affordance even if sliders and tabs work. Verify each claimed behavior, including keyboard, touch and reduced-motion fallbacks; preserve real differences instead of calling all sites identical.
