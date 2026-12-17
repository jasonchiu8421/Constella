# Constella team MVP — Software Requirements Specification

Approved by Jason on 16 December 2026. Published as the current canonical specification in [specs/spec.md](../../specs/spec.md). Sections 3 and 4 contain the agreed requirements. Section 5 illustrates how to verify those requirements through acceptance scenarios. Section 6 lists open decisions and boundaries for later stages.

**17 December 2026 · Revision approved by Jason:** SR-209, SR-210 and AS-40 (session separation and workspace context). Pending publication with the revised specification.

## 1. Scope

The MVP is deployed for Jason's organization and its teams in ordinary project work, though a member's agent may also belong to other organizations (SR-304). Constella is not a new agent, a chat client or an all-in-one workspace. People keep their existing agent, memory and tools; Constella adds organization relationships and shared resources around them.

The MVP covers membership and agent connections, delegated requests, shared files, task coordination, skills, replaceable organization agents, administration and independent operation. Constella's own code is GPLv3-licensed. A meeting helper illustrates how an organization agent can participate; no particular role is mandatory.

### Definitions

- **Organization** — the top-level group of people and their agents, such as a company. A person may belong to several.
- **Team** — a unit within an organization, such as a department or a project team.
- **Project** — a unit of shared work with its own files and tasks.
- **Member** — a person with an identity in the organization.
- **Personal agent** — the AI agent a member already uses, centered on that person and retained across organizations.
- **Organization agent** — an agent the organization operates for an ongoing responsibility, such as the meeting helper.
- **Shared skill** — a reusable method or procedure published to an audience.
- **Operational skill** — an organization-maintained procedure that authorized personal agents retrieve and follow on demand.
- **Grant** — permission given to a team or person for a resource.
- **Everyone** — all active members of the organization.
- **Tracker** — the team’s task and project tool.

[Product brief](../../docs/product.md)

## 2. Overall description

### 2.1 Product perspective

Constella coordinates the agents people already use. It adds membership, shared files, tasks, skills and organization agents around each member's personal agent; it does not replace that agent, its memory or its conversations. One person keeps one continuing agent across organizations.

Access is asymmetric. A member's agent can use the organization resources that member is authorized to use, while organization work cannot reach personal memory, private conversations or personal files.

Teams decide how they work. Constella supplies coordination and protection, not a prescribed workflow.

### 2.2 Actors

- **Member** — works through a personal agent, joins organizations and teams, and uses authorized files, tasks and skills.
- **Team admin** — manages team membership, workspace and temporary grants.
- **Organization administrator** — manages teams, members, permissions and removals.
- **Operator** — runs the deployment. Infrastructure access is distinct from product permissions.
- **Personal agent** — acts for its owner within delegated authority.
- **Organization agent** — performs assigned organizational work within its own limited permissions.

### 2.3 Operating environment

Members use their existing tools and choose where their agent runs. Going offline does not end membership. The organization can operate its services and keep its records on infrastructure it controls.

### 2.4 Constraints

- Coordinate people and agents, protect contributors' rights and protect company data, in that priority order. Instructions cannot authorize disclosure or actions outside the applicable permissions.
- Release Constella's code under GPLv3. GPL, LGPL and permissive dependencies are acceptable. Exclude AGPL and restrictive service licences from mandatory dependencies.
- No required dependence on our hosting, Nous-hosted team services or proprietary SaaS. This does not decide the model provider or require local inference.

### 2.5 Team pilot

The pilot supports existing Hermes agents and Hermes Desktop. Agents read and update the team’s Vikunja projects under the member’s authority. Other teams can use different trackers.

## 3. Functional requirements

### 3.1 Agent handoffs and approvals

Mina asks Leo to review an estimate. Leo needs the shared estimate and the decision to make, not Mina’s private chat. If Leo asks Mina’s agent to fix a typo, it may act within its authority. Changing a delivery commitment needs Mina’s approval.

- **SR-101 Own agent and tools.** People work through their own personal agents and preferred tools. Daily work does not require a separate chat client or a visit to either management application. *(C · collaboration 1)*
- **SR-102 Ask a colleague's agent.** A member's agent can ask another member's agent for help, information or cooperation, within the sender's delegated authority and the organization's contact policy. *(C · collaboration 2)*
- **SR-103 Contact is not access.** Permission to contact a colleague grants no access to records. Every request remains subject to resource permissions and the receiving owner's disclosure and action rules. *(C · collaboration 2)*
- **SR-104 Tasks.** People and agents can create, assign, update and follow up on tasks. Participants can tell what is done, what remains, and which person is responsible for each decision. *(C · collaboration 3)*
- **SR-105 Continue from shared work.** Authorized colleagues can continue from shared deliverables, decisions and context without access to anyone's private conversations. *(C · collaboration 4)*
- **SR-106 Background response.** While a member's agent is online, it can receive and respond to collaboration requests without its owner being present, within delegated authority. *(C · collaboration 5)*
- **SR-107 Change tools.** Teams can use different workflows and replace tools without losing essential shared records. *(C · collaboration 6)*
- **SR-108 Delegated judgment.** Within delegated authority, an agent may make routine, reversible changes that preserve meaning and commitments. It must obtain its owner’s approval before changing commitments, costs, access or responsibilities, or making a hard-to-reverse change. Ask when unsure; refuse prohibited actions even with approval. *(C · collaboration 1.2; O-1)*
- **SR-109 Refusal.** An agent refuses a request that exceeds its owner's authority or the applicable access rules, and explains the boundary without revealing restricted content. *(C · MVP review)*
- **SR-110 Ask when unsure.** When an agent cannot tell whether a change is minor or is otherwise uncertain, it asks its owner rather than acting. *(C · MVP review)*

The A2A plugin must help the receiving agent make this judgment. The examples are not universal thresholds. Teams decide how to follow up on silence or refusal; Constella does not choose a replacement reviewer.

### 3.2 Messaging and disclosure rules

The organization controls who can message whom. Leo may be allowed to ask Mina’s agent about an estimate without being allowed to see the figures. In that case, the agent cannot reveal them even indirectly through a summary.

- **SR-121 Contact policy.** By default, every member may message every other member. This is the recommended setting. The other built-in option limits messaging to members who share a team. *(C · MVP review)*
- **SR-122 General shared files.** General holds files shared with all active organization members. It is not a catch-all for unassigned files. Constella may represent General internally as a team but must not present it to members as one. *(C · MVP review)*
- **SR-123 Exceptions.** An administrator can let a person or team reach beyond the baseline (allow) or block a person from contacting someone (deny). Each exception records a reason and an expiry, and deny wins. *(C · MVP review)*
- **SR-124 Whose contact rule applies.** A rule naming the sender applies regardless of which team they are working in. A rule naming a team applies only when the sender is working on behalf of that team. Membership alone is not enough. *(C · MVP review)*
- **SR-125 Receiver switch.** A member can switch off incoming agent requests privately. The switch belongs to the receiver, is not an organization policy, and is not managed by an administrator. *(C · MVP review)*
- **SR-127 Custom contact policies.** Organizations can adopt communication policies beyond Constella’s built-in choices through a reviewed AI code change, without removing existing choices or weakening restrictions. *(C · MVP review)*
- **SR-128 Rank is not authority.** Neither organization admins nor team admins can override another person’s privacy, disclosure rules or approval requirements. *(C · MVP review)*

- **SR-129 Restrictions travel.** A restriction on information continues to apply through summaries, onward sharing and work with another organization. An agent must not reveal a restricted fact indirectly. *(C · 4.5–4.7)*
- **SR-130 Secret labels.** A person or agent can label a fact secret for everyone else, for other teams, or for a particular person. For a Constella agent request, the receiving agent must not retrieve or consult a secret unless both sender and receiver have access to it. A permitted disclosure still carries the restriction. *(C · MVP review; revision approved by Jason, 2026-12-17)*
- **SR-131 Native Hermes A2A compatibility.** Members can use Constella A2A alongside their existing agent’s native Hermes A2A. Constella must not block, reroute or otherwise change native personal requests or replies in either direction. Personal contact grants no organization authority. *(Approved by Jason, 2026-12-17)*

### 3.3 Personal privacy and ownership

Mina keeps her personal agent, its memory and the skills she develops. Joining another organization does not give it access to her private chats.

- **SR-201 One agent across organizations.** Joining or leaving an organization does not reset or split a person's agent identity or memory. *(C · area 2)*
- **SR-202 Private personal state.** Personal documents, memory and conversations, including work chats, stay private. *(C · area 2)*
- **SR-203 Personal skills.** People keep the skills they develop personally and choose what expertise to share. *(C · area 2)*
- **SR-204 Ownership of personal expertise.** An organization must not take a person’s expertise or claim it as its own. Sharing that expertise for team use does not transfer ownership. *(C · principle 2; Jason’s clarification, 2026-12-16)*
- **SR-205 Personal memory only.** The agent’s native memory remains the authoritative personal memory. It may retain personal information such as preferences, but must not save company information in persistent personal memory. Constella neither replaces native memory nor requires approval for each personal save. *(C · MVP review)*
- **SR-206 Join without import.** Joining preserves the agent's existing understanding of its owner without importing the personal profile into the organization. *(C · MVP review)*
- **SR-207 Remembering is not publishing.** Remembering a preference neither publishes it nor authorizes a company copy of it. *(C · MVP review)*
- **SR-208 Company facts in company records.** Identifiable project, client and company facts are kept in organization files, not in a member's persistent personal memory. *(C · MVP review)*
- **SR-209 Separate sessions by organization.** Work for different organizations uses separate sessions. One organization’s conversation history and working context must not carry over into another’s sessions. The person keeps one agent and one native personal memory. *(Jason · 17 December 2026)*
- **SR-210 Session workspace and team.** Each session retains its workspace and, where applicable, its organization and team, including when resumed. Services that depend on this context must use the requesting session’s context, not another session’s or the member’s other affiliations. Context alone grants no access. *(Jason · 17 December 2026)*

- **SR-211 Personal workspace.** Every person has a private workspace for personal use, independent of organization or team membership. *(Jason · 17 December 2026)*
- **SR-212 Sessions without projects.** People can start and resume sessions directly in any of their workspaces without creating or selecting a project. *(Jason · 17 December 2026)*

- **SR-213 Automatic workspaces.** When a person joins an organization, Constella automatically creates an organization-wide workspace and a separate workspace for each team they belong to. Joining another team automatically adds its workspace. Rejoining an organization or team automatically reactivates its existing workspace rather than creating a duplicate. Only current permissions apply. *(Jason · 17 December 2026)*

- **SR-214 Archive workspaces on departure.** When team membership ends, archive that team’s workspace for the departing person. When organization membership ends, archive all their workspaces for that organization. The person can still read their private conversations but cannot start or continue work in an archived workspace. Services must reject access based on the ended membership. *(Jason · 17 December 2026)*

### 3.4 Membership and agent connections

Membership belongs to the person. Mina can replace her agent without leaving the organization, or leave and keep the agent. Where it runs is a separate choice.

```text
Mina ── controls ──► Her personal agent ── runs on ──► Her computer or a server
  │
  └── belongs to ──► Organizations and teams
                       └── membership can grant access to shared resources
```

- **SR-301 Invitation.** A person joins through an authorized organization invitation. *(C · 3.1)*
- **SR-302 Connect in place.** A member connects their existing agent where it runs, without exposing private information. *(C · 3.2)*
- **SR-303 Recommended hosting.** For the MVP, if a member’s Hermes backend is not already running on a server, Constella strongly recommends moving it to the team’s always-on server. This lets the agent respond to authorized requests around the clock, even when the member’s computer is off. The member decides where the backend runs. Neither moving nor continuous availability is a condition of membership. *(C · 3.2; Jason, 2026-12-16)*

- **SR-304 Several memberships.** A person can belong to several organizations and teams at once. *(C · 3.3)*
- **SR-305 Services independent of joining.** A member can easily connect authorized organization services and AI models independently of joining or moving the agent. *(C · 3.4)*
- **SR-306 Disconnect or replace.** A member can disconnect or replace an agent without changing membership. Revoking the old connection preserves the member’s messaging rights and does not disable a replacement. Replacement is an exception, not the recommended path, because memory and personal skills may not transfer. *(C · 3.5; MVP review)*
- **SR-307 Administration.** Team admins manage only their own teams. Organization admins manage the entire organization, including teams, members, permissions, removals and organization-wide policies. *(C · 3.6; O-4)*
- **SR-308 Leaving.** Leaving a team or organization ends the access granted by that membership. *(C · 3.7)*
- **SR-309 Attribution.** Past decisions, contributions and task ownership remain attributed to the person, by name, after they leave. *(C · 3.8)*
- **SR-310 Rejoining.** A returning member keeps the same identity but does not automatically regain previous permissions. *(C · 3.9)*

#### Changing hosts and protecting hosted data

- **SR-312 Confirm revocation.** When a member revokes an agent’s access, each affected service must confirm that it has disabled the agent’s connection. Constella keeps notifying any service that has not yet confirmed. *(C · MVP review)*
- **SR-313 Changing an agent’s hosting location.** Moving the same agent to another device or server preserves its memory, conversations and skills, renews its organization service credentials and transfers scheduled work without duplicate runs. *(C · MVP review)*
- **SR-314 Reversible move.** A failed move can be rolled back. The original installation remains available until the move is verified. *(C · MVP review)*
- **SR-315 Hosted agent isolation.** The team must isolate each hosted agent’s running processes and private data from the rest of the server. Other members, agents and unrelated services must not be able to read or change its private state or control it. The agent may access only the server resources and services it is authorized to use. *(C · Jason, 2026-12-16)*
- **SR-316 Hosting privacy notice.** The service agreement must prohibit server administrators from inspecting private agent memory or logs. Before members decide whether to move, explain the contractual protection first, then the technical limits, model provider policies and local option. *(C · MVP review)*

Example notice:

> Your privacy is protected by our service agreement. Server administrators are expressly prohibited from inspecting your agent’s private memory or logs. While such access remains technically possible, it is not permitted and any violation would constitute a breach of contract and could result in legal consequences. Model providers may also retain prompts under their own privacy policies. You always have the option to keep your agent on your own device.

- **SR-317 Personal files after a move.** Personal projects already on the member's device stay there unless deliberately moved. New personal work on a hosted agent gets a private space; organization projects stay in organization storage. *(C · MVP review)*
- **SR-318 Hosted data encryption.** Stored agent data and backups are encrypted. Hosted agents must also meet SR-315. *(C · MVP review)*

### 3.5 Shared file permissions

The organization stores shared work. Temporary permission to read an estimate does not let Leo edit it. Even when Mina can read a restricted estimate for work, her agent must refuse to save it to her personal computer.

- **SR-401 Custody.** Work products and confidential records are kept in organization-controlled storage. *(C · 4.1)*
- **SR-402 Grants.** Access can be granted to a team or a person, including temporarily. An expired grant no longer authorizes access. *(C · 4.2–4.3)*
- **SR-403 Owners' limits.** An agent cannot exceed its owner's permissions. *(C · 4.4)*
- **SR-404 Departure ends access.** Leaving ends access granted by membership, including existing sessions. *(C · 4.8)*
- **SR-405 No personal copies.** Permission to use sensitive information does not authorize a personal copy. An agent must refuse to save restricted material to a member's personal computer. A skill can guide this behaviour but cannot prevent manual copying; stronger controls are deferred. *(C · area 4, MVP note)*
- **SR-407 Direct access.** Members can directly access server-hosted files they are authorized to use. *(C · MVP review)*
- **SR-408 Verified delegation.** An agent acts on files under verified delegation from its owner, not on a claimed identity alone. *(C · MVP review)*
- **SR-409 Workspace administration.** A team can have multiple team admins who manage its project workspace, membership and temporary grants. *(C · MVP review)*
- **SR-410 Team files in personal workspaces.** By default, members can ask their agent to search, read and edit team files from a personal workspace without switching projects, subject to existing permissions. Changes are saved in organization storage. Individual members and organization admins can enable read-only access from personal workspaces only through the command-line interface (CLI), either directly or by asking an agent to use it. Neither application displays this setting. *(C · MVP review; O-6)*
- **SR-411 Asymmetric access.** Organization work cannot reach a member's private files or another team's resources by default. *(C · MVP review)*
- **SR-412 Grant survival.** Ending team membership ends team-held access but does not cancel an independent personal grant. Leaving the organization removes personal grants as well; rejoining restores neither. *(C · MVP review)*
- **SR-413 Grant scope.** A grant applies to the folder where it was made and to that folder's descendants; overlapping grants resolve to the highest level. *(C · MVP review)*
- **SR-414 Access after membership changes.** File, task and skill services must enforce team and organization removals when notified. If a service misses the notice, access based on that membership must end by the next roster check and no later than 60 seconds after removal, including in existing sessions. If a check or required update fails, suspend membership-dependent access until the roster is confirmed current. *(C · MVP review; Stage 3.4 revision)*
- **SR-415 Team baseline.** Ordinary members share the same baseline access to their team's files, projects and tasks. Additional access comes from grants, not rank. *(C · MVP review)*

### 3.6 Shared skills and team procedures

Mina can choose whether to install a colleague’s improvement to a shared skill. Her agent can also use the team’s current quotation procedure without installing a copy.

- **SR-406 Continuity.** When someone leaves, authorized colleagues can still run the organization's workflows with the essential skills and templates developed for them, including templates embedded in skills. This does not require access to the former member's private agent or personal library. *(C · 4.9)*
- **SR-501 Voluntary sharing.** An individual chooses whether to publish a personal skill for others or install a copy in their own agent. *(C · 5.1)*
- **SR-502 Operational skills on demand.** The organization maintains operational skills centrally. An authorized personal agent can retrieve the current procedure on demand and perform the work without installing a personal copy. *(C · 5.2)*
- **SR-503 Collective improvement.** Multiple people can improve shared and operational skills together. *(C · 5.4)*
- **SR-504 Contribution history.** The record preserves who contributed what as a skill evolves, including contributions that did not edit it, such as identifying a flaw. *(C · 5.5)*
- **SR-505 Operational continuity.** Operational skills remain available to authorized colleagues after their creators leave. *(C · 5.6)*

Preserve revision history and allow additional types of contribution. Attribution alone does not determine ownership, rewards or rights after departure.

- **SR-506 Starter skills.** A team can start with a common set of skills without anyone publishing a personal skill. The set is not mandatory for members. *(C · 5.8)*
- **SR-507 Publish, update, discover, install.** People can publish, update, discover and install selected skills. The publishing flow lets the publisher generalize a skill to remove private details before release. *(C · MVP review)*
- **SR-508 Audience.** A publisher chooses all active members, named teams or named people. A later joiner to a named team gains access to that team's releases. A release keeps its chosen audience independently of the publisher's later work context or later policy changes. *(C · MVP review)*
- **SR-509 Default and ceiling.** Administrators set the default audience used when none is chosen (initially Everyone) and the widest audience allowed without approval. Omitting the audience uses the default without an extra prompt but does not skip the publishing checks. The ceiling applies to the chosen scope, not to the number of named recipients. *(C · MVP review)*
- **SR-510 Two checks.** Publishing checks permission to publish and permission for the chosen audience separately. Team or person exceptions can narrow or extend the allowed audience; a team exception applies only in that work context. Only a person can be blocked. *(C · MVP review)*
- **SR-511 Failure and approval.** If either check fails, nothing is saved. If only the audience is too broad, the publisher may request separate approval and retry the same publish after approval. Approval for a wider audience does not remove a personal block, and a publishing block does not bar discovery or installation. *(C · MVP review)*
- **SR-512 Confidentiality.** Publishing or installing a skill grants no access to confidential records. *(C · 4.2, 4.5)*

### 3.7 Organization agents

A personal agent can ask an organization’s agent for help. For example, a meeting helper can return decisions from an authorized transcript. It cannot bypass a required human approval.

- **SR-601 Ownership and access.** An organization agent belongs to a team and inherits its baseline access. The owning team’s admins can configure, restrict or revoke its access within their administrative authority. It can run autonomously without an employee’s personal agent staying online. *(C · 6.1 · approved 17 December 2026)*
- **SR-602 Requests.** Personal and organization agents follow the same A2A rules in both directions (§§3.1–3.2). Personal agents can request work from an organization agent and receive authorized results. A request grants no access to the agent’s resources. The agent must respect invocation permissions, disclosure restrictions and required human approvals. *(C · 6.2 · approved 17 December 2026)*
- **SR-603 Replaceable modules.** An organization can connect, customize and replace its own agent modules without changing how colleagues and their personal agents collaborate. Constella does not prescribe the roles. *(C · 6.5)*
- **SR-604 MVP demonstration.** For the meeting-helper example, an authorized transcript yields a summary separating decisions, proposals and follow-up items. An unauthorized colleague receives no restricted details. This example tests integration, not delivery of a bundled agent. *(C · 6.3 example)*
- **SR-605 Replacement is transparent.** Replacing the meeting helper does not require employees to change their personal agents. *(C · 6 example)*

A file curator is not required for the MVP.
The meeting helper demonstrates the integration. No organization is required to adopt it.

### 3.8 Task assignments and history

Task creation, assignment, updates and follow-up are required regardless of tool (SR-104). If Leo leaves, the team still needs to know what he was responsible for, even if the task is no longer assigned to him.

- **SR-701 Tracker read and write.** For the team pilot, agents can read and write the team's Vikunja projects under each person's own identity and authority. *(C · MVP review)*
- **SR-702 One structure.** Organization teams and projects match between the tracker, the files and the organization record. The tracker does not maintain an independent team or project structure. *(C · MVP review)*

- **SR-703 Coordination facts.** Constella preserves essential coordination facts that the tracker cannot show, independently of the tracker. *(C · collaboration 6; R-04)*
- **SR-704 No universal tracker.** Other teams are not required to use Vikunja, a common field set or a prescribed workflow. *(C · MVP review)*
- **SR-705 Tracker project access.** Tracker project access can be granted directly to individuals or teams, including temporarily. *(C · MVP review)*
- **SR-706 Project continuity.** Organization projects remain accessible and manageable by authorized members even after their creator leaves the organization. *(C · MVP review)*
- **SR-707 Departure from the tracker.** Before memberships are removed, the departing person's tracker sign-in is disabled and existing sessions stop. The account is disabled, not deleted; comments and creator names keep their attribution. *(C · MVP review)*
- **SR-708 Assignment history.** If the tracker deletes task assignments when project access ends, Constella still lets a colleague recover who was responsible for past work. *(C · 3.8; 0008)*

### 3.9 Member and admin applications

- **SR-801 Separate member and admin applications.** Constella provides two distinct applications, not a single dashboard. Both respect the user’s assigned permissions. *(C · MVP review)*
  - **Member application:** Individuals manage their memberships, connected agents and devices across organizations.
  - **Admin application:** Administrators manage organizations, teams, members, permissions and organization-wide policies.
- **SR-802 Administrative permission enforcement.** Constella must enforce administrative permissions regardless of how an action is requested, whether through the member application, admin application, an AI agent or a direct API request. Unauthorized actions must be rejected. *(C · MVP review)*

## 4. Non-functional requirements

### 4.1 Availability and recovery

- **NFR-01 Offline is normal.** An agent may be offline. Membership, identity, attribution and access remain. No continuous availability, mirroring, replication or failover is required. *(C · 3.2; deferred note)*
- **NFR-02 Restart consistency.** A service that restarts applies pending membership and revocation changes before accepting requests. *(C · MVP review)*
- **NFR-03 Recoverable move.** A failed agent move leaves the original installation usable and can be rolled back. *(C · MVP review)*

### 4.2 Portability and licensing

- **NFR-04 Self-hosting.** An organization can run all Constella services and keep its data on infrastructure it controls. *(C · 7.2)*
- **NFR-05 No mandatory hosted service.** Neither our hosting, Nous-hosted team services nor proprietary SaaS is required. *(C · 7.3)*
- **NFR-06 Licensing.** Constella's own code is GPLv3. GPL, LGPL and permissive licences are acceptable dependencies; AGPL and restrictive service licences are excluded from mandatory dependencies. *(C · 7.1, 7.3; Jason's decision, 2026-12-16)*
- **NFR-07 Installable by another organization.** Another organization can follow the supplied instructions to install, configure and run Constella without undocumented setup steps. *(C · 7.5)*

### 4.3 Extensibility and maintenance

- **NFR-08 Add and replace.** Teams can add or replace tools, skills and integrations without rebuilding core coordination. After a change, members can still hand off tasks and use existing grants without recreating their memberships. *(C · 7.4)*
- **NFR-09 Safe customization.** Teams can customize Constella with AI coding assistants while preserving privacy, access controls and data integrity. *(C · 7.6)*
- **NFR-10 Separable modules.** Organization-agent modules and Hermes-specific additions are separable from coordination. Adding a tool does not require changing every agent integration. *(C · MVP review)*
- **NFR-11 Checked compatibility.** Compatibility with upstream Hermes upgrades is checked rather than assumed. *(C · MVP review)*

### 4.4 Usability and compatibility

- **NFR-12 Existing work surface.** For the team pilot, members continue using Hermes Desktop without installing a replacement chat client. *(C · MVP review)*

- **NFR-13 Easy joining and leaving.** Aim for one click to accept an invitation and join, or to leave through the member application. Joining requires minimal setup and no rebuilding of the personal agent. Connecting organization services and models is separate from joining. *(C · 3.1–3.4; MVP review)*
- **NFR-14 Hermes first.** The team pilot supports existing Hermes agents. Support for additional runtimes is a longer-term aim. *(C · MVP review)*

## 5. Acceptance scenarios

**Reviewed against the revised requirements, not yet tested.** These examples describe observable results, not mandatory workflows. Where a permission changes the outcome, compare an allowed request with a denied one. Verify that refusals leave protected data unchanged and undisclosed. Section 6 identifies decisions these examples do not settle.

### Collaboration and communication

- **AS-1 Handoff.** Mina delegates a review request to her agent. It contacts Leo’s agent within that authority, but cannot send a request outside it. Leo continues from the shared estimate and records his decision without seeing Mina’s private chat. *(SR-102, SR-104, SR-105)*
- **AS-2 Contact without access.** Leo may message Mina but has no grant on the estimate. Asking Mina's agent for restricted figures returns no figures and no indirect clue. For a figure marked secret, verify that Mina’s agent never loads or looks up the figure when only Mina has access. Repeat with only Leo authorized. With both authorized, the agent may consult it subject to other applicable rules. *(SR-103, SR-129, SR-130)*
- **AS-3 Delegated judgment.** With Mina away, check that the A2A plugin helps her online agent distinguish an authorized typo fix from a new delivery commitment. It can fix the typo but waits for approval on the commitment. Repeat with a cost change, an access grant, reassignment and a hard-to-reverse edit. It asks before acting on an ambiguous change. Neither a team nor an organization admin can bypass approval or demand private details. Even with Mina’s approval, the agent refuses an edit beyond her rights and explains why without disclosing protected content. *(SR-108, SR-109, SR-110, SR-128)*
- **AS-16 Contact rules.** Mia belongs to Marketing and Sales; Leo shares neither team. The recommended default permits contact. The shared-team policy blocks it but allows contact with a teammate. An admin’s Marketing exception works only for Marketing work, not Sales. A personal exception works in both. Verify each reason and expiry, loss of the exception on expiry and precedence of personal denies. With contact otherwise permitted, Leo privately switches off incoming Constella requests. They stop; an admin cannot change his switch. Leo switches reception back on and Constella requests resume. *(SR-121, SR-123, SR-124, SR-125)*
- **AS-39 Native A2A alongside Constella.** Before joining, Leo’s agent sends and receives direct personal Hermes A2A requests and replies. Repeat while the same agent handles Constella requests, then with Constella reception off. Personal exchanges continue unchanged in both cases, without going through Constella or granting access to organization records. *(SR-131)*
- **AS-35 Custom policy and secrets.** After a reviewed AI code change, try a third contact policy. Both built-in choices still work and blocks remain effective. Mina labels a fact off-limits to other teams. Leo may receive it within her team, but his agent cannot reveal it in a summary to another team or organization. Repeat with an agent applying a restriction for a named person. For an owner-only fact, nobody else receives it in the first place. *(SR-127, SR-129, SR-130)*

### Membership, hosting and privacy

- **AS-17 Joining in place.** An administrator creates a team and invites Mina. She joins with her existing agent, without moving, rebuilding or exposing it. She later connects an authorized service and model without rejoining. She can disconnect or replace the agent without losing membership. *(SR-301, SR-302, SR-303, SR-305, SR-306, SR-307, NFR-13)*
- **AS-38 Membership effort.** Count the actions to join from an invitation and to leave from the member app. Compare each with the one-click goal. Neither rebuilding the agent nor configuring models is a prerequisite for joining. *(SR-301, SR-305, NFR-13)*
- **AS-7 Agent replacement.** Mina connects a replacement and revokes her old connection. She can still message through the replacement. One service misses the first notice; Constella retries until all services confirm the old connection is disabled. *(SR-306, SR-312)*
- **AS-18 Availability.** Mina runs Hermes locally. She sees the team-server recommendation and can decline without affecting membership. If she accepts, her hosted agent answers a permitted request while her laptop is off. Leo’s backend already runs on another server; he can keep it there. When either agent is offline no reply is required; identity, membership and permissions are unchanged. *(SR-106, SR-303, NFR-01)*
- **AS-31 Hosting safeguards.** Verify that the service agreement itself prohibits server administrators from inspecting private agent memory or logs. Before deciding whether to move, Mina sees that protection first, including the possible legal consequences of a breach. The notice then explains that inspection may still be technically possible, model providers may log prompts, and she can keep her agent local. Existing personal projects stay local unless deliberately moved. New hosted personal work stays private. Stored data and backups are encrypted. *(SR-316, SR-317, SR-318)*
- **AS-8 Change hosting location.** Mina moves the same agent to another server. Its memory, conversations and skills remain usable, renewed credentials work and a scheduled job runs once. The original installation stays available until verification. Repeat with a failed move and roll back to the original. *(SR-313, SR-314, NFR-03)*
- **AS-12 Hosted isolation.** Leo, his agent and an unrelated service on the same server cannot read or change Mina’s private files, conversations, memory or credentials, or control her agent. Mina’s agent can read an authorized team file but cannot access Leo’s workspace or control unrelated server processes. *(SR-315)*
- **AS-14 Second organization.** Mina joins a second organization. Her agent keeps its memory and private chats; the new organization sees neither, and her attribution in the first organization remains. *(SR-201, SR-202, SR-304, SR-309)*
- **AS-40 Separate work sessions.** Mina opens a Sales workspace in each of two organizations using the same agent. She alternates between sessions and resumes the first. Each session keeps its own conversation and workspace. Task updates reach only the intended organization and team. A team-only messaging exception applies only in the matching session, not in the other organization or in a session with no team. *(SR-209, SR-210, SR-124)*
- **AS-30 Personal memory.** Mina joins two teams using her existing agent in Hermes Desktop, without installing another client. Native memory retains her writing preference without separate approval or a replacement store. Neither joining nor saving the preference shares her profile or authorizes a company copy. After preparing a quote, check that client, project and company facts are in organization records, not persistent personal memory. Her work chat stays private. *(SR-205, SR-206, SR-207, SR-208, NFR-12, NFR-14)*

- **AS-41 Sessions without projects.** Before joining an organization, Mina starts a private session in her personal workspace. She joins an organization as a Sales member. The organization-wide and Sales workspaces appear automatically. Joining Marketing later adds its workspace. She starts a Sales discussion without selecting a project and resumes both sessions in their original workspaces. Leaving the organization does not affect her personal workspace or conversation. *(SR-210, SR-211, SR-212, SR-213)*

- **AS-42 Archived workspaces.** Mina leaves Sales. She can read her old Sales chats but cannot continue them or start a new one there. Marketing stays active. A Sales-only file is denied; an independently granted file remains readable from an active workspace. When she leaves the organization, its remaining workspaces are archived and the individual grant ends. Her private chats remain readable and her personal workspace stays active. Rejoining the organization alone reactivates only its organization-wide workspace. When Mina rejoins Sales, her original Sales workspace becomes active again without a duplicate. The former individual grant remains revoked. *(SR-214, SR-412, SR-211, SR-213, SR-310)*

### Files, administration and departure

- **AS-32 General.** Members from unrelated teams can both open a shared handbook in General. Neither sees General listed as a team. An unassigned private draft does not appear there. *(SR-122)*
- **AS-33 Personal workspace edits.** From a personal project, Mina asks for a permitted edit. The shared original changes in organization storage, without a personal copy. Neither app offers a read-only toggle. Repeat with Mina enabling the restriction directly through the CLI, then separately with an organization admin asking an agent to use the CLI. Searches and reads still work but the edit fails. Organization work cannot access private files or another team’s resources by default. *(SR-401, SR-405, SR-410, SR-411)*
- **AS-34 Team administration.** Two team admins can each manage membership and temporary grants. Two ordinary members start with equal access. Leo opens an authorized file directly. His agent can do the same with verified delegation but fails if it only names him. An admin title alone gives no extra file access. *(SR-407, SR-408, SR-409, SR-415)*
- **AS-19 Temporary grant.** An administrator grants Leo temporary read access to an organization-held estimate. His agent can read but not change it. After expiry, with no other grant, neither can read it. Repeat with a temporary team grant. *(SR-401, SR-402, SR-403)*
- **AS-26 Overlapping grants.** Leo has a personal read grant on a folder and team write access on its parent. He can edit until he leaves the team, then only read. Leaving the organization and returning restores neither grant. *(SR-412, SR-413)*
- **AS-15 Personal copy.** Mina's agent may show her a restricted estimate in authorized organization work, but refuses to save it to her personal computer and explains the boundary. Manual copying is not prevented. *(SR-405)*
- **AS-20 Removal and return.** Remove Leo while a session is open. The same session cannot read membership-protected records. He rejoins with the same identity and earlier attribution but cannot read them without a new grant. *(SR-308, SR-309, SR-310, SR-404)*
- **AS-13 Restart after removal.** Remove a team member just after a running file, task or skill service checks the roster. Drop the notice. Without restarting, verify that team-based access ends by the next check and within 60 seconds of removal, including in open sessions. Repeat for organization removal. Repeat with a failed refresh: membership-dependent access must stop on failure and remain suspended until the roster is current. Separately, while services are offline, remove one member and revoke a different member’s old agent. On restart, each service applies both changes before serving requests. The removed member and old agent lose access; the second member’s replacement still works. *(SR-404, SR-414, NFR-02)*
- **AS-29 Administration.** Mina manages her memberships, agents and devices in the member app. In the separate admin app, a team admin manages their team but cannot change another team or organization-wide policies. An organization admin can manage both teams and the policies. Mina lacks permission to grant herself admin rights. Neither app, her agent nor a direct API request can do so. *(SR-801, SR-802)*

### Skills and organization agents

- **AS-22 Shared learning.** A team starts with common skills. Mina keeps a private method unpublished; no company copy appears. She shares another method for team use. The team can use it, but the organization cannot claim ownership of Mina’s expertise on that basis. Leo reports a flaw, Kim fixes it, and Mina chooses whether to install the revision. Later revisions retain all three contributions. Sharing and installation confer no access to the restricted source estimate. *(SR-203, SR-204, SR-501, SR-503, SR-504, SR-506, SR-512)*
- **AS-5 Skill audience.** A skill is published to a named team. A later joiner sees it; a member of another team does not. An omitted audience uses the configured default (initially Everyone) without another prompt. Check the ceiling by audience type, not recipient count. If the default exceeds the publisher's ceiling, nothing is saved and an approval request is offered. *(SR-508, SR-509, SR-511)*
- **AS-28 Publication block.** With only the audience check failing, Mina requests approval and successfully retries the same release after approval. Repeat with a personal publishing block: no release is saved even with audience approval. A team cannot be blocked as a publisher. Mina can still discover and install an authorized release. *(SR-510, SR-511)*
- **AS-36 Skill publication.** Mina removes private details and publishes to Leo by name. Leo can discover and install the skill and its update; an unnamed colleague cannot. An exception extending the audience for Marketing works there but not in Sales. A personal exception can narrow the permitted audience. Repeat with the scopes reversed. Later policy or context changes leave the published audience intact. *(SR-507, SR-508, SR-510)*
- **AS-11 Operational skill.** A personal agent retrieves the current quotation procedure on demand, performs the work without installing a copy, and uses the revised version after two colleagues update it together. *(SR-502, SR-503)*
- **AS-10 Meeting helper.** Mina's agent sends an authorized transcript. The helper returns decisions, follow-up items, and marks proposals as proposals. Asked by an unauthorized colleague, it reveals no restricted detail. Replacing it requires no change to anyone's personal agent. *(SR-604, SR-605)*
- **AS-23 Organization authority.** With the creator's personal agent offline, another authorized agent requests work from the organization agent. It returns the permitted result, cannot access unrelated restricted files and does not perform a separate action requiring human approval. *(SR-601, SR-602)*

### Projects and continuity

- **AS-6 Pilot tracker.** Mina’s agent reads and updates the matching Vikunja project under her identity. Compare team and project names with the organization record and file workspace. A nonmember without access cannot update it. When Leo leaves the organization, sign-in and active sessions stop before membership removal. His disabled account, comments and past responsibilities remain attributable. *(SR-701, SR-702, SR-707, SR-708)*
- **AS-27 Project access and continuity.** Leo belongs to no project team. A direct temporary grant lets him open the tracker project without creating a team. After expiry, with no other grant, he cannot open it. Repeat with a temporary grant to his team and verify access during and after the grant. When the creator leaves, an authorized colleague can still open and manage the project. *(SR-705, SR-706)*
- **AS-21 Task history.** Mina creates a task through her existing agent without opening a dashboard, assigns it to Leo and follows up. Leo updates progress. The tracker omits a decision, but Constella preserves it. After changing tools and removing Leo, authorized colleagues can identify his earlier responsibility, the decision, completed work and remaining actions even if no live assignment survives. *(SR-101, SR-104, SR-107, SR-309, SR-703, SR-708)*
- **AS-4 Departure continuity.** The estimator leaves. A colleague prepares the next estimate with the team's review skill and its embedded template. The former member cannot access the restricted file, and the earlier decision still shows her name. She keeps her own agent and personal skills. *(SR-201, SR-203, SR-308, SR-309, SR-406, SR-505)*

### Independent operation and compatibility

- **AS-9 Self-hosting.** Another organization follows only the supplied instructions to install and configure Constella on its own server, keeps its data there, connects its own organization agent instead of the meeting helper, and requires no external hosted service. *(NFR-04, NFR-05, NFR-07, SR-603, SR-605)*
- **AS-24 Licensing.** Check the release licence and mandatory dependencies. Constella's code must be GPLv3; a required AGPL or restrictive-service dependency fails. GPL, LGPL and permissive dependencies pass. *(NFR-06)*
- **AS-25 Customization.** A team uses its coding assistant to replace an integration and update a skill. Repeat the handoff and denied-access checks with existing memberships. Existing records, permissions and private conversations remain intact. Rebuilding core coordination to make the change fails the check. *(NFR-08, NFR-09)*
- **AS-37 Changing tools.** A second team uses a different tracker and workflow. Add an integration without changing every agent integration. Remove Hermes-specific additions and the optional organization module without rebuilding coordination. Check compatibility before claiming support for an upgraded Hermes version. *(SR-704, NFR-08, NFR-10, NFR-11)*

## 6. Open decisions

### Proposed team-owned workflows

17 December 2026 · [Stage 3.9 design](../03-high-level-design/09-organization-agents.md). SR-601 and SR-602 approved pending publication. Scenario changes below remain proposals.

- **Extend AS-23.** Retain the offline-creator and approval checks. Allow a registration request and an internal duplicate check under team access, but deny disclosure of the applicant list. Revoke the agent’s access and repeat: the internal check must now fail.
- **Proposed AS-43 — Registration.** After the builder leaves, a valid submission triggers registration and confirmation without a requester. Reject an embedded instruction to export the list. Another team’s admin cannot change this workflow. The owning team revokes it; a queued submission can no longer write. This tests the capability, not a bundled registration product.


### Product choices still open

- **O-2 · Operational skills.** No additional workspace restriction on an authorized agent using a procedure. Resource permissions still apply. Whether a team can require a procedure for particular work is a separate question (5.3).

### Resolved for this MVP

- **O-1, O-4, O-6.** See SR-108 for delegated judgment, SR-307 for admin authority and SR-410 for CLI-only activation of read-only access.
- **O-5 · Scheduled work.** Defer reporting scheduled progress, results and help requests in the originating chat (R-21, PF-005). This does not change background responses or schedule migration.
- **O-9 · Licensing.** Constella's own code is GPLv3. GPL, LGPL and permissive dependencies are acceptable; AGPL and restrictive service licences are excluded from mandatory dependencies (NFR-06; Jason's decision, 2026-12-16).
- **O-10 · Personal recovery.** Routine personal agent backups are outside the MVP. Rollback after a failed move and encryption of existing hosted backups remain required (SR-314, SR-318).

### Boundaries and later work

- **O-3 · Confidentiality.** Constella cannot erase knowledge or recall deliberate personal copies. Intentional misuse is a matter for the applicable NDA, not an MVP enforcement feature. Agent refusal, personal memory restrictions and revocation still apply.
- **O-7 · Operations.** Supported servers, upgrades, service recovery, audit and retention policies and any migration limitations remain unspecified. The installation, migration and rollback requirements still apply.
- **O-8 · Performance.** Prioritize usable team workflows. Defer numerical targets for scale, response time and cost.
- **O-11 · Restricted information.** Preserving restrictions through summaries and onward sharing is required (SR-129–130). How agents recognize and track restricted facts belongs to design and implementation.

## 7. Scope boundaries pending review

The remaining unmarked proposals in the [review record](mvp-review.md) are not approved requirements or exclusions. A verified pre-move backup is not a requirement of AS-8.

## Appendix A. Traceability

| Confirmed source | Requirements |
|---|---|
| collaboration 1–6 (review 1.1–1.6), including delegated judgment in 1.2 | SR-101–108 |
| area 2 | SR-201–204 |
| 3.1–3.9 | SR-301–310, NFR-01, NFR-13 |
| Hosting clarification, 16 December 2026 | SR-303, SR-315 |
| 4.1 | SR-401 |
| 4.2–4.4, 4.8 | SR-402–404 |
| 4.5–4.7 | SR-129 |
| Area 4, MVP note | SR-405 |
| 4.9 | SR-406 |
| 4.2, 4.5 | SR-512 |
| 5.1, 5.2, 5.4–5.6, 5.8 | SR-501–506 |
| 6.1, 6.2, 6.5 | SR-601–603, 605 |
| 6.3 example | SR-604 |
| 6.4 (not required) | SR-604 scope note |
| 7.1, 7.3 | NFR-06 |
| 7.2 | NFR-04 |
| 7.3 | NFR-05 |
| 7.4 | NFR-08 |
| 7.5 | NFR-07 |
| 7.6 | NFR-09 |

Sources: Stage 2 decisions of 15 December 2026 and the product brief. Historical context in `../PM-agent/`: R-22, R-24, R-25 (personal ownership), `docs/decisions/0004-team-communication-and-information-boundaries.md:16–20` (judgment), `docs/product-vision-and-milestone-boundaries.md:37–45` and `specs/requirements.md:83–85` (starter skills and organization agents).

The [16 December MVP review](mvp-review.md) records the source for each additional or revised requirement. Its corrections take precedence over historical proposals.
