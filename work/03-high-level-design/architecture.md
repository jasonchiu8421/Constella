# Constella · Software Architecture Document

Working draft · 17 December 2026 · [Stage 3 review](README.md). Section 2 closed with workspaces on 17 December 2026. Sections 1, 2, [4](04-permissions-and-privacy.md), [5](05-agent-communication.md), [7](07-task-coordination.md) and [8](08-skill-registry.md) confirmed; integrated approval pending.

## 1. Introduction

### Goals

Constella helps colleagues continue each other’s work through their existing agents. When Mina hands Leo an estimate, he needs the shared figures he is allowed to see, the decision needed and who is responsible. He does not need her private chat. When Mina leaves, colleagues must still be able to prepare the next estimate using the shared procedure and template.

The [product brief](../../docs/product.md) ranks three goals:

1. **Coordinate people and agents.** Keep human responsibility clear without prescribing how teams assign or follow up on work.
2. **Protect contributors’ rights.** People keep their agents, private lives and personal expertise. Sharing a method does not transfer ownership.
3. **Protect company data.** Keep shared work usable by authorized colleagues and prevent unauthorized access, disclosure and reuse.

### Constraints from the [team MVP specification](../../specs/spec.md)

- **Ownership and privacy.** One personal agent continues across organizations. Its native memory remains personal; identifiable company facts belong in organization records. Private conversations stay private even when they concern work. Restrictions follow facts into summaries and onward sharing. Agent refusal cannot prevent deliberate manual copying (SR-129, SR-130, SR-201–208, SR-401, SR-405).
- **Authority.** Membership belongs to the person, not the device or agent connection. Contact does not grant access. A receiving agent must distinguish routine actions from those needing approval and refuse prohibited actions even with approval. Neither rank nor a different entry point overrides permissions (SR-103, SR-108–110, SR-128, SR-306, SR-802).
- **Hosting.** Recommend the always-on team server for a local Hermes backend, but allow members to decline or go offline. Protect hosted agents from neighboring workloads and limit their access to the host. Require contractual privacy protections and notice before a move, encryption of stored data and backups, and reversible moves without duplicate scheduled work (SR-303, SR-313–318, NFR-01, NFR-03).
- **Everyday work.** Keep Hermes Desktop and existing Hermes agents for the pilot. Support Vikunja reads and writes under each member’s authority. Keep essential records when tools change. Member and admin applications are distinct; neither is required for everyday work (SR-101, SR-701–704, SR-801, NFR-12–14).
- **Independent operation.** Organizations must be able to install and operate Constella on their own infrastructure without mandatory hosted team services or proprietary SaaS. The specification requires GPLv3 for Constella and excludes mandatory AGPL or restrictive service dependencies. Keep integrations and organization agents replaceable without weakening protections or rebuilding coordination (SR-603, NFR-04–11).

## 2. System Context

Members use Hermes Desktop with one personal agent across organizations. Each organization controls its own services, shared records and optional agents. Members can also open shared files and the tracker directly. The pilot uses Vikunja; the model provider is independent of membership. Infrastructure operation confers no product permissions.

## 3. Solution Strategy

Keep personal state in Hermes. Route everyday work directly to the responsible organization service and management requests to the shared Management API. Directory distributes membership changes while each service stores and applies its own rules. The 60-second limit for missed removals needs verification (§10).

## 4. System Architecture

**Section 1 confirmed, 17 December 2026.** The [two-tab overview](01-overall-architecture.drawio) and [companion decisions](01-overall-architecture.md) are the baseline for later reviews, not final integrated approval. Reconcile this overview as later sections are confirmed.

### Direct agent access to organization services

**Everyday work and shared records.** Hermes Desktop connects to the Hermes runtime for chat and approvals. The runtime reads and writes private storage, calls the selected model provider and keeps separate organization connections. It sends requests through the A2A relay, which delivers them to another Hermes runtime or an organization agent. [Team-owned organization agents · v2](09-organization-agents-v2.drawio) use one Hermes runtime for team chat, schedules, events and A2A. By default, all owning team members can send private messages or mention the agent in a group. Keep each private and group conversation separate and return results only to an authorized audience in the originating chat. The team retains the automation and records when the builder leaves. Section 3.2 covers the shared runtime internals. Services enforce the owning team’s baseline access as adjusted by its admins, whether running autonomously or handling a request. Personal and organization agents use the same A2A mechanism and rules in both directions. Contact does not transfer resource access. [Ownership and replacement](09-organization-agents.md).

Hermes and the member’s file tool both reach File access, which checks permission on organization files. Hermes reads, creates, assigns and updates tasks through Task coordination. The member’s tracker UI connects directly to the Task tracker backend (Vikunja for the pilot). Task coordination retains an independent record even where it overlaps with the tracker.

[Section 7 confirmed, 17 December 2026](07-task-coordination-v3.drawio) · [Notes](07-task-coordination.md). Task coordination’s Management interface writes project access records to Stored rules. Its Local access check reads them, fetches the roster snapshot immediately on Directory notification and checks the version every 60 seconds, fetching if changed. The adapter translates changes from both routes into Constella’s own record. Task coordination checks rights to read and update that record without consulting the old tracker. The tracker enforces project access and stops sessions on departure. Reliable capture of direct edits and session termination remain unverified.

**Management and permission distribution.** Both applications and agent or direct callers use the Management API. It sends membership and pairing requests to Directory, and rule changes to the owning service’s management interface. In each service that interface writes the stored rules; the local access check reads them and receives Directory notifications. The operator manages the hosting environment, not these rules.

**[Inside one personal agent · confirmed v3](02-personal-agents-v3.drawio).** The Constella plugin runs inside Hermes. Workspace management organizes every private conversation under a workspace, optionally within a project. Hermes stores the messages privately, separate from personal memory. A team workspace does not give teammates access to the conversation. On resume, Hermes uses the session’s own history and workspace, not another open tab. The dispatcher supplies that context, including the applicable organization and team, to the hook and allowed tool. This identifies the request’s origin without granting access or changing a personal session into a team session. Incoming relay requests reach the native listener and its dispatch hook. The agent loop loads collaboration guidance. The tool dispatcher calls the tool hook before invoking an allowed tool. Organization tools make delegated calls to the selected organization. Private conversations, personal files and installed skills remain distinct from native personal memory. The memory writer’s check covers automatic and explicit saves by design; coverage is unverified.

[Section 3.8 v3](08-skill-registry-v3.drawio) · The Agent loop calls the Tool dispatcher, which invokes the selected function within Collective Wisdom tools or Organization skill tools. Publication reads a local source; discovery searches authorized metadata; installation downloads a selected package into that same local library. The loop loads installed skills locally. The **Collective Wisdom Registry** distributes releases to publisher-selected audiences. Only the skill owner can accept or reject a proposed improvement to the original. Collective Wisdom tools recommend proposing improvements to the original. Publishing a derivative as a separate skill is a fork; editing an installed copy privately is not. The registry checks the original owner’s fork setting (allowed by default) in addition to publication and audience permissions. Members choose which versions to install in Hermes’s native skill library.

The **Organization Skill Registry** holds procedures created specifically for the organization, which owns them from the outset. Personal skills and Collective Wisdom releases cannot be converted. By default, any active member can create, publish, edit and use procedures directly. Saves take effect immediately without PRs or approval. The registry retains templates, revisions and named contributions, including flaw reports. Organizations can code narrower restrictions in the Local access check. Hermes fetches the current version on each use and performs the work without installation.

**Overall skill architecture** shows one Hermes agent using two tool groups. Only Collective Wisdom reads and installs packages in the native library. Organization skill tools retrieve the current procedure without installation. Both registries use the Management API and Directory. Each Management interface writes its registry’s Stored rules. Its Local access check reads those rules, fetches the roster on notice and controls access to that registry’s content, revisions and contribution history. Revoking access stops future requests based on that grant, not copies already installed.

## 5. Runtime View

### [Agent-to-agent communication](05-agent-communication-v2.drawio) · Section 5 confirmed 17 December 2026

Verified agent pairing registers the organization relay as a named Hermes peer. Joining updates the Directory, not other members’ peer lists. Leo delegates through Hermes Desktop. His agent sends a permitted reference through Organization tools. The relay uses Directory membership and revocations plus its own contact rules, not file grants. It rejects duplicates and unavailable destinations without queuing message bodies. Mina’s native Hermes gateway calls the local dispatch hook to check origin, identity and her private switch. Hook failure can still allow dispatch.

With collaboration guidance, Mina’s agent can fix a delegated typo while she is away. It asks her privately about uncertainty or consequential changes and can return pending through the gateway and relay. Approval cannot override a prohibition. The tool dispatcher checks each call with the plugin; File access or Task coordination independently verifies current delegated rights before touching shared records. Replies to Leo must respect his access and Mina’s disclosure rules, even in summaries.

**17 December · Relay and sender identity confirmed.** Hermes authenticates Org X’s relay using the token paired with Mina’s installation. The relay authenticates Leo and sets his identity in message metadata. Only that authenticated relay can establish the sender for its organization. Whether Hermes exposes both identities throughout processing remains unverified. Before consulting a secret for an organization request, both Leo and Mina must have access. Direct personal Hermes A2A is unaffected by Constella, including the receiver switch, and confers no organization authority.

### Shared file review between agents

Mina’s agent sends Leo’s agent a reference to the estimate and the decision needed. Leo’s agent opens the file under Leo’s permissions and records the result on the shared task. Mina’s private conversation stays private.

### File access after team removal

[Section 3.6 proposal](06-shared-file-access.drawio) · Direct access, Personal workspace access and Organization project execution converge on the Local access check inside File access. It reads Stored rules and uses Directory membership and revocations. Only authorized operations reach Organization files. Private storage stays on the member side.

Required outcome, not yet verified (see §10): Leo can edit through his team and read through a personal grant. After team removal, the same session may read but not edit, even if the file service missed the change. After organization departure and return, neither old grant applies (AS-13, AS-20, AS-26).

## 6. Deployment View

[Deployment and recovery](10-deployment-and-recovery.drawio) · Tab 1 approved 17 December 2026; Tabs 2–3 pending · [Hosting and recovery notes](10-deployment-and-recovery.md). Hermes Desktop runs on the member’s device. The member chooses one backend location: that device, an independent server or an isolated space on an organization server. Hosting confers no product access to private data. The first tab maps three concurrent members to five physical machines. A’s laptop hosts A’s runtime. B’s independent server hosts B’s. C’s isolated runtime shares the organization server with the services all three use. Losing that server stops C and shared work for everyone, but A and B can continue independent work if their dependencies remain available. The second tab describes outage effects. Relay delivery depends on agent reachability, not on monitoring a member’s laptop or Desktop connection. Routine personal backups are outside the MVP.

### Backup and recovery

**Agreed 17 December 2026 — automated encrypted backups with manual restore.** Organization records and hosted personal agents are kept on independent encrypted storage outside the organization server; no standby server or automatic failover. Tab 3 and the [notes](10-deployment-and-recovery.md) record the policy.

| Data | Back up |
|---|---|
| Directory, memberships and permissions | Yes |
| Organization files and projects | Yes |
| Tasks, assignments and coordination history | Yes |
| Skill registries and contribution history | Yes |
| Organization agents and their schedules | Yes |
| System configuration and deployment settings | Yes |
| Personal agents hosted by the organization | Yes — agreed 17 December 2026 |
| Members’ independently hosted or local agents | No |

| Setting | Suggested starting point |
|---|---|
| Frequency | Every 6 hours |
| Retention | 7 days of six-hourly backups, 30 daily backups, 12 monthly backups |
| Location | Separate storage outside the organization server, with an off-site copy |
| Protection | Encrypted; one copy protected from deletion by the production server |
| Verification | Automatic integrity checks and quarterly restoration exercises |
| Maximum tolerable data loss | 6 hours |
| Target recovery time | 24 hours |

**Restore after permanent server loss.** Prepare a replacement server; install the matching Constella version and dependencies; restore the latest consistent, verified backup; verify memberships, permissions and revocations against changes made since the backup; verify files, tasks, skills and organization agents; reconnect services and agents without duplicate scheduled runs; resume normal operation. Step four is critical: a restore must not reinstate a member removed after the backup was taken. Starting settings stay proposals until Stage 8 confirms schedules and commands; the backup mechanism is a Stage 4 design detail.

## 7. Cross-cutting Concepts

[Modularity and independence · draft dependency table](11-modularity-and-independence.md) identifies which components can change and what each replacement must preserve. The goal is for colleagues to collaborate across different agents using the same tools, skills and collaboration logic wherever possible. Hermes is the pilot; compatibility with other agents remains unverified.

Distinguish the person, current membership, agent connection and resource grant. Changing one does not necessarily change the others. Historical attribution must survive removal.

## 8. Architecture Decisions

**Team-owned agents · 3.9 confirmed 17 December 2026.** The team retains its automation independently of its builder. Chat, standard A2A and automation share one runtime and the same service-enforced team access. Permission to talk to the agent grants neither control of it nor access to its records. Check disclosure against the whole audience of the originating conversation.

**17 December 2026 — Invitation records.** The Management API checks who may issue or accept an invitation. The Directory stores and updates the official invitation alongside membership, so acceptance and membership activation have one owner.

**17 December 2026 — Management API and service ownership.** Both frontends, personal agents and direct clients use one Management API under the user’s authority. Delegation and approval limits still apply. The API authenticates, checks administrative scope and routes requests. Directory handles identities and membership. Each resource service owns its management interface, stored rules and local access checks; ordinary requests do not pass through the Management API.

**17 December 2026 — Roster updates (replaces P6).** Retain PM-agent decisions 0018 and 0020. Directory pushes change notices. Services fetch the shared versioned roster on notice and poll periodically, enforcing rules locally without a Directory call per request. Retry separate connection revocations until acknowledged. Apply pending changes before serving after restart. [Section 4 confirmed](04-permissions-and-privacy.md): check every 60 seconds. After a missed removal notice, end affected access by the next check, within 60 seconds of removal. Suspend membership-dependent access on refresh failure until the roster is current. See §10 for verification.

**P3 · 17 December 2026 — Tracker independence confirmed in Section 3.7.** Supersedes gap-only storage. Hermes projects are personal. Keep tasks and normal history in Vikunja. Constella owns the same essential facts across trackers. Use Vikunja to inform the initial set and revisit it with further integrations. No separate Constella project catalogue or task mirror.

**P4 revised · 17 December 2026 — Two logical registries.** Section 3.8 replaces the original single registry with separate responsibility for personal releases and official procedures. They can share infrastructure. On-demand use requires connectivity. Confirmed and closed on 17 December 2026: 3.8.1 Overall skill architecture, 3.8.2 Collective Wisdom Registry, 3.8.3 Organization Skill Registry.

**M7 · 16 December 2026 — MVP receiver confirmed.** Reuse Hermes’s native A2A listener with Constella plugin hooks only. No separate receiver proxy, second listener or mandatory positive-response change to Hermes. Keep the organization relay. This avoids another running component. Jason accepts that dispatch may continue on hook failure; this does not demonstrate privacy compliance. The integrated architecture remains under review.

**Section 2 · 16 December 2026 — [Personal agent decisions](02-personal-agents.md).** Jason confirmed separate organization connections for one agent, authorized shared-file reads and edits from personal workspaces and the native receiver above. Check automatic and explicit memory writes before saving so company facts stay out of native personal memory without requiring manual review. Coverage of all save paths remains unverified. Jason confirmed the [agent drawing](02-personal-agents.drawio) on 17 December 2026. Hermes calls the plugin’s hooks, loads collaboration guidance and invokes organization tools. Outgoing messaging uses a tool; incoming requests enter the native listener.

**Section 2 · 17 December 2026 — Workspace hierarchy.** A Constella workspace sits above projects. It can group multiple projects without splitting the personal agent or memory. Sessions can also belong directly to the workspace without a project. Each person has a private personal workspace independent of organization membership. Constella automatically creates one organization-wide workspace per organization joined and one team workspace per team joined. On departure, Constella archives the member’s affected team workspace or all their workspaces for that organization. Private conversations remain readable, but work cannot start or continue there. Services independently revoke access based on the ended membership. Renewed membership automatically reactivates the corresponding workspace under current permissions, without restoring old grants.

## 9. Requirements Coverage

The [internal reference](comparison.md) maps the eleven review sections to the requirements, scenarios and historical decisions. It does not establish design coverage or runtime behavior. The examples below illustrate the membership boundary; the integrated review will map confirmed owners and enforcement points.

| Boundary | Requirements | Check |
|---|---|---|
| Connection vs membership | SR-306, SR-312 | AS-7: disable only the old connection; retry until each affected service confirms. |
| Departure vs attribution | SR-308, SR-309, SR-310, SR-404, SR-412, SR-413 | AS-20, AS-26: preserve names, not expired rights; distinguish independent grants. |
| Missed changes | SR-414, NFR-02 | AS-13: check a running service and a restarting one separately. |
| Administration | SR-307, SR-801, SR-802 | AS-29: enforce the same limits through both apps, agents and direct requests. |

## 10. Risks and Open Questions

- **Missed removal (SR-414, AS-13):** [Section 4](04-permissions-and-privacy.md) confirms version checks every 60 seconds and suspension of membership-dependent access if a check or required update fails, until the service confirms its roster is current. After a missed notice, access based on the removed membership must end by the next check and no later than 60 seconds after removal. Verify this deadline with delayed refreshes and open sessions; polling alone does not prove enforcement.
- **Restricted facts:** How will agents preserve restrictions when summarizing or sharing across organizations (O-11)?
- **Release licence:** The repository’s [LICENSE](../../LICENSE) says AGPLv3, conflicting with NFR-06 and AS-24. The approved specification remains the design baseline; the discrepancy is unresolved.
