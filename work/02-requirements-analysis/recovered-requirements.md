# What the previous requirements add to Constella

Stage 2 · 15 December 2026 · Review draft, not additional approved scope. Read alongside [the working draft](mvp-specification.md). Confirmed decisions take precedence. Each row covers only the difference; the checks illustrate what would distinguish a working product from one that meets only the broad goal.

**Start with the team pilot.** The current spec permits a product that coordinates tasks but cannot update our Vikunja projects. The old pilot required both. It also accepted losing tracker assignments on departure, whereas 3.8 requires historical task ownership to survive. Losing a live assignment is not the same as losing the record of who was responsible.

Source key: numbers after **R** IDs or **§** are lines in `../PM-agent/specs/requirements.md`; **V** = `../PM-agent/docs/product-vision-and-milestone-boundaries.md`; **J** = `../PM-agent/docs/notes/development-journey-and-video-log.md`. Old IDs identify evidence, not new approvals. Organization means the whole group; team means a unit within it (§11).

## 1. Working together through existing tools

Already covered: working through personal agents, tracking responsibility, background participation, delegated judgment, refusal and continuity when tools change. The following are more specific pilot and interaction requirements.

| Candidate | Observable behaviour | Example check |
|---|---|---|
| Existing agents · R-01, R-02, R-25 §19–20,38; V15,35,59 | Start with existing Hermes users doing project work. Retain native Desktop and remote access alongside the person's file and task tools. Other runtimes and non-project work are longer-term aims, not a universal framework or beginner onboarding requirement. | Mina continues in her existing Desktop conversation rather than adopting another chat client. |
| Task integration · R-04 §22,120; V27,60 | Read and write Vikunja for our team under each person's own authority and identity. Match organization teams and projects across tracker and files. Keep essential coordination facts the tracker cannot show. No mandatory tracker, common field set or workflow for other teams. | Mina assigns Leo a task through her agent. Leo sees it in the corresponding project; an agent acting for a nonmember cannot make the same update. |
| Managed projects · §56,60 | Share tracker projects with teams only, even for a single recipient (a real one-member team or no grant). The organization admin account owns managed projects; creating one confers no personal admin rights. Operator privileges and unmanaged native admin changes were outside this guarantee. | A direct folder share does not create a direct tracker share. General can hold ungrouped tasks and files but is not a team. |
| Departure · §44,62; J112 corrects J128 | Disable tracker sign-in and sessions before removing memberships, retaining the account, comments and creator names. The old pilot accepted assignment deletion on loss of project access, even for completed tasks. **Apply 3.8:** historical responsibility still has to be recoverable; do not import the old waiver as permission to lose it. | Remove Leo. His session fails. Can a colleague identify his past assignments even if the tracker no longer lists him? A comment author alone is not proof. |
| Scheduled work · R-21 / PF-005 §34 | Report progress, results and precise requests for help durably in the originating ordinary Desktop task chat. No silent rerouting, file-only delivery, repeating unchanged requests or assuming a reply resumes work. MVP inclusion was undecided. | A scheduled review needs a missing figure. The original chat shows what is needed once, not just a file path. An answer alone is not a restart confirmation. |

### Who may contact whom? · §46,52,54,56,79

- Previously everyone in the organization could message everyone by default. An organization could instead require a shared team. General never qualifies. A receiver can switch reception off privately.
- Administrators can grant broader contact or block an individual, recording reason and expiry. A block wins, never targets an entire team and is distinct from disconnecting an agent. Person rules apply across teams; team rules apply only in a verified work context. No separate contact-only audience list. Organizations could customize the baseline without removing the standard options or weakening restrictions.
- **Check:** Mia and Leo share no team. Under the restrictive policy an exception lets Mia contact Leo, not read his files. An active personal block defeats the exception. Even authorized requests remain subject to Leo's disclosure and action limits.

## 2. Personal continuity and recovery

Area 2 already protects a person's identity, private history and learning. These candidates specify what preserving them means in ordinary use.

| Candidate | Observable behaviour and check |
|---|---|
| Native memory · R-22, R-24, R-25 §35,37–38,66; V49–55 | Keep Hermes's own memory authoritative. Do not replace it with product-managed memory or require review of every personal save. Joining preserves existing understanding without importing the personal profile into the organization. Remembering a preference neither publishes it nor authorizes extracting a company copy of private expertise. |
| Personal backup · V62 | Regularly back up agent state to the person's device or drive, excluding workspace and document files. Check a backup contains agent state but not project documents. Contents, protection, cadence and restore guarantees remain open. This is distinct from a pre-move backup. |

**Current decision wins:** the old continuous-availability assumption (§37,77; V51) is not a condition of membership. An offline agent need not respond. No mirroring, replication or failover requirement follows.

## 3. Joining, managing access and moving an agent

Keep 3.1–3.9. These rows add convenience, administration, funding and recovery details to those outcomes.

| Candidate | Observable behaviour and check |
|---|---|
| Organization controls · R-23 §36,40,44,64 | Aim for one-click invitation acceptance and departure. Offer one web dashboard for members, team leads and administrators, with a common sign-in and role-limited controls over organizations, teams, projects, people, devices, agents, grants, messaging and removals. Unauthorized operations fail even outside the dashboard. Daily work never requires it. |
| Service access · R-23 §36,68; V56 | Connect authorized models and services without manually entering endpoints or keys. The old prototype allowed manual key setup; do not mistake this for the target. One organization's model budget must not fund another's work. Switching work context must not silently charge the first organization. Automatic provisioning and billing enforcement were deferred there. |
| Changing agents · §42,46 | A member can revoke their old agent from organization controls without losing personal messaging rights or disabling a replacement. Confirm affected services have disabled it; retry missed notices and apply missed removals before a restarted service serves requests. The archive allowed propagation delay for replacement; it does not waive departure protection in 4.8. |
| Assisted move · R-06 §24,70–75; V50 | Joining in place is fully supported. Offer help moving the same agent to the organization server, with verified backup, preserved history and skills, renewed credential connections, controlled schedules, retained source and rollback. Check a failed move is reversible and a scheduled task does not run twice. Supported hosts, downtime and exclusions are open. |
| Hosted privacy · §107,113–114; V76 | Isolate members and encrypt stored data and backups. Explain before moving that a privileged operator could inspect live memory and a model endpoint could log prompts. The old offer prohibited operator inspection of memory or logs by agreement, not a technical guarantee. Staying local remains possible. Test that another member cannot open the hosted workspace. |
| Personal files after moving · §114,121–122 | Existing personal projects stay on the original device unless deliberately moved. New hosted personal work gets private space. Organization projects stay in organization storage. Work on files on a separate personal device was conditional, not a prerequisite for joining. |

## 4. Shared files and permissions

Area 4 already covers custody, scoped grants, onward disclosure, revocation and continuity. The previous rules differed by resource; individual file access did not imply individual tracker access.

| Candidate | Observable behaviour and check |
|---|---|
| Direct access · R-08 §26,79,121–123; V28–29,53,60 | Members can directly access authorized server files. Agents act under verified delegation, not merely a claimed identity. Teams administer project workspaces and temporary grants. In personal work, search and read authorized team files without switching projects; edit in organization work only. Organization work cannot reach private files or another team's resources by default. A permitted read still does not authorize a personal copy. |
| Combined grants · §58 | Share folders directly with people or teams. Highest applicable right wins. If team edit access ends, an independent personal read grant survives. Leaving the organization removes that grant too; rejoining alone restores neither. |
| Consistent access · §42,56,79 | Apply current people and team membership across files, tasks and skills while respecting each resource's own rules. A missed membership update cannot leave a restarted service granting former access. Rank alone cannot unlock private material. |

## 5. Sharing and improving skills

Keep voluntary adoption, current operational procedures, collective improvement, contribution history, starter skills and continuity. These candidates concern **publishing and receiving** a shared skill, not whether a procedure is compulsory.

| Candidate | Observable behaviour and check |
|---|---|
| Discovery and audience · R-20 §33,48–50,56; V57 | Publish, update, discover and install selected skills, preferably generalized to remove private details. Choose all active members, named teams or named people. A later team joiner gains access to that team's releases. General is not an audience. The release keeps its chosen audience, not the publisher's work context. |
| Defaults and limits · §48–50,56 | Administrators set a default (initially Everyone) and a separate maximum audience without approval. Omitting the audience needs no extra prompt but still triggers both checks below. Judge the selected scope, not the headcount of named recipients. Changing the default does not retarget old releases. |
| Publishing checks · §48–54 | Check permission to publish and permission for this audience separately. Team or person exceptions can narrow or extend the allowed audience; apply team exceptions in the relevant context. Only a person can be blocked. A publishing block does not bar discovery or installation. |
| Refusal and approval · §48 | Save nothing on either failure. If only the audience is too broad, request separate approval and retry after approval. Example: an omitted audience defaults to Everyone but a team-only publisher cannot publish to Everyone silently. Approval for a wider audience does not remove a personal block. |

## 6. Organization agents

The former roles (§83–85; V37–45) were illustrations. The [current requirements](mvp-specification.md) retain starter skills and replaceable organization agents. The meeting helper alone illustrates the MVP integration. File curation, live recording and a particular platform are not required.

## 7. Distribution and independence

The [brief](../../docs/product.md#supporting-choices) already requires independent operation and adaptation. Compare these specifics with the live area 7 review before asking for any decision.

- **Deployment · R-09, R-19, R-20 §27,32–33; V9–11,50.** Run the team's services and state on its own server. Another organization can install and operate the product, including shared skills, without Nous Business/Cloud, our hosting or mandatory Vikunja. Paid hosting remains optional. This does not require local inference.
- **Extension · R-03, R-17, R-18 §13,21,30–31; V35,45,61.** Add tools, skills and separately deliverable modules without rewriting unrelated functions. Keep Hermes-only additions separable from coordination. A new tool should not require changing every agent integration. Preserve privacy and permissions across changes. Compatibility on upstream upgrades needs checking, not an assumed guarantee.
- **Licence · R-09 §27,118; V11.** Constella’s own review confirmed MIT and the mandatory dependency restrictions in 7.1 and 7.3. Do not equate using an optional pilot tracker with making it a core dependency.

## Historical items outside the candidate list

| Status | What to retain, not approve |
|---|---|
| Optional outside this MVP | R-07, R-10, R-11 §25,28–29; V41,59: phone-friendly remote Hermes chat and tools, not a terminal or admin dashboard. Execution and state stay on the chosen host. This is separate from background participation and scheduled results. |
| Earlier deferral | R-05 §23,106; V60: Discord integration was wanted longer term but deferred for the prior target. Interactions and identity linking were never settled. |
| Investigation, not baseline · §87–98; V57–58 | R-15 → PF-001 selective sharing now overlaps area 5. R-16 → PF-002 finding external skills relevant to the current task is distinct from browsing team releases; evaluation and installation policies open. R-12, R-13, R-14 → PF-003 individual sign-in, private profiles and file isolation matter for shared hosting, not joining in place. PF-004 personal ownership and multiple memberships are covered by areas 2–3 despite the former deferral. PF-005 is addressed under scheduled work. |
| Earlier technical choices, not requirements | §19,32–37,42,46–52,77,120–123; V32,35: adapters, Collective Wisdom reuse, roster distribution, communication and registry internals, tracker credentials, file transport and possible replication are not selected here. Preserve their user-facing constraints above. |
| Never approved · §142–152 | Mobile web app, container packaging, one organization per installation, a separate wrapped runtime, Vikunja as sole authority, developer workspace tiers, a particular durable job/audit/approval scheme and file-to-task automation with Discord updates. |

### Unresolved in the archive, not a new interview

Use [current open decisions](requirement-areas.md#gaps-that-need-jasons-decision) first. Do not ask again about answered cases. Remaining limits recorded in §100–139 and V76:

- **Authority:** target roles and scale, organization isolation, sign-in, allowed commands and file operations, tool and skill authoring or approval, sensitive disclosures and already-retained information. Shared memory does not imply sharing credentials or trusting instructions from another context.
- **Continuity:** scheduled versus event-driven work, offline authority, disconnect and restart behaviour, client-specific sessions, progress and approvals, project navigation and recovery. Remote client format remains optional.
- **Operation:** supported platforms and upgrades, backup and restoration, audit and retention, cloud versus local models, measurable cost, latency and success targets. No thresholds were set by this comparison.

This comparison covers the historical requirements register and cited product clarifications, not the archived designs, trials or implementation plans. The checks are illustrative, not runtime findings.