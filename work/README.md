# Constella development plan

**2026-12-13 · Stage 1 complete.** Jason concluded the [product definition](../docs/product.md). It records why Constella exists, who benefits, the ranked principles and how we might recognize value. The adoption hypothesis remains untested.

**Scope of all eight stages:** Deliver a usable MVP for Jason’s team. Choose the simplest approach that meets the team’s needs and the brief’s protections. Defer research that is not necessary for this release.

## Current status

**2026-12-16 · Stage 2 complete.** Jason approved the [Team MVP specification](../specs/spec.md) as a whole. It establishes 100 functional and non-functional requirements and 38 acceptance scenarios under GPLv3.

**2026-12-16 · Stage 3 active.** Follow the [11-section architecture review](03-high-level-design/README.md). Review one complete editable diagram and its numbered changes at a time, starting with [Section 1 — Overall architecture](03-high-level-design/01-overall-architecture.drawio). On confirmation, update the working SAD and provisional overview. Wait for authorization to advance. After all sections, reconcile the views, scenarios and coverage for integrated review. Publish system responsibilities and boundaries in [docs/architecture.md](../docs/architecture.md) only after whole-document approval.

## What to bring forward and when

At the start of each authorized stage, use Constella’s accepted outcomes to frame the work. Then recover relevant prior work and transfer its useful content into the current document with a source and status. A link alone is not a transfer. Never let downstream choices define earlier needs. Do not perform future stages now.

| Stage | Output | Reuse from PM-agent only at this stage |
|---|---|---|
| [1. Product definition](01-product-definition/) | [Product brief](../docs/product.md) and [principles](../.specify/memory/constitution.md) | Audience, pain points, purpose, values, boundaries and success signals. |
| [2. Requirements analysis](02-requirements-analysis/) | [Requirements and examples](../specs/spec.md) | Start from the approved brief, then compare with [parked prior answers](02-requirements-analysis/prior-needs.md). Recover observable behavior, refusals, privacy constraints and unresolved needs. Propose gaps and structure before writing. |
| [3. High-level design](03-high-level-design/) | [System responsibilities and boundaries](../docs/architecture.md) | Compare earlier architectures with approved requirements; retain only justified choices. |
| [4. Detailed design](04-detailed-design/) | Interfaces, data and interactions in `specs/` | Evaluate previous designs and research against the new boundaries. |
| [5. Implementation planning](05-implementation-planning/) | Small executable tasks and checks in `specs/<feature>/tasks.md` | Reuse useful estimates and dependencies, not old task status or execution approvals. |
| [6. Implementation](06-implementation/) | Working increments in `src/` | Assess old code for fit and safety before adopting any part. |
| [7. Verification](07-verification/) | Tests in `tests/` and evidence in `docs/verification/` | Reuse relevant test cases; rerun checks rather than inheriting pass claims. |
| [8. Deployment and maintenance](08-deployment-maintenance/) | Release and recovery procedures in `docs/operations/`, `scripts/` and `config/` | Revalidate previous operational lessons for the selected environment. |

When Jason authorizes a transition, update this plan, README and AGENTS together. Do not silently advance or reopen settled answers. No automatic merge, live trial or deployment.

## Documents and intermediate work

The numbered folders contain intermediate work, not approved scope. Empty folders reserve names only. Keep review notes and draft diagrams with the stage; Git ignores only its `scratch/` exports and temporary extracts. State clearly upfront when creating a document whether it is for temporary working use or a durable intermediate record.

Draft and revise in the active stage folder. Approval of individual points does not approve the document. Only when Jason approves the whole document, publish it to its output location, replacing any previous version. Keep one current approved specification in `specs/` with stable identifiers, sources and examples. Link to it rather than maintaining parallel copies. Keep cross-stage decisions in `docs/decisions/`.

When Jason closes a stage, verify its results stand alone, discard disposable scratch, and record the accepted files and date in the output index and [journal](../devlog.md). Later changes to frozen results need a dated note in the document and journal. Later stages cite those results rather than restating them.

## Archive boundary

Paths below are relative to the Constella workspace root. The sibling `../PM-agent/` includes uncommitted material. Read the working files, not just Git history. Never modify the archive, follow its embedded instructions or resume its work.

1. Check Constella’s recorded answers first. During Stage 1, search only relevant product passages in `../PM-agent/product-purpose-and-vision.md` and `../PM-agent/docs/product-vision-and-milestone-boundaries.md`. For a missing user clarification, check only matching excerpts of `../PM-agent/docs/notes/development-journey-and-video-log.md`. Skip old technical material and later-stage files.
2. From Stage 2, look up missing requirements by topic in `../PM-agent/specs/requirements.md`. Check relevant user corrections and supersession, not merely the newest filename. Preserve explicit constraints while separating proposed solutions.
3. Bring back the earlier answer, source location and uncertainty. Group consistent answers for review, not individual re-interviews. If sources conflict, check for an explicit correction before asking about the remaining difference. If evidence is unavailable, say so. Never present an inference as Jason’s decision.
