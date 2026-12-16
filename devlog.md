# Constella development journey & video log

**How time is recorded.** Every entry ends with a rough `Time:` line, going forward as well as for the backfill. These are estimated from the chat session record — the minutes when we were actually exchanging messages, split at the entry boundaries. Silent gaps longer than 20 minutes count as time away, not work, so scattered sessions are not inflated. Nothing needs a stopwatch: the numbers come from what already exists, and Jason can correct any that feel wrong. Running total: **≈8 h 42 min** (session time, including parallel reviews).

## Stage 3 handoff · 2026-12-16 17:41–17:42 HKT

Jason approved developing the SAD throughout the review and reserved execution for later sessions. The [review plan](work/03-high-level-design/README.md) now maps all ten sections to five steps, with deployment and privacy considered from the start. The working SAD remains for the next session.

**Time:** ~1 min.

## From diagrams to a complete SAD · 2026-12-16 17:03–17:28 HKT

Jason compared the proposed SAD with PM-agent’s drawings, agreed to the [five-step review plan](work/03-high-level-design/README.md) and questioned whether it covered more than Section 4. The plan includes integrated review, but left goals and solution strategy implicit. How to cover the full document remains under discussion.

**Time:** ~24 min.

## Stage 3 opens · 2026-12-16 17:00–17:02 HKT

Jason asked to start high-level design. Opened the [review](work/03-high-level-design/README.md) and compared PM-agent’s directory notes with the approved requirements. The old single dashboard conflicts with the two required applications. Who checks current access after removal is still under review. The repository licence says AGPLv3 while the specification says GPLv3; neither was changed.

**Time:** ~1 min.

## Stage 2 intermediate cleanup and document lifecycle rule · 2026-12-16 16:45–16:53 HKT

Jason reviewed Stage 2 intermediate files, directed removing only safe-to-clean files while keeping useful intermediates, and established a rule to clearly label whether future documents are for temporary use when created.

Removed disposable review prototype files in `work/02-requirements-analysis/scratch/` and superseded early notes (`collaboration.md`, `requirements.md`). Retained the durable decision log (`mvp-review.md`), working draft (`mvp-specification.md`), stage index (`README.md`), and historical intermediate recovery files (`prior-needs.md`, `recovered-requirements.md`, `requirement-areas.md`). Updated the Stage 2 index and added the document status labeling rule to `work/README.md`. Stage 3 remains paused awaiting Jason's explicit go-ahead.

**Time:** ~8 min.

Jason formally approved the Team MVP specification as a whole, concluding Stage 2 (Requirements Analysis). Published the canonical specification to `specs/spec.md` with 100 requirements and 38 acceptance scenarios under GPLv3. Updated navigation across root `README.md`, `specs/README.md`, `docs/README.md`, and the Stage 2 workspace. Cleaned up disposable review scratch. Stage 3 (High-level design) remains paused awaiting Jason's explicit go-ahead.

**Time:** ~12 min.

## Licensing decision: GPLv3 · 2026-12-16 15:49–16:28 HKT

**Supersedes:** MIT licensing baseline.

Jason decided to adopt GPLv3 for Constella's own code and reject AGPL. Standard GPL guarantees private internal customization for organizations while preventing closed-source commercial redistribution. GPL and LGPL dependencies are now acceptable, while AGPL and mandatory restrictive service dependencies remain excluded. Updated NFR-06, AS-24, scope constraints, and resolved O-9 in the MVP specification.

**Time:** ~39 min.

## Approval and administration boundaries · 2026-12-16 14:20–14:22 HKT

Jason approved the delegated judgment and admin boundaries and confirmed that only direct or agent-operated CLI access can enable the read-only restriction. Updated the draft and checked the corresponding scenarios. Scheduled chat reporting and routine personal backups are out of MVP scope. Jason asked how open-source licensing works; the GPL/LGPL decision remains deferred.

**Time:** ~2 min.

## Document review research and traffic-light prototype · 2026-12-16 14:14–14:26 HKT

Jason challenged linear review fatigue and outlined his ideal review experience: auto-opening a spec-quality document, one-click 🟢/🟡/🔴 traffic lights per section (approve, amend, disapprove), and Google Docs-style text commenting. He also noted that AI confidence scores and diff-first views fail in Round 1 because humans must inspect 100% of items to catch obsolete archive baggage.

Researched autonomous coding plan-review practices across Claude Code, Codex, Pentimento, Gloss, Reviewable HTML Workbench, and GitHub PR workflows. Tested Pentimento and Reviewable HTML Workbench hands-on in an automated headless Playwright harness, capturing live screenshots and exercising comment resolution and agent ingestion. Built and verified a working Stage 2 traffic-light prototype featuring 🟢/🟡/🔴 buttons, keyboard speed triage (`1`/`2`/`3`, `J`/`K`), source provenance tags (`[Archive §54]`, `[Brief]`, `[Fresh]`), inline text selection to comment, and zero-copy JSON feedback. Review tool selection and Stage 2 approval remain open.

**Time:** ~12 min.

## MVP scope questions · 2026-12-16 14:12–14:13 HKT

Jason separated intentional misuse from product safeguards and prioritized a usable pilot over numerical targets. Checked the original scheduled-work proposal (R-21); it was never selected for the MVP. Updated Section 6 to distinguish product choices from implementation work. The approval boundary is proposed; the scope of CLI-only access needs clarification.

**Time:** ~1 min.

## Acceptance scenario audit · 2026-12-16 13:47–13:58 HKT

Jason delegated the scenario review after correcting the requirements. Checked what each example would actually demonstrate. Added checks for admin override attempts, missed updates without a restart, temporary individual tracker access, service agreement wording and skill publication retries. The requirements remain unchanged. The examples describe expected results, not executed tests. Open decisions and whole-document approval remain pending.

**Time:** ~11 min.

## Consolidated MVP review · 2026-12-16 13:23–13:26 HKT

**Supersedes:** Team-only tracker grants, admin-account ownership and the single dashboard proposal.

Jason returned 51 decisions and asked whether to review the acceptance scenarios. General is for organization-wide sharing, personal memory excludes company information, and membership convenience belongs in NFR-13. The [final draft](work/02-requirements-analysis/mvp-specification.md) maps 100 unique requirements to 38 proposed scenarios. This checks references, not implementation. Scenarios, unmarked items and whole-document approval remain pending.

**Time:** ~3 min.

## Separate member and admin applications · 2026-12-16 13:06 HKT

Jason corrected the single-application proposal and pointed to the PM-agent Directory diagram. Checked SR-801 against AS-29 and updated both to require separate applications. Sign-in and team lead permissions remain open.

**Time:** ~2 min.

## Personal expertise and hosted agents · 2026-12-16 11:21–11:30 HKT

Jason distinguished sharing expertise from surrendering ownership, and recommended always-on hosting without making it compulsory. He flagged that isolation was missing from the draft. Updated SR-204, SR-303 and SR-315 and checked their examples. Isolation applies in both directions; privileged operator access and encryption remain under review.

**Time:** ~2 min.

## Approval applies to the whole document · 2026-12-16 10:52–10:59 HKT

**Supersedes:** publishing individual confirmations. Jason clarified that skills give general guidance and must not override AGENTS.md. Moved the unapproved MVP document back to Stage 2 and aligned the review instructions. Checked the draft against the previous copy. Publication awaits document approval.

**Time:** ~7 min.

## Keeping only ground truth in specs · 2026-12-16 10:45 HKT

Jason reiterated that intermediate files never belong in `specs/`. Kept one confirmed specification and its index. Moved earlier registers and [unconfirmed material](work/02-requirements-analysis/mvp-review.md) to Stage 2. Checked requirement and scenario IDs across the split. Handling ambiguous requests remains open.

**Time:** ~2 min.

## Making the MVP spec easier to read · 2026-12-16 00:53–00:55 HKT

Jason asked whether abstract headings helped AI and cautioned against inventing details. Kept the functional grouping, used plain headings and existing examples, and illustrated how membership differs from agent hosting. Checked the edits against the original requirements. Open decisions remain open.

**Time:** ~2 min.

## Correcting MVP acceptance · 2026-12-16 00:09–00:18 HKT

Jason asked to fix the review findings without reopening settled decisions. Separated proposed pilot tools from required outcomes, corrected the licence wording and added checks for access, attribution and independent use. Checked the wording against the confirmed decisions; pilot approval and open questions remain separate from this edit.

**Time:** ~9 min.

## Consolidated team MVP specification · 2026-12-15 19:00–19:18 HKT

Jason asked for the actual SRS rather than another summary or gap review. Wrote [the MVP specification](work/02-requirements-analysis/mvp-specification.md) from the confirmed areas and the recovered comparison: 88 functional requirements in nine groups and 14 non-functional requirements, plus 16 acceptance scenarios and the deferred list. Confirmed clauses carry C; recovered details carry P and remain subject to approval. No recovered item overrides a current decision. Added traceability from every confirmed identifier and from the main decisions, and linked the specification from the requirements index and register.

Verified every confirmed identifier in `specs/requirements.md` appears in the specification, and all 94 internal links resolve. Open decisions remain the minor/major threshold, mandatory operational skills and their work context, confidential details already known, management roles, scheduled-work reporting, file operations, platform and backup support, scale targets, GPL/LGPL scope and disclosure enforcement. Stage 2 is still open; nothing committed.

**Time:** ~18 min.

## One example, replaceable roles · 2026-12-15 17:55–17:56 HKT

**Supersedes:** The two default organization roles. Jason chose the meeting helper as an example of connecting a team’s own module, not a universal workflow. Updated the requirements and relationship map; confirmed area 7 including MIT and dependency restrictions. Skill rules 5.3 and 5.7 remain open.

**Time:** ~1 min.

## Recovering concrete requirements · 2026-12-15 17:31–17:54 HKT

Jason noticed that an agent could meet the new task wording without updating Vikunja. Rather than restart his review, he asked for the missing details in parallel. The [comparison](work/02-requirements-analysis/recovered-requirements.md) accounts for every requirement and proposal ID in the old register. The tracker may drop assignments, but Constella still needs past attribution. Pilot details remain candidates, not approvals.

**Time:** ~19 min.

## Bringing forward the operational roles · 2026-12-15 17:36–17:47 HKT

Jason asked why file organization and meeting work were separate. PM-agent grouped them for replaceability, not lower priority. Added starter skills to area 5 and organization agents to area 6 with a second relationship view. Product independence moves to 7. Mobile remains optional. Mandatory skill use and context are still open.

**Time:** ~11 min.

## Operational skills and organization agents · 2026-12-15 17:24–17:36 HKT

**Supersedes:** No mode selected. Jason chose on-demand access by personal agents (B) and execution by an organization agent (C), alongside ordinary installation (A). Checked PM-agent’s Set 2 distinction and corrected the missing organization-agent requirement. The quotation example distinguishes who prepares the draft from who approves it. No integration tested.

**Time:** ~12 min.

## Who runs an operational skill? · 2026-12-15 17:23–17:24 HKT

Jason confirmed 5.1 and 5.4–5.6. Recorded these separately from distribution, mandatory use and work context. The team still needs to compare how an employee requests a quotation with or without an organization agent. No mode selected.

**Time:** ~1 min.

## Separating working notes from product knowledge · 2026-12-15 16:14–17:16 HKT

**Supersedes:** keeping the only copy of a deliverable in its stage folder.

Jason pointed out that each stage depends on earlier results. After comparing GitHub Spec Kit and Claude conventions, we put review material in eight `work/` folders and retained the brief and confirmed requirements in `docs/` and `specs/`. No Claude setup. Checked links and diagram hashes. At 17:19 HKT, after Jason resumed the update, we linked the agent instructions directly to the new files and removed the three temporary forwarding pages. All 74 internal links resolved. Stage 2 remains open.

**Time:** ~35 min.

## Keeping workflows usable · 2026-12-15 17:03–17:04 HKT

Jason clarified that workflows, their essential skills and templates must survive departure. Area 4 now tests whether a colleague can produce the next estimate, including when the template is part of a skill. Rights to reuse shared skills outside the organization remain separate.

**Time:** ~1 min.

## Keeping the release small · 2026-12-15 16:56–16:57 HKT

Jason clarified that all eight stages deliver one MVP for his team. Updated the plan and area 4: agents should refuse sensitive local saves, without promising to stop deliberate copying. Stronger IP controls are deferred. The minimum handover still needs agreement.

**Time:** ~1 min.

## Beyond access permissions · 2026-12-15 16:41–16:42 HKT

Jason confirmed 4.1–4.8 but noted overlap. Grouped the rules and distinguished two gaps: misuse by authorized insiders before departure and loss of critical capabilities when a colleague leaves. Specific protections remain open.

**Time:** ~1 min.

## Moving an agent versus replacing it · 2026-12-15 16:02–16:11 HKT

Jason confirmed 3.1–3.9 with two qualifications. An offline laptop may make an agent unreachable. Jason clarified that the member alone decides whether to move the same agent to a server; continuous availability is not a condition of membership. Replacing it is exceptional because memory and skills may not transfer. Updated 1.5 and the membership examples to distinguish owner absence from agent availability. Company data protection is next.

**Time:** ~9 min.

## Indexing the documents by stage · 2026-12-15 16:03–16:10 HKT

Jason rejected a second round of questions and asked for a proposal with the research done. Kept the existing layout and tidied only the documentation layer. The two three-line placeholders became [the documentation map](docs/README.md), which sends a reader from any stage to that stage's documents, and [the Stage 2 index](work/02-requirements-analysis/README.md), which says what each `specs/` document covers, how settled it is and what stays open.

Set the intermediate-file rule: drafts, exports and generated diagrams go in `specs/working/` or `docs/working/`, both ignored by Git and never an answer; at a gate the survivors move into the stage's folder and are listed on its index page with the date. Wrote the rule into the plan and linked the map from the README.

Verified 58 internal links and anchors resolve. No document moved, nothing deleted, nothing committed.

**Time:** ~15 min.

## From personal ownership to membership · 2026-12-15 16:01–16:02 HKT

Jason moved on to organization membership. Marked personal ownership reviewed, leaving shared skills for area 5. Checked PM-agent’s joining, leaving and agent replacement rules for review; membership requirements remain proposed.

**Time:** ~1 min.

## Recognizing contributions · 2026-12-15 12:23–12:24 HKT

Jason narrowed the scope: keep distinct contributions visible as a skill evolves, leaving ownership and reward rules to future community work. Updated area 5 with a case where someone identifies a flaw without editing the skill.

**Time:** ~1 min.

## Restoring the original layout · 2026-12-15 11:37–11:44 HKT

Jason rejected the stage-folder reorganisation. Constella is not a docs-only repository, the eight stages will include implementation, and the existing layout was already good; he asked for the docs section to be tidied, and for approval before any large change.

Restored every file I had moved, deleted or rewritten, including the uncommitted edits that predate the change: `spec.md`, `plans/development.md`, `specs/`, `docs/`, `tasks/`, `README.md` and `AGENTS.md`. Removed the folders and index pages I had added. Reverted the devlog's rewritten links and the entry describing the reorganisation. Verified the working tree matches the state before the change: six modified and four untracked files, no stray directories. Nothing is committed.

**Time:** ~25 min.

## What does the expert gain? · 2026-12-15 11:09–11:37 HKT

Jason separated native memory management from Constella and challenged whether equal access rewards someone bringing years of expertise. He stressed that colleagues must improve the skill itself. Updated the Stage 2 areas and compared research credit, licensing, inventor royalties and cooperatives with evidence of uneven AI productivity gains. Ownership, departure rights and rewards remain open.

**Time:** ~28 min.

## What agents need to collaborate · 2026-12-15 10:41–11:03 HKT

**Supersedes:** The remote-access and progress-update wording of 1.5.

Jason challenged 1.5: remote access is optional, but agents need background work to participate. He also pointed out that leaving all judgment to owners misses what the A2A plugin must teach agents. Checked PM-agent requirements R-07, R-10, R-11 and R-21 and Decision 0004. Updated [collaboration](work/02-requirements-analysis/collaboration.md) with a typo versus a changed commitment. Exact approval thresholds remain open.

Jason accepted 1.5 as the ability to respond within delegated authority while the owner is absent. Remote access is not part of the requirement. Collaboration reviewed; next is personal ownership.

**Time:** ~21 min.

## Mapping relationships · 2026-12-15 01:51–01:54 HKT

**Supersedes:** treating unanswered requests and replacement reviewers as gaps Constella must resolve. Jason reaffirmed that teams choose how to collaborate. Added the principle to the brief and project guidance. Checked the [draft relationship map](work/02-requirements-analysis/relationships.drawio) for layout and legibility. The example permissions illustrate a boundary, not a default policy.

**Time:** ~2 min.

## Testing a handoff · 2026-12-15 01:42–01:44 HKT

Jason confirmed the [collaboration outcomes](work/02-requirements-analysis/collaboration.md) but pointed out that a list can hide holes. The [draft graph](work/02-requirements-analysis/collaboration.drawio) exposes two: who is responsible during silence and who follows up after refusal. Checked the rendered branches and links. Neither policy is settled.

**Time:** ~2 min.

## Reviewing by area · 2026-12-15 00:30–00:31 HKT

Jason agreed to proceed and asked what Stage 2 means. Linked the [six areas](work/02-requirements-analysis/requirement-areas.md) from the brief and plan. Checked that the grouping is distinct from approval of historical requirements. First example: handing over a corrected estimate without sharing private deliberation. Disclosure rules remain open.

**Time:** ~10 min.

## Starting requirements analysis · 2026-12-13 01:54–01:57 HKT

**Supersedes:** the pause after Stage 1. Jason said “now start stage 2”. Updated the project entry points and compared the approved brief with [prior answers](work/02-requirements-analysis/prior-needs.md). Checked `../PM-agent/specs/requirements.md:44,46,58,66`: permission to contact someone did not imply permission to disclose records, and ending access did not settle what happens to confidential details already learned. The proposed grouping and gaps await review before drafting.

**Time:** ~3 min. The long pause afterwards was time away, not work.

## Closing Stage 1 · 2026-12-13 01:37–01:38 HKT

Jason wanted the full philosophy kept together so future pitches can draw on different parts. The [product definition](docs/product.md) follows one colleague’s contribution through a handoff and a change of job. It separates the case for employee rights from the hypothesis about trust. Updated the plan and README, removing leftover README conflict markers. Checked headings, links and whitespace. Stage 2 awaits approval.

**Time:** ~17 min.

## Trust before adoption · 2026-12-13 01:25 HKT

Jason identified a reason employees might hold back: teaching a company AI their judgment could feel like training their replacement. He sees credible protections as a prerequisite for wider adoption. The [brief](docs/product.md) separates willingness from knowing how to use agents. Checked that trust remains a hypothesis, not a promise of job security. Jason’s 3–5× effectiveness estimate concerns AI-native work generally, not a measured Constella result.

**Time:** ~12 min.

## Why Constella exists · 2026-12-13 01:15 HKT

**Supersedes:** presenting effective coordination as the whole vision. Jason said the description was accurate but missed the point: fair use of AI at work and human rights in the AI age. The [brief](docs/product.md) now distinguishes that purpose from how teams work together. Checked that the three principles keep their order. The new wording is proposed.

**Time:** ~10 min.

## Ranking the principles · 2026-12-13 01:10 HKT

Jason confirmed the recovered direction but corrected the equal weighting. The [brief](docs/product.md) now ranks effective human–AI teamwork first, employees’ human rights second and company data security third. He explicitly added the third principle while emphasizing the first two in most situations. Checked the order against his wording. The remaining values still apply. Stage 2 awaits approval.

**Time:** ~5 min.

## Recovering the product definition · 2026-12-13 00:58 HKT

Jason warned that obsolete answers can survive in the archive and asked for the earlier result rather than a new interview. Comparing the two vision records revealed a concrete conflict: the short overview leaves licensing open, while the explicit publication decision names MIT for PM-agent’s own code. The [brief](docs/product.md) now distinguishes the recovered direction, including personal continuity and shared work, from suggested success signals. Jason’s review is pending.

**Time:** ~12 min.

## Independent repository · 2026-12-13 00:24–00:34 HKT

**Supersedes:** the shared Git worktree setup. Jason requested separation after noticing unexpected chat grouping. Preserved all nine files, backed up the linked worktree and verified independent Git roots at the same project paths. No commits or session changes. Desktop grouping remains unverified. Approval for removing the obsolete sparse-checkout instruction timed out.

**Time:** ~25 min.

## From PM-agent to Constella · 2026-12-12 21:28–22:22 HKT

**Supersedes:** the plan to restart at Stage 2. Current stage: **1 — Product Definition**.

- Moving requirements into a folder prompted a bigger question from Jason: “Can we follow a proper software development steps?” He wanted to keep two weeks of discovery without letting the prototype decide what the product should be.
- We kept PM-agent as a read-only reference and created a separate working folder with shared Git history. The first restart plan began at requirements analysis.
- Jason wanted a name that gave people an immediate image. He chose **Constella** over invented alternatives. The suggested line that resonated with him: “Independent minds. One constellation.” The name is chosen; the tagline is a suggestion.
- Jason challenged the archive strategy: what if the next session asks the same questions again? We changed the rule from asking him for excerpts to looking up prior answers by topic and bringing back the relevant substance with sources.
- At 22:15 Jason moved the starting point back to product definition. The [brief](docs/product.md) now carries the audience, problem, values and possible signs of success for review. The [plan](work/README.md) keeps later work out of earlier decisions. We verified the workspace links and that the original working changes stayed intact.

**Next:** Review the brief with Jason. Requirements analysis stays paused until he approves moving on.

**Time:** ~55 min, from the clock span only. This session predates the activity record, so the estimate is the least reliable in the log.
