# KMD BA-PO

One installable skill, `ba-po`, that turns a business brief into analysis, validated requirements (BRD, PRD, SRS or FRD) and user stories. It runs a staged pipeline of subagents and loads only the skills each stage needs from a private library of 97 items.

This is original work by Khaled. The orchestrator, the staged pipeline, the router, the manifest and validator, the stage agents, the human gates and resume logic, the workspace contract and the installers are new. The skill library adopts and adapts material from two MIT-licensed projects:

- [45ck/business-analysis-skills](https://github.com/45ck/business-analysis-skills): BA technique and quality skills, adopted into the library.
- [devfolorunso/business-analyst-agent-skill](https://github.com/devfolorunso/business-analyst-agent-skill): its single skill file was reorganised into separate domain, template, story, standards and option files.

Changes made on top of the adopted material include: frontmatter added to skills that lacked it; one option renamed to avoid an id clash; user stories and acceptance criteria reworked into a numbered criteria list plus a Given/When/Then scenarios table; and every item indexed in a manifest so it can be loaded only when needed. See [NOTICE.md](NOTICE.md) for attribution.

## Install

Plugin (gives `/kmd:ba-po`): add this repo as a Claude Code plugin; `.claude-plugin/plugin.json` registers namespace `kmd`.

Plain copy (installs as `kmd-ba-po`):

    ./install.sh [target] [--force]            # bash
    ./install.ps1 [-Target <dir>] [-Force]     # PowerShell

The default target is `~/.claude/skills`. An existing install is not replaced without the force flag.

## Use

Ask for what you need, for example: "We want a mobile app for pharmacy stock requests; write a BRD and stories."

    intake -> BA -> validation -> requirements -> user stories -> options menu
               ^ gate    ^ gate

1. The orchestrator writes `00-intake.md` and runs `tools/route.py` to propose a category, start stage, document type and domains. You confirm.
2. Each stage runs as a subagent and writes a file into `ba-po-output/`: `01-ba-analysis.md`, `02-validation.md`, `03-<BRD|PRD|SRS|FRD>.md`, `04-user-stories.md`. Progress is tracked in `state.json`.
3. It pauses after BA and after validation. Say "run straight through" to skip pauses. A validation finding marked critical blocks the pipeline.
4. Re-invoking resumes from `state.json` and asks before overwriting a file you edited.
5. Finally it offers optional deliverables, written as `05-<option>.md`.

Options: `business-case`, `data-flow-diagram`, `decision-log`, `feasibility-study`, `gap-analysis`, `impact-analysis`, `process-map`, `rtm`, `stakeholder-matrix`, `swot`, `uat-test-cases`, `vendor-evaluation`.

## Add a skill

1. Drop the markdown file under `skills/ba-po/library/`, with `name` and `description` frontmatter.
2. Add an entry to `skills/ba-po/manifest.json` (id, path, kind, stages, triggers).
3. Run `python skills/ba-po/tools/validate_library.py skills/ba-po`, then `python -m unittest discover -s tests -t .`.

## Layout

`skills/ba-po/SKILL.md` is the only registered skill. `agents/` holds stage role prompts; `library/` and `manifest.json` are private; `tools/` holds the router and validator.
