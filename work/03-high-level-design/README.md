# Stage 3 · Architecture review

**Section 2 · Personal agents:** [Inside one personal agent · v3](02-personal-agents-v3.drawio) · [Decisions](02-personal-agents.md). Section 2 confirmed and closed on 17 December 2026, including workspaces. Section 1 confirmed on 17 December 2026; reconcile as later sections are confirmed: [Two-tab overview: everyday work and permissions](01-overall-architecture.drawio) · [Notes](01-overall-architecture.md).

**Section 3 · Organization management (draft):** [Drawing](03-organization-management.drawio) · [Changes and trade-offs](03-organization-management.md).

**Section 6 · Shared file access (draft):** [Drawing](06-shared-file-access.drawio) · [Changes and trade-offs](06-shared-file-access.md).

**Section 7 · Task and project coordination (confirmed 17 December 2026):** [Drawing v3](07-task-coordination-v3.drawio) · [Changes and trade-offs](07-task-coordination.md).

## Review sequence

Aim for roughly an hour of Jason’s review time across the remaining sections and final review. This is a guide, not a deadline. Save time by avoiding repeated work, not by skipping checks.

Reuse the actual PM-agent `.drawio` files and companion notes after checking them against the specification and corrections. Copy correct files into Constella unchanged; patch only affected parts of partial matches, preserving layout. A section can point to an existing view. Draw from scratch only for missing views. Show the full drawing but focus review on changes and genuine blockers.

| # | Section | What to show |
|---|---|---|
| 1 | Overall architecture | Whole system, external systems, ownership and connections |
| 2 | Personal agents | Hermes Desktop, runtime, Constella integration, private stores and organization connections |
| 3 | Organization management | Member and admin applications, Directory, identity, membership and management relationships |
| 4 | [Permissions and privacy](04-permissions-and-privacy.md) | Confirmed 17 December 2026 · Reuses Sections 1 and 2 |
| 5 | [Agent-to-agent communication](05-agent-communication-v2.drawio) (v2 confirmed 17 December 2026) | Sender, relay, native receiver, approvals and reply · [Notes](05-agent-communication.md) |
| 6 | Shared file access | Storage, direct and delegated routes, services and enforcement |
| 7 | Task and project coordination | Tracker, projects, assignments and historical records |
| 8 | [Skill registries](08-skill-registry-v3.drawio) · Confirmed 17 December 2026 | Publication, installation, on-demand retrieval, storage and contribution history · [Notes](08-skill-registry.md) |
| 9 | [Team-owned organization agents · v2](09-organization-agents-v2.drawio) | Confirmed and closed 17 December 2026 · Team chat, automation and A2A on one runtime with team access · [Notes](09-organization-agents.md) |
| 10 | [Deployment and recovery](10-deployment-and-recovery.drawio) | Tab 1 approved 17 December 2026 · Tabs 2–3 pending (recovery table, backup policy) · [Notes](10-deployment-and-recovery.md) |
| 11 | [Modularity and independence](11-modularity-and-independence.md) | Draft dependency table for review instead of a diagram |

## How each section works

Jason reviews the diagrams only. The agent maintains the SAD and companion notes. After each revision, check the actual drawing tabs, nested components, stores, arrow directions and permission boundaries against the prose in both directions. Fix prose drift without asking for another review. Do not introduce design choices only in text; show material changes in the diagram for review. Keep requirements, explicit decisions, unresolved risks and implementation evidence distinct.

- **Recover and resolve.** Compare relevant PM-agent drawings, companions, decisions and later corrections with the [brief](../../docs/product.md) and [approved specification](../../specs/spec.md). Retain compatible architecture and layouts. Apply settled changes. Search for prior solutions before proposing the simplest fix for a gap.
- **Draw before asking.** Complete the `.drawio` proposal independently. Interrupt only if an unresolved fundamental decision materially changes the structure and no reasonable provisional choice exists. Do not ask about routine engineering, settled requirements or Stage 4 details.
- **Prepare the review.** Show ownership boundaries, nested components, explicit stores and labeled directional connections. Distinguish requests from permission distribution and inherited design from changes. Add views only for distinct perspectives. Check connectors and inspect the rendering for collisions. Lead with the drawing, a short explanation and numbered modified or new decisions tied to visible boxes and arrows, with reasons and trade-offs.
- **Revise and stop.** Apply feedback directly to the drawing and companion together. On section confirmation record the decisions in the [working SAD](architecture.md), update affected sections and reconcile the provisional overview. Start the next section only when Jason authorizes it.

## Integrated approval

After all 11 reviews, reconcile diagrams and relationships, walk successful, denied and failed operations and verify coverage of all 100 requirements and 38 scenarios against responsible components and enforcement points. Consolidate the ten-section SAD for integrated approval. Publish to `docs/architecture.md` only after whole-document approval. Stage closure and advancement are separate. No technology selection, detailed design or implementation.

## Internal references

[Research and mappings](comparison.md) · [Earlier design text](design.md) · [Retired HTML review](comparison.html) · [Development plan and archive rules](../README.md). Preserve this evidence and prior feedback. The section reviews replace the five-step plan and HTML voting; do not extend or rebuild that review or transfer votes.