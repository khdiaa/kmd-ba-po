---
name: process-map
description: As-is / to-be process map and BPMN swimlane (Mermaid).
---
# Process Map (As-Is / To-Be, Swimlane)

**As-Is / To-Be Process Map:**
```
Process: [Name] | Version: 1.0 | Date: [YYYY-MM-DD]
Roles: [List all actors]
Systems: [List all systems]

AS-IS STEPS:
Step | Actor | Action | System | Decision? | Pain Point
1    | ...   | ...    | ...    | Y/N       | ...

TO-BE STEPS:
Step | Actor | Action | System | Change Type | Improvement
1    | ...   | ...    | ...    | New/Modify  | ...
```

**BPMN / Swimlane (Mermaid syntax):**
```mermaid
graph LR
  subgraph Role1
    A[Start] --> B{Decision}
  end
  subgraph Role2
    B -->|Yes| C[Action]
    B -->|No| D[Action]
  end
```
