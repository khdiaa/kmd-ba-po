# KMD BA-PO

One installable skill, `ba-po`, that turns a business brief into analysis, validated requirements (BRD, PRD, SRS or FRD) and user stories. It runs a staged pipeline of subagents and loads only the skills each stage needs from a private library of 97 items.

Created by Khaled. The orchestrator, staged pipeline, router, manifest and validator, stage agents, gates and resume logic, workspace contract, installers, and the user story and acceptance criteria format (criteria list plus Given/When/Then scenarios table) are my own work.

The skill library adopts and builds on two MIT-licensed projects:

- [45ck/business-analysis-skills](https://github.com/45ck/business-analysis-skills)
- [devfolorunso/business-analyst-agent-skill](https://github.com/devfolorunso/business-analyst-agent-skill)

See [NOTICE.md](NOTICE.md) for attribution.

## Install

Plugin (gives `/kmd:ba-po`): add this repo as a Claude Code plugin; `.claude-plugin/plugin.json` registers namespace `kmd`.

Plain copy (installs as `kmd-ba-po`):

    ./install.sh [target] [--force]            # bash
    ./install.ps1 [-Target <dir>] [-Force]     # PowerShell

Claude web or desktop app: run `python package.py`, then upload `dist/ba-po.zip` under Settings > Skills (turn on Code execution and file creation first). In the app the steps run one after another in the chat, without separate subagents.

The default target is `~/.claude/skills`. An existing install is not replaced without the force flag.

## Use

Ask for what you need, for example: "We want a mobile app for pharmacy stock requests; write a BRD and stories."

    intake -> BA -> validation -> requirements -> user stories -> options menu
               (review mode: pause after every step; auto mode: no pauses)

1. The orchestrator writes `00-intake.md` and runs `tools/route.py` to propose a category, start stage, document type and domains. You confirm.
2. Each stage runs as a subagent and writes a file into `ba-po-output/`: `01-ba-analysis.md`, `02-validation.md`, `03-<BRD|PRD|SRS|FRD>.md`, `04-user-stories.md`. Progress is tracked in `state.json`.
3. You choose a mode at the start: `review` (default) pauses after every step so you can check or edit its output, or `auto` runs fully automatic. You can switch at any time. A critical validation finding blocks the pipeline in both modes.
4. You also choose how much to run: everything, from a chosen step onward, or only the steps you name. The orchestrator guides you with recommendations and explains each step before it runs.
5. Re-invoking resumes from `state.json` and asks before overwriting a file you edited.
6. When the run ends, whichever steps ran, it recommends two to four optional deliverables based on what the analysis found, then offers the full list. They are written as `05-<option>.md`.

Options: `business-case`, `data-flow-diagram`, `decision-log`, `feasibility-study`, `gap-analysis`, `impact-analysis`, `process-map`, `rtm`, `stakeholder-matrix`, `swot`, `uat-test-cases`, `vendor-evaluation`.

## Add a skill

1. Drop the markdown file under `skills/ba-po/library/`, with `name` and `description` frontmatter.
2. Add an entry to `skills/ba-po/manifest.json` (id, path, kind, stages, triggers).
3. Run `python skills/ba-po/tools/validate_library.py skills/ba-po`, then `python -m unittest discover -s tests -t .`.

## Layout

`skills/ba-po/SKILL.md` is the only registered skill. `agents/` holds stage role prompts; `library/` and `manifest.json` are private; `tools/` holds the router and validator.
