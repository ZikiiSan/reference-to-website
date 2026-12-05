[English](README.md) | [简体中文](README.zh-CN.md)

# Reference to Website

A practical Codex skill for turning reference images, videos, and a short design brief into a working website with traceable design decisions and real browser checks.

**Reference → evidence → design contract → bounded implementation → browser feedback.**

This is fixed-parameter, context-driven iteration. It does **not** train a model, perform reinforcement learning, or guarantee that a designer will like the result.

## Latest: package v3.1

If the supplied images cannot settle a consequential art direction, research 2–3 credited visual directions and ask the user to confirm before committing it. Independent work may continue while the decision waits. [v3.1 guide](docs/upgrade-v3.1.md) · [Validation](docs/validation-v3.1.md). Frozen v3 trials remain unchanged.

## Package v3: principle-level design and scoped feedback

This release adds structural alternatives, layered mixed-influence analysis and a working local feedback ledger. Package v3 is a release label; it is not the Library file version. [Upgrade and migration](docs/upgrade-v3.md) · [Four-site diagnostic](docs/audit-four-sites.md). The historical demos below predate v3 and are not proof of its effectiveness.

Shortest start: `$reference-to-website 用这个参考做网站。` Attach the reference; you do not need to name an art movement. Music analysis is optional and only reported if the tool actually supports listening.

## See the two examples

### NOCTURNE — fictional orbital listening archive
[Live demo](https://nocturne-signal-archive.harryyangziki.chatgpt.site) · [Runnable source](examples/nocturne) · [Case notes](docs/cases.md#nocturne) · [Reference video (supplied afterward)](https://www.bilibili.com/video/BV1DM411V72x/)

![NOCTURNE generated website, desktop state](assets/nocturne-desktop.jpg)

An ivory/black editorial system, acid-yellow calibration marks, generated instrument imagery, selectable transmissions, field-note dialogs, and an assembly control.

### INTERVAL — fictional form research exhibition
[Live demo](https://interval-form-archive.harryyangziki.chatgpt.site) · [Runnable source](examples/interval) · [Case notes](docs/cases.md#interval) · [Reference video (supplied afterward)](https://www.bilibili.com/video/BV15HLdz6E99/)

![INTERVAL generated website, desktop state](assets/interval-desktop.png)

Cool grayscale objects, displaced serif typography, cobalt accents, specimen selection, annotations, and user-controlled raster fragmentation. It is not a true 3D model or physical simulation.

Screenshots show recorded browser states, not a promise that mutable live URLs will always match. Both demos contain fictional data and generated art. Original reference videos and extracted frames are deliberately not redistributed.

See [actual execution prompts and repair records](docs/case-history.md) for the execution-task excerpt, five exact image-generation prompts, original visible review records and repair-instruction excerpts. Each case had one pre-build batch, with five and four questions respectively, not five/four dialogue rounds; they had four and one code revisions after first deployment. The owner supplied the video links afterward; equivalence between their full remote contents and the uploaded clips is unverified.

## Quick start

1. Download this repository and review its files. No installer is run automatically.
2. Copy `skills/reference-to-website` into your project's `.agents/skills/` directory. Keep the entire folder, not only `SKILL.md`.
3. Open that project in Codex. In CLI/IDE, invoke `$reference-to-website`; where the host provides an `@` skill selector, select the installed skill there.
4. Attach references you are allowed to use and describe your purpose, real content, required actions, constraints, and publication permissions.

Short first-time example (new input, not a historical experiment prompt; attach the video):

> Use $reference-to-website. Make a work showcase website inspired by this video’s visual style and motion. Use fictional content; the rest is up to you.

See the [installation and use guide](docs/guide.md), [copyable input examples](examples/inputs/README.md), [method](docs/method.md), and [evidence and limitations](docs/evidence.md).

## What is included

- `skills/reference-to-website/`: portable skill, focused reference guides, evidence-record, feedback-revision and structural-record helpers
- `docs/`: paired English and Chinese practical/method/evidence/case guides
- `examples/inputs/`: adaptable briefs; these are newly written teaching inputs, not historical experiment prompts
- `examples/nocturne/`, `examples/interval/`: final static HTML/CSS/JavaScript and generated assets
- `assets/`: screenshots of these generated demos only
- `tests/`: local Python tests; no GitHub Actions or cloud credentials required

## Requirements and costs

A skill-compatible agent needs workspace/file access and appropriate implementation tools. Visual inspection needs image/video access and a real browser. Python 3.9+ is optional for records, tests, and serving examples; FFmpeg is optional for video sampling. Media-generation tools are optional and depend on your account/environment. The skill does not install APIs, plugins, models, browsers, or paid services. Your existing agent, media, and hosting usage can still incur fees.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory examples/nocturne
# Visit http://127.0.0.1:8000 ; Ctrl+C stops the server.
python3 -m unittest discover -s tests -v
```

On Windows, use `py -3` instead of `python3`. Windows commands are provided as guidance and were not actually tested on Windows. NOCTURNE requests Google Fonts online and uses system fallbacks offline; INTERVAL uses system fonts. Neither demo has a backend or real submission workflow.

## Boundaries worth reading

Two uncontrolled cases demonstrate feasibility, not superiority over ordinary prompting. Human aesthetic preference remains unverified. Recorded checks are partial, not accessibility certification or cross-device guarantees. Keep private references, credentials, personal information, and project logs outside a public repository. Publication defaults to local/private preview; permission for one project never transfers to another.

**MIT for original skill, code and documentation.** Generated media and third-party material have separate rights considerations. See [rights and provenance](RIGHTS.md) before reuse or redistribution. This repository is an independent workflow package, not an official OpenAI product.
