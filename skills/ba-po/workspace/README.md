# Workspace contract

A run writes to `ba-po-output/` in the user's project:

| File | Written by | Notes |
|---|---|---|
| `state.json` | orchestrator | shape in `state.schema.json`; updated after every stage |
| `00-intake.md` | orchestrator | request, attached files, router decision |
| `01-ba-analysis.md` | ba agent | ends with a `### Handoff` block |
| `02-validation.md` | validation agent | findings `VAL-001`...; `Status: blocked` on any critical |
| `03-BRD.md` / `03-PRD.md` / `03-SRS.md` / `03-FRD.md` | requirements agent | one, by document type |
| `04-user-stories.md` | stories agent | stories trace to requirement IDs |
| `05-<option-id>.md` | option subagent | one per option the user picks |

The Handoff block:

```
### Handoff
Status: ready | blocked
Open questions: ...
Assumptions: ...
```

Stage files are the user's to edit between stages. The orchestrator never overwrites an edited stage file without asking.
