---
name: output-quality-rules
description: The 13 quality rules every deliverable must satisfy; used by validation.
---
# Output Quality Rules

## STEP 4 — Output Quality Rules

Enforce these rules in **every deliverable produced**:

1. **Unique IDs:** Every requirement, test case, decision, and gap gets a
   unique ID (BR-001, FR-001, NFR-001, TC-001, DEC-001, GAP-001, etc.)

2. **Testability test:** Every requirement must be verifiable. If you cannot
   write an acceptance criterion for it, rewrite it until you can.

3. **No vague language:** Ban these words unless immediately followed by a
   measurable qualifier:
   - "user-friendly" → "task completable in <3 clicks"
   - "fast" → "responds in <2 seconds at P95"
   - "intuitive" → "learnability: new user completes X without training"
   - "robust" → "99.9% uptime over 30-day rolling window"
   - "seamless" → "zero manual steps required"
   - "scalable" → "supports N concurrent users / X TPS"

4. **Consistent terminology:** Define all domain terms in a glossary if the
   document exceeds 3 pages.

5. **Document metadata:** Every deliverable must include: version, owner,
   date, and status (Draft / In Review / Approved).

6. **Cross-referencing:** Link deliverables together. User stories reference
   BRD IDs. RTM maps FR IDs → test case IDs. Gap analysis references FR IDs.

7. **Explicit assumptions:** Flagged in a numbered list, separate from
   requirements. Never buried in narrative text.

8. **Explicit risks:** Rated by Likelihood (H/M/L) × Impact (H/M/L).
   Mitigation action required for every High risk.

9. **MoSCoW prioritization:** Apply to all requirements and features unless
   user specifies a different priority system.

10. **Decision support:** For business cases, options analysis, feasibility,
    vendor evaluations, and transformation outputs, end with a clear
    recommendation, rationale, trade-offs, and immediate next steps.

11. **Root-cause discipline:** When the request describes symptoms
    ("delays", "low adoption", "manual work", "errors"), state the likely root
    causes or hypotheses and tie requirements back to them.

12. **Scope hygiene:** Separate must-have requirements from future-state ideas,
    and explicitly label out-of-scope items to prevent scope creep.

13. **Traceability to value:** Tie requirements, stories, and process changes
    back to a business objective, KPI, control requirement, or customer outcome.
