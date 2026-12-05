[English](case-history.md) | [简体中文](case-history.zh-CN.md) · [Home](../README.md) · [Cases](cases.md)

# Actual experiment prompts and repair records

This page reports the prompts actually used while testing NOCTURNE and INTERVAL: website execution, image generation, visible design-review records and repair instructions. It does not substitute the user’s brief or later teaching examples for those historical prompts.

The website execution task led to direct HTML/CSS/JavaScript edits; **there was no separate external website-builder generation prompt**. Image generation has five fully preserved actual prompts, reproduced below. The execution task is a public-safe excerpt; private paths, coordination and internal operational instructions are omitted.

Scope: the preserved 8 October 2026 experiments through NOCTURNE v4 and INTERVAL artifact v0. Original execution and repair records remain in the private experiment packages; this page is not a complete execution transcript.

## Actual website execution prompt

The assistant prepared an execution request from the user brief and the frozen method. Its shared goal paragraph is quoted below. **This is an excerpt from that execution request, not a literal user prompt or its full text.** Environment paths, coordination and operational instructions are omitted from this public presentation.

> User goal: a polished interactive showcase website inspired by the supplied video and brief, not a video player or generic portfolio template. Infer a coherent fictional subject and generated content; no personal works, name, contacts, or identifiable projects of the user. Label fictional content discreetly and honestly. Translate visual/motion principles with original or legitimately reusable assets, not copied Arknights logos/characters/video frames.

The case-specific inputs were the uploaded clip and its style hint in the reference table below. Implementation was direct source editing; no separate external website-builder prompt was used. Asset-generation requests were separate from the website execution request. The [copyable input examples](../examples/inputs/README.md) were written later for teaching and are **not** the historical initial prompts.

## Actual image-generation prompts

The five blocks below reproduce the preserved prompt text verbatim, without translation or rewriting; headings are navigation labels. NOCTURNE made two requests and INTERVAL three, with no retries/regeneration. These generated assets, not whole websites.

### NOCTURNE — instrument / 仪器

> Use case: product-mockup
> Asset type: square 1:1 in-page hero image, intended on an ivory background with technical annotations overlaid later in HTML.
> Primary request: An isolated original fictional orbital magnetic-memory instrument, camera front three-quarter view. A large circular annular recording device with black anodized metal casing, finely machined concentric rings, an inset pale luminous olive glass center, tangible dark brushed metal, restrained acid yellow calibration marking, a few chrome edges and exposed mechanical details.
> Scene/backdrop: Genuine transparent background.
> Composition/framing: Square 1:1 canvas. Object occupies 80% of canvas.
> Style/medium: High-end physical prop photography, contemplative retro-science cassette futurism.
> Lighting/mood: Strong soft studio lighting from upper left.
> Constraints: No text, no logos, no copied characters, no human.

### NOCTURNE — orbital scene / 轨道场景

> Use case: stylized-concept
> Asset type: wide 16:9 landscape background behind an interactive signal archive, dark visual panel.
> Primary request: Fictional orbital transmission observation: an enormous dark planet half in shadow, pale desaturated jade atmospheric light along its upper-left edge, deep near-black space and a very thin luminous diagonal orbital trail.
> Composition/framing: Wide 16:9 landscape. Object on right half, generous dark negative space at left.
> Materials/textures: Subtle photographic film texture.
> Lighting/mood: Mysterious restrained cinematic analog science mood.
> Constraints: No typography, logos, UI, characters, or recognizable copied assets.

### INTERVAL — main-specimen

> Use case: stylized-concept
> Asset type: original specimen image for the fictional experimental form archive INTERVAL
> Primary request: One astonishing deconstructed folded white porcelain torus, ribbonlike layered planes breaking apart in an orderly exploded arrangement around a hollow circular center.
> Materials/textures: Matte chalk porcelain, silver-gray edges, very detailed fine material texture. Sculptural impossible but physically rendered form.
> Scene/backdrop: Isolated on pure black with solid black corners.
> Composition/framing: 1024x1024 square image. Whole object visible, filling about 75% of the square frame. Almost symmetrical with some purposeful asymmetry.
> Style/medium: Museum specimen photograph.
> Lighting/mood: Dramatic narrow white directional studio lighting; faint pale blue edge tint only.
> Constraints: Exactly one original specimen. No logos, text, people, characters, weapons, UI, or watermark.

### INTERVAL — architectural-specimen

> Use case: stylized-concept
> Asset type: original specimen image for the fictional experimental form archive INTERVAL
> Primary request: A tall impossible column made of floating white limestone fins, each rotated and displaced around a central void.
> Materials/textures: Fine fine stone texture with cool highlights; limestone material study.
> Scene/backdrop: Isolated on pure black with solid black corners.
> Composition/framing: 1024x1024 square frame; whole form visible.
> Style/medium: Dimensional sculptural studio material study, not a building rendering or scene.
> Lighting/mood: Strong dimensional studio lighting.
> Constraints: Exactly one original specimen. No logos, text, people, characters, weapons, UI, or watermark.

### INTERVAL — metallic-specimen

> Use case: stylized-concept
> Asset type: original specimen image for the fictional experimental form archive INTERVAL
> Primary request: A highly polished silver sphere burst into exactly 12 large curved fragments, frozen in an exploded arrangement around its missing core.
> Materials/textures: Highly polished silver with a few small cobalt ceramic inlays.
> Scene/backdrop: Isolated on pure black with solid black corners.
> Composition/framing: 1024x1024 square frame; whole object visible and fills about 75% of the frame.
> Style/medium: Uncanny sculptural studio material study.
> Lighting/mood: Crisp directional reflections.
> Constraints: Exactly one original specimen in exactly 12 large curved fragments. No logos, text, lettering, people, characters, weapons, UI, or watermark.

## Actual visible design-review records

These are the concise review artifacts written at the time, preserving the questions, observations/assumptions and decisions. They are not reconstructed dialogue or hidden reasoning, and were not separately sent to an external website builder. Each case has one batch, with five and four items. INTERVAL’s E01–E05 refer to recorded clip evidence of black/white fields, isolated forms, articulation, construction lines and scale changes. Summary tables follow below.

### NOCTURNE

> - Q: Which reference relationships survive a useful website? Observed: full-video contact sheet at 5-second intervals shows black/ivory alternation, acid-yellow calibration marks, oversized/small typography contrast and long horizontal compositions. At 59–66 seconds, a photographed interior gives way to a diagram with diagonal route, numbered altitude rulers, then an isolated metallic orbital sculpture. Decision: make a fictional orbital listening archive, with an ivory editorial surface, precision black apparatus, calibrated yellow route marks. Assumption: subject is invented and reversible; no claim of user preference beyond cassette futurism.
> - Q: Is movement continuous camera travel or UI? Observed: 28–34-second sequence (2 fps) moves across luminous mechanical hardware, cuts to an amber horizontal band, then logo overlay. 59–66 seconds cuts through distinct visual modes. Decision: do not mimic cuts as a mandatory intro. Translate into deliberate user-selected transmissions, brief panel wipes, an orbit animation with pause, and a user-driven cutaway. No audio; reference audio not heard.
> - Q: What owns the focal hierarchy? Observed: 41-second full-resolution frame has luminous olive-ivory light on deep black mechanical geometry, soft bloom, and small text at left. Decision: original vector mechanical listening instrument is focal, with editorial scale in adjacent title; a restrained ivory/black/yellow palette and reflective ring gradients. No source frames, characters, or logos in output.
> - Q: What will visitors actually do? Hypothesis: exploring fictional recorded signals fits the reference's technical-exhibition tone. Decision: choose three transmissions, inspect a full record in accessible dialog, manipulate instrument cutaway, and navigate the archive. Generated records labeled fictional. No submission, account, or implied real telemetry.
> - Q: What is preserved on phones or reduced motion? Decision: stack composition, preserve selected record and controls, collapse secondary decorative labels, allow standard document scrolling. Respect reduced motion and provide explicit motion pause. Keyboard-native controls and dialog Escape/return focus.

### INTERVAL

> 1. Question: What survives the film-to-website translation? Evidence E01–05. Assumption: the relation of object, diagram and negative space matters more than specific birds/weapons/characters. Decision: fictional INTERVAL form archive, three generated sculpture specimens with active deconstruction and diagram views. Outcome pending.
> 2. Question: How can motion be useful rather than a forced film intro? E02–03. Assumption: user-controlled separation translates articulation while keeping navigation immediate. Decision: visible range input, assemble/deconstruct toggle, persistent specimen selection and note drawer. Short state transitions; no forced intro or audio. Outcome pending.
> 3. Question: How to represent black-to-white phase shift without arbitrary theme switching? E04. Assumption: dark specimen lab followed by pale reading/cross-section section carries analytic sequence. Decision: black interactive first section, white editorial anatomy section with detached serif typography. Outcome pending.
> 4. Question: How to keep deconstruction usable on phone? E01 and accessibility constraint. Assumption: preserve focal form and restrained leaders, collapse side information below specimen instead of shrinking text. Decision: mobile single column, clear buttons, reduced-motion mode, native range keyboard input, visible focus and native dialog. Outcome pending.

## Actual revision-instruction excerpts

These are verbatim selections from contemporaneous direct-edit actions/visible repair records, with only modification-related sentences retained and other content omitted. They are not prompts sent to a separate external builder: execution was source editing. Headings identify version transitions; the full preflight/repair chronology follows below. INTERVAL’s text is a visible repair decision backed by an edit script, not a separately dispatched natural-language builder repair prompt.

### NOCTURNE v0 → v1

> Evidence: screenshots-v0/desktop-assembly.jpg and rendered DOM geometry show three layers each 220px high but 125px apart at 100%. Top layer obscures the next layer's index/title.
> Question: Can each layer's complete label be read at maximum separation?
> Decision: Limit the diagram layer height to 170px, place shared origin at 190px, and separate outer layers by 180px at 100%, keeping the 560px diagram region. Reduce diagram padding/title margins and omit decorative bottom lines. Preserve all records, artwork, palettes, layout outside assembly, and interactions. Native keyboard range remains unchanged.

### NOCTURNE v1 → v2

> Actual direct edit removes arrows from explore/open/next/return controls and tab indicators. Meaningful text remains. No content, image, layout, or interaction changes.

### NOCTURNE v2 → v3

> Observed: layer cards are individually readable with 10px separation, but the assembly caption's top at 570.05 intersects the bottom of the last card at 587.05 (17px overlap). Screenshot screenshots-v2/narrow-assembly.jpg and DOM geometry confirm.
> Decision: increase assembly min-height from 560 desktop / 555 mobile to 610px everywhere. Do not change layer geometry or other sections. Expected: caption at least 38px below core at maximum separation. Recheck at narrow and desktop; preserve v2 source first.

### NOCTURNE v3 → v4

> Remove this redundant decorative annotation; retain instrument identification at top-left and specification at lower-right. This avoids altering functional content or the hero dimensions.

### INTERVAL candidate → artifact v0 / 初始候选 → 作品 v0

> Question: Does the specimen preserve negative space and avoid obscuring controls? Observed preflight-desktop.png at 1180×757: oversized raster group extends beyond stage and black bitmap corners cover top metadata and bottom border. Mobile narrow window confirms extension into specimen information at 100% separation. Decision: contain stage overflow, reserve 8–12% stage inset, blend image group with explicit dark stage background; other hierarchy/content untouched.

## Inputs and reference links

| Case | Historical input | User's style hint | Reference link supplied afterward |
|---|---|---|---|
| NOCTURNE / test_1 | Uploaded test_1.mp4; 100.12 s; 1920×1080; 25 fps | 磁带未来主义 / cassette futurism | [Bilibili reference](https://www.bilibili.com/video/BV1DM411V72x/) |
| INTERVAL / test_2 | Uploaded test_2.mp4; 57.6 s; 1280×720; 25 fps | 解构主义 / deconstructivism | [Bilibili reference](https://www.bilibili.com/video/BV15HLdz6E99/) |

The owner supplied this URL-to-case mapping after the experiments. These links were not the recorded experiment inputs. Remote titles/full contents and byte-for-byte or frame-for-frame equivalence to the uploaded clips have not been verified. Any sampling times discussed in historical records refer to the local uploaded clip, not a verified position in the full online video. Protected video files and extracted frames are not redistributed.

## Visible pre-build questions

Question wording below is quoted from the preserved visible review artifacts. Answers are concise summaries of the recorded evidence and decisions, not a transcript of hidden reasoning. Each case's questions occur together in one pre-build batch. Planned accessibility behaviors were intentions at this point; actual test coverage and gaps are in [case notes](cases.md).

### NOCTURNE

| Original visible question | Recorded answer and decision summary |
|---|---|
| Which reference relationships survive a useful website? | Black/ivory alternation, calibration marks and typography scale suggested a fictional orbital listening archive. The subject was an explicit assumption, not confirmed taste. |
| Is movement continuous camera travel or UI? | Film cuts became user-selected transmissions, short transitions, a pausable orbit and controlled cutaway; no forced intro or audio. |
| What owns the focal hierarchy? | Dark mechanical geometry with a luminous center suggested a focal instrument beside large editorial type. The initial representational vector plan was changed before v0; see chronology. |
| What will visitors actually do? | Select three fictional transmissions, inspect a record dialog, manipulate a layer diagram and navigate the archive. |
| What is preserved on phones or reduced motion? | Stack the layout, preserve content/controls, simplify decorative labels, and plan pause, reduced-motion and keyboard/dialog support. |

### INTERVAL

| Original visible question | Recorded answer and decision summary |
|---|---|
| What survives the film-to-website translation? | Preserve object/diagram/negative-space relationships through a fictional form archive with three generated specimens. |
| How can motion be useful rather than a forced film intro? | Use a separation range, assemble/deconstruct toggle, persistent selection and notes, with short transitions. |
| How to represent black-to-white phase shift without arbitrary theme switching? | Follow a dark specimen laboratory with a pale editorial anatomy section and detached serif typography. |
| How to keep deconstruction usable on phone? | Use one column, move information below the form and retain usable buttons, a keyboard-native range, focus and dialog behavior. |

## What counts as a round

| Recorded unit | NOCTURNE | INTERVAL |
|---|---:|---:|
| Pre-build visible review batches | 1 | 1 |
| Questions in that batch | 5 | 4 |
| Code revisions after first preserved deployment | 4 | 1 |
| Of these, owner browser-check-driven visual repairs | 3 | 1 |
| Of these, external procedural cleanup | 1 | 0 |
| Generated-asset requests | 2; no retries | 3; no regeneration |
| Preserved deployed candidates | 5: artifact v0–v4 | 2: hosting versions 1 and 2 |
| Final artifact label | v4 | v0 = hosting version 2 |
| Additional human aesthetic Q&A after method freeze | 0 | 0 |

A question, a review batch, an asset request, a code repair and a deployment are different units. Preflight changes below also occurred; they cannot be ignored or retrospectively split into invented Q&A rounds. Screenshot counts do not measure review rounds. Zero additional human aesthetic feedback does not mean zero external procedural intervention or human aesthetic approval.

## Repair chronology

| Case and stage | Evidence, action and boundary |
|---|---|
| NOCTURNE, before v0 | An external procedural correction changed the planned representational SVG/CSS artwork to two generated raster artworks; functional geometric diagrams remained. Readability preflight raised text sizes. These pre-v0 edits have no separate numbered round. |
| NOCTURNE, first complete v0 | Complete source and deployment were preserved before browser evidence was acquired. This is the starting artifact version, not a claim that browser QA had passed. |
| NOCTURNE, v0 → v1 | Owner QA found 220 px layer cards only 125 px apart, obscuring labels. Cards became 170 px high with 180 px separation, leaving 10 px gaps. |
| NOCTURNE, v1 → v2 | External procedural correction removed decorative arrows from controls. This was a production-convention cleanup, not new reference or human taste feedback. |
| NOCTURNE, v2 → v3 | Narrow-view QA found the last card overlapping the caption by 17 px. Increasing stage height to 610 px produced 38 px clearance on recheck. |
| NOCTURNE, v3 → v4 | A desktop check found a redundant hero annotation colliding with a footer label. The redundant annotation was removed. |
| INTERVAL, before initial deployment | Generated images differed from requested details: a visible spine and a different fragment count. Copy was aligned to actual pixels without regeneration; controls and metadata were enlarged in a preflight edit batch. |
| INTERVAL, initial candidate / hosting version 1 | First deployed candidate showed raster fragments overflowing the stage and black corners obscuring adjacent metadata and borders. It was not yet the first complete artifact v0. |
| INTERVAL, owner repair 01 / hosting version 2 | Contained stage overflow, reserved inset and adjusted image/background blending. Desktop, narrow and enlarged views were checked. This repaired candidate was frozen as the first complete artifact v0. |
| Both, after these final versions | Independent browser review and delivery checks found no major blockers in their tested scope. They created no additional repair versions; recommendations were not implemented. They are checks, not extra human-feedback or code-repair rounds. |

Method v0, website artifact v0 and hosting version numbers belong to separate naming systems. In particular, INTERVAL's v0 does not mean “zero repairs.” The final source and website assets in this package remain unchanged by this documentation update.

## Evidence boundary

This public account was checked against the preserved incoming requests, visible pre-build reviews, preflight edits, repair actions/diffs, version/deployment records and browser-review reports. Raw operational histories are not published. The execution-goal and revision excerpts, complete image prompts, and visible review records are explicitly distinguished from translated or summarized material. Full exact replay remains unavailable from this public tree alone; see [evidence and limitations](evidence.md).
