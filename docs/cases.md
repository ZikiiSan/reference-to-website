[English](cases.md) | [简体中文](cases.zh-CN.md) · [Home](../README.md)

# Two demonstration cases

These summaries describe recorded work, not a fresh end-to-end browser certification. The public package excludes original protected reference videos/frames, full private execution requests and full execution histories. New sample briefs are teaching examples, not exact replay inputs. Therefore the public repository supports running and inspecting final outputs, but not fully reproducing the original experiments from raw inputs.

See [actual execution prompts and repair records](case-history.md) for the actual execution-task excerpt, image-generation prompts, visible review records and repair instructions. The goals below describe the resulting case directions, not literal initial user prompts.

## NOCTURNE

[Live site](https://nocturne-signal-archive.harryyangziki.chatgpt.site) · [Source](../examples/nocturne) · [Screenshot](../assets/nocturne-desktop.jpg) · [Reference video (supplied afterward)](https://www.bilibili.com/video/BV1DM411V72x/)

**Goal:** turn a motion-led visual reference into a distinct fictional listening archive, preserving compositional/material relationships without shipping reference content.

**Translation:** alternating ivory/black, acid-yellow calibration, asymmetric type scale, fine rules, annular metallic instrument and luminous imagery. Film/camera transitions became user-triggered record changes and controlled assembly movement. Two generated raster artworks supply the original fictional subject.

**Visible design-review summary, reconstructed from recorded QA:**
- Question: can assembly labels remain readable at full separation on narrow screens?
- Evidence: earlier rendered cards and captions overlapped.
- Decision: preserve the visual direction; reduce card size/separate cards and reserve stage height.
- Recorded outcome: desktop/narrow cards measured 170 px high with 180 px offsets, 10 px gaps, and 38 px core-to-caption clearance after repair. A later redundant hero annotation was removed.
- Human preference: unverified.

**Recorded checks:** all three transmissions, ArrowRight selection, matching note dialog/next record, Escape and focus return, assembly endpoints, manual motion pause, selected desktop/narrow/200% zoom states, loaded images and no horizontal overflow at tested widths. Five sampled static contrast pairs measured 4.95:1–13.67:1; this is not a whole-page audit.

**Limits:** assembly is a functional diagram, not engineering geometry. Some keyboard paths were only present in code. OS reduced-motion preference, screen reader, real mobile/touch, full cross-browser and performance metrics were not tested. Google Fonts can change rendering offline.

## INTERVAL

[Live site](https://interval-form-archive.harryyangziki.chatgpt.site) · [Source](../examples/interval) · [Screenshot](../assets/interval-desktop.png) · [Reference video (supplied afterward)](https://www.bilibili.com/video/BV15HLdz6E99/)

**Goal:** translate a cool sculptural/motion reference into a fictional form archive with an explorable central object.

**Translation:** grayscale isolated object, large black field, displaced serif title, thin construction leaders, cobalt highlights and a pale secondary section. Three generated artworks replace protected reference subjects. Motion becomes a user-driven separation control.

**Visible design-review summary, reconstructed from recorded QA:**
- Question: does the separating image remain clear without covering metadata or controls?
- Evidence: initial rectangular fragments overflowed into adjacent UI.
- Decision: explicitly contain the stage and adjust margins/blending while preserving the composition.
- Recorded outcome: desktop/narrow containment repaired; selection, reset and deconstruction controls remained functional. Some edge annotations still sit close to the narrow viewport boundary.
- Human preference: unverified.

**Recorded checks:** all three specimen selectors; matching title, image and notes; archive-to-selector focus; 0/100 separation endpoints and keyboard range keys; annotation toggle; manual motion OFF; native dialog Escape/focus return; navigation; narrow and 200% zoom without document overflow. All six rendered images loaded.

**Limits:** pieces are transformed raster slices, not real 3D internals. No measured contrast audit, real mobile/touch, screen reader, OS reduced-motion test, cross-browser matrix or loading metrics. No real backend, persistence or submission.

## Read the findings correctly

Both used a cloud Chromium browser with actual window resizing/zoom, not physical phones. Reference audio was not listened to. Agent-led visual checks and independent agent review are not human aesthetic validation. Two cases without a control group cannot establish causal gains, preference learning, or superiority. Final static source is included; mutable live deployments are not version identifiers. See [evidence](evidence.md) and [rights/provenance](../RIGHTS.md).
