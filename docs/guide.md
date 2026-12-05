[English](guide.md) | [简体中文](guide.zh-CN.md) · [Home](../README.md)

# Installation and practical use

## 1. Choose a project and copy the skill

Use a project folder you control. Download/extract the repository, then copy its `skills/reference-to-website` directory into the target project's `.agents/skills/`. Result:

```text
my-project/
  .agents/skills/reference-to-website/
    SKILL.md
    references/
    scripts/experiment.py
```

macOS/Linux example, from the downloaded repository (replace the target):

```sh
mkdir -p ../my-project/.agents/skills
cp -R skills/reference-to-website ../my-project/.agents/skills/
```

Windows PowerShell equivalent:

```powershell
New-Item -ItemType Directory -Force ..\my-project\.agents\skills
Copy-Item -Recurse .\skills\reference-to-website ..\my-project\.agents\skills\
```

Do not overwrite an existing installation without reviewing/backing it up. For user-wide discovery, current Codex documentation also lists `$HOME/.agents/skills`; project scope is easier to review and remove. Open the target project. Codex detects skill changes; restart if it does not appear. Check the skill selector, then explicitly invoke the skill for the first task. CLI/IDE use `$reference-to-website` or `/skills`; ChatGPT hosts with a skill selector use `@`. Standalone skill support varies by client: this repository is a folder-based local skill, not a one-click plugin listing.

Source for discovery/selection instructions: [official Build skills documentation](https://learn.chatgpt.com/docs/build-skills), checked 2026-10-08. Windows instructions have not been exercised on Windows.

## 2. Prepare a useful brief

Minimum: references you can access and use, website purpose, target audience, required content/actions, and delivery boundary. Plain language is enough; JSON is optional.

Helpful details that prevent expensive guesses:
- Which part of the reference matters: composition, material/light, type, motion, or pacing? Which must not be copied?
- Existing project/framework, assets, fonts and content; mark placeholder text explicitly.
- Screens and primary flow: what should someone actually be able to do?
- Hard constraints, approved features to preserve, motion/accessibility needs, deadline and budget.
- Whether local preview is enough; publication destination and precise authorization if public release is wanted.
- For video: full file or accessible link, useful timestamps, whether audio matters, and whether it depicts a website, a film edit, or a design process.

Keep credentials and private source material outside the repository. Permission to view a reference does not imply redistribution rights. Do not attach confidential material to a third-party media generator without appropriate authorization.

## 3. Ask for a working artifact

Use a [sample input](../examples/inputs/README.md). Expect a brief reference contract, runnable files, real browser checks, and concise limitations. A source read or an attractive mockup alone does not meet a working-site request. If the environment cannot inspect video/browser output, the agent should disclose that gap rather than invent verification.

The default can be vanilla HTML/CSS/JavaScript for a new small static site, but this is not mandatory. In an existing project preserve its framework and conventions. No media-generation tool is required: authorized existing assets or clearly disclosed placeholders are possible fallbacks. The tool must not silently buy services or install dependencies.

## 4. Review and iterate

Ask for one relationship at a time: “Keep layout and text; soften the edge highlight in both empty and populated states.” State whether feedback is local to this project. When taste is the blocker, compare two controlled candidates; do not use an invented beauty score. Functional bugs should be diagnosed and repaired without asking you to do routine QA.

A useful review record has a question, observed evidence, labelled assumption, bounded decision, and actual outcome. These are visible design notes, not private chain-of-thought. The [case summaries](cases.md) show real repair examples. Stop when agreed checks are evidenced and the next useful decision requires human preference, missing capability, or new authorization.

## 5. Run the bundled websites

From this repository:

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory examples/nocturne
# Or serve examples/interval; use port 8001 if running both.
```

Open `http://127.0.0.1:8000`. This binds only to the local machine; Ctrl+C stops it. Windows uses `py -3`. No package install/build step is needed. Google Fonts requests can change NOCTURNE rendering offline or under network restrictions. Demo content is fictional, non-persistent, and does not submit data to a backend.

## 6. Optional record helper

Python 3.9+ standard library only. From the repo root:

```sh
python3 skills/reference-to-website/scripts/experiment.py init local-run
python3 skills/reference-to-website/scripts/experiment.py capture local-run --kind review --file my-review.txt --note "Actual review; no secrets"
python3 skills/reference-to-website/scripts/experiment.py validate local-run
python3 skills/reference-to-website/scripts/experiment.py freeze skills/reference-to-website local-snapshot
python3 skills/reference-to-website/scripts/experiment.py verify local-snapshot
```

Create `my-review.txt` before capturing it. Run one writer at a time. Capture exact outgoing prompts before dispatch, then actual receipts and outputs; do not reconstruct missing history. Hash checks detect changed bytes, not truth, dispatch, completeness, permissions, or human approval. Freeze rejects nested/existing destinations and symlinks. Keep run directories private and outside anything you publish.

## 7. Troubleshooting and removal

- Skill absent: verify the whole folder and `SKILL.md` are under `.agents/skills`, open the correct project, restart the host if needed, and check duplicate names.
- Reference inaccessible: attach an authorized local copy or provide selected images; mark unsampled motion/audio unknown.
- No browser/media tool: use permitted alternatives and report remaining unverified states. A skill does not grant tools.
- Port occupied: choose 8001. Missing Python: use an already available static server or install Python only with your approval.
- Chinese text corrupt: keep UTF-8; the included v0.1 helper explicitly reads/writes UTF-8.
- To remove: delete only the copied skill folder after saving local changes. Existing website files are separate.
