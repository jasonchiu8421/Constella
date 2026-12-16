# High-level design · Stage 3

Durable review record · Opened 2026-12-16. No architecture approved yet.

[Plan](../README.md) · [Product brief](../../docs/product.md) · [Approved MVP requirements](../../specs/spec.md)

## Agreed review plan · 2026-12-16

**Next session: Step 1.** Create the working Software Architecture Document (SAD) as `work/03-high-level-design/architecture.md` with all ten sections below. Draft the goals and constraints from the approved brief and specification before continuing the comparison. The membership notes below are preliminary, not a completed review.

| Step | Work and expected result | SAD sections |
|---|---|---|
| 1. Compare prior work | Identify what to retain, change, remove or add from PM-agent, citing sources and requirements. Flag constraints on hosting, ownership, privacy and permissions from the start. | §1 Introduction |
| 2. Design the overall system | Agree on the solution strategy before reviewing individual components. Draw the system context and overall architecture. Show where software runs, who controls data and where permissions are enforced. | §2 System Context · §3 Solution Strategy · §4 System Architecture · §6 Deployment View · §7 Cross-cutting Concepts |
| 3. Review components | Review one component at a time with Jason. Pair editable Draw.io diagrams with Markdown notes on responsibilities, dependencies and shared safeguards. Update the overall design as needed. | §4 System Architecture · §6 Deployment View · §7 Cross-cutting Concepts |
| 4. Review the integrated design | Walk through ordinary and failure scenarios. Review runtime and deployment diagrams, privacy and access across components. Check every approved requirement against the design and flag gaps. | §5 Runtime View · §6 Deployment View · §7 Cross-cutting Concepts · §9 Requirements Coverage |
| 5. Consolidate and approve | Reconcile the working SAD, diagrams, decisions and remaining risks. Publish to `docs/architecture.md` with supporting diagrams only after Jason approves the whole document. | All sections |

**Throughout:** Update §8 Architecture Decisions (alternatives and rationale), §9 Requirements Coverage (stable requirement IDs) and §10 Risks and Open Questions as the design develops. Keep proposals distinct from decisions. Leave detailed APIs, schemas and algorithms for Stage 4. At each handoff, update the next session’s starting point above.

## Step 1 · Membership and access

**Comparison question:** Who records membership changes, and who refuses access when a membership ends?

Test the boundary with Mina’s shared estimate. Replacing her agent must disable the old connection without removing Mina. Leaving the team must end access based on that team, even if a service missed the change. Her past decisions still carry her name, and rejoining does not restore old permissions (SR-306, SR-308–310; §3.5).

**Historical candidate, not adopted:** PM-agent’s Directory recorded membership and agent connections. Each service applied its own resource rules using membership updates. This separates who belongs from what they may do, but delivering an update alone does not establish that a service stopped accepting old permissions. The former single dashboard conflicts with SR-801: Constella requires separate member and admin applications. Neither app can bypass permission checks (SR-802).

Source: `../PM-agent/docs/diagrams/03-directory-architecture.md:5–19` from the repository root. The notes describe a draft, not running software.
