[English](evidence.md) | [简体中文](evidence.zh-CN.md) · [Home](../README.md)

# Evidence, limitations and maintenance

## What this package can establish

The generic skill can be inspected; its dependency-free helper can be tested; final example websites can run locally; recorded screenshots show generated pages; compact case notes disclose meaningful checks and repairs. The included skill matches the recommended v0.1 distribution. No private reference material is needed to run the final examples.

[Actual execution prompts and repair records](case-history.md) distinguishes the actual execution-task excerpt, exact image-generation prompts, teaching inputs, visible review batches and code revisions. This is a checked selection and summary, not a complete raw log; later-added video links do not establish equivalence between full remote videos and local clips.

## What it cannot establish

- Two uncontrolled cases are not a benchmark, causal comparison, or guarantee of better design.
- Agent review does not establish designer preference or human acceptance.
- Original reference videos/frames and complete raw histories are excluded, so exact experiment replay is not possible from this public tree alone.
- File hashes establish byte identity, not truth, intellectual-property clearance, model behavior or identical rendering with external fonts.
- Local helper tests are not browser tests. Historical browser checks are not a fresh verification of every live deployment.
- Responsive browser resizing is not a real-device test; sampled keyboard/contrast checks are not full accessibility certification.
- No training, reinforcement learning, learned reward, calibrated utility or formal convergence claim is made.

## Checks you can run

```sh
python3 -m unittest discover -s tests -v
python3 -m py_compile skills/reference-to-website/scripts/experiment.py
node --check examples/nocturne/app.js
node --check examples/interval/app.js
```

Node is optional for JavaScript syntax checking and is not required to serve these static examples. Tests cover UTF-8 Chinese capture, hashes/tampering, freeze/verify and refusal boundaries, local document links, paired guide files, and static asset references. They do not call external services or publish anything. For a new website, also run the real browser checks in the [skill evaluation guide](../skills/reference-to-website/references/evaluation.md).

## Public-package hygiene

Private hosting configuration, project IDs, Library identifiers, absolute workspace paths, credentials, private coordination messages, source videos/frames and third-party website screenshots are excluded. The only website screenshots are the generated fictional demos. New task logs should remain private; `.gitignore` is convenience, not a security scanner. Review staged content manually before every public commit.

## Useful next validations

A controlled comparison with ordinary prompting, held-out references, recorded human pairwise choices, multiple designers, real-device/cross-browser testing, and a declared time/cost budget would strengthen evidence. Those studies have not been completed here. Generic improvements should get a new method version rather than silently changing a frozen evaluation.
