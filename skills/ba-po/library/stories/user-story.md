---
name: user-story
description: User story format and story template with acceptance criteria, DoR and DoD.
---
# User Story Template

**Story format:**
> As a **[persona]**, I want **[goal]**, so that **[measurable benefit]**.

**Story template:**
```
Story ID: US-001
Epic: [Epic Name]
Title: [Action-oriented title]
Story: As a [persona], I want [goal], so that [benefit].
Priority: Must / Should / Could / Won't
Complexity: S / M / L / XL
Dependencies: [US-xxx or none]

Acceptance Criteria:
- AC-1: [Observable, testable rule the story must satisfy]
- AC-2: [Observable, testable rule the story must satisfy]

Scenarios:
| ID | Scenario | Given | When | Then | Covers |
|----|----------|-------|------|------|--------|
| US-001-S1 | [Happy path] | [context] | [action] | [outcome] | AC-1 |
| US-001-S2 | [Negative / validation] | [context] | [action] | [outcome] | AC-2 |
| US-001-S3 | [Edge case / permission] | [context] | [action] | [outcome] | AC-1, AC-2 |

Definition of Ready:
- [ ] Story is understood by the team
- [ ] Acceptance criteria are clear and testable
- [ ] Dependencies are identified
- [ ] Sized by the team

Definition of Done:
- [ ] All acceptance criteria pass
- [ ] Unit + integration tests written
- [ ] Product Owner has accepted
- [ ] Documentation updated
```
