# Notice

KMD BA-PO is original work by Khaled (orchestrator, pipeline, router, manifest, validator, stage agents, installers). Its skill library adopts and adapts content from two MIT-licensed repositories.

- **business-analysis-skills** — https://github.com/45ck/business-analysis-skills (MIT, Copyright (c) 2026).
  Adopted into `skills/ba-po/library/skills/` and `skills/ba-po/library/templates/ba/`.
  Changes: `name`/`description` frontmatter added where missing; `acceptance-criteria-writer` and the acceptance criteria template reworked to a numbered criteria list plus a Given/When/Then scenarios table.
- **business-analyst-agent-skill** — https://github.com/devfolorunso/business-analyst-agent-skill (MIT, Copyright (c) 2026).
  Split into separate files under `skills/ba-po/library/` (domains, docs, stories, options, standards).
  Changes: frontmatter and title lines added; the `stakeholder-analysis` option renamed `stakeholder-matrix`; the user story template reworked to the criteria-plus-scenarios-table structure.

The MIT license text is in `LICENSE`.
