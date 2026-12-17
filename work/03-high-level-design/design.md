# Constella · Proposed architecture

Each person keeps one agent across workplaces. The organization runs the services that connect agents and hold shared work. When someone leaves, the services cut off that person’s access while keeping their name on past work.

## A. System foundations

### 1. Overall architecture

**1.1 Existing · Everyday work**

Members use Hermes Desktop, their file tools and the task board. Their agents contact the organization’s messaging, file, task and skill services directly. Neither management application sits between the agent and those services.

**1.2 Existing · A handoff**

Mina’s agent asks Leo’s agent to review an estimate. The message identifies the shared file and the decision needed. Leo’s agent opens the file with Leo’s permissions and records the result with the task. The team can follow the decision without seeing Mina’s conversation.

### 2. Personal agents

**2.1 Existing · One agent, separate connections**

Hermes keeps the person’s profile, skills, conversations and native memory. Each organization has its own connection and credentials. An organization session loads only that organization’s tools and authority. Leaving removes its connection without resetting the agent or disconnecting other workplaces.

**2.2 Existing · Private learning**

The agent remembers personal preferences automatically. It looks up identifiable company facts in authorized organization files instead of saving them in personal memory. Neither joining nor remembering publishes anything. The person keeps their expertise and decides what to share.

**2.3 New · A check before memory saves**

Have the personal agent check both automatic and deliberate saves before they reach native memory. Skip uncertain company material rather than asking the member to review every save. A reusable preference can still be saved separately.

Why: PM-agent protects incoming requests, but a private conversation with the owner can also trigger an automatic save. Coverage of all Hermes save paths remains unverified.

### 3. Organization management

**3.1 Modified · Member and admin applications**

Members manage invitations, memberships, agents and devices across organizations in the member app. The admin app manages teams and policies. Both use the existing management functions for sign-in and permission checks. Several admins can manage one team; only organization admins manage the whole organization.

Why: The approved design replaces two areas of one dashboard with two applications. Neither app, an agent nor a direct request can bypass the server’s checks.

**3.2 Existing · Joining and pairing**

Management checks the invitation and records membership in the Directory. It verifies the intended installation separately before delivering service credentials. Joining and leaving aim for one click. Connecting services or models, or moving an agent, is independent of joining.

**3.3 Existing · Disconnecting an agent**

The Directory links each connection to its member. When Mina replaces her agent, it retries notices until each affected service confirms that the old connection is disabled. Delayed notices name only that connection. Mina keeps her membership and messaging rights; a replacement may not inherit her memory or skills.

### 4. Permissions and privacy

**4.1 Existing · Who decides access**

The Directory distributes one signed, versioned list of people, teams and memberships. Each service keeps its own rules. Management sends rule changes directly to that service. Team members start with equal access; extra file and task access comes from grants, not rank.

**4.2 Modified · Check the roster before granting access**

Keep the shared roster. Before files, tasks or skills rely on it, have the service check its version with the Directory, including for an open session. If behind, apply outstanding removals before deciding locally. If it cannot confirm current membership, withhold access that depends on it.

Why: Periodic refresh alone leaves a gap after a missed removal. The trade-off is that a Directory outage can interrupt work. Direct file and tracker access need the same protection.

**4.3 Existing · Leaving and returning**

Leaving a team removes its grants but preserves independent personal grants. On organization departure, services remove personal grants too. Separate cleanup notices cover a departure and return between roster updates. The Directory keeps the person’s identity for attribution, not their former permissions.

**4.4 New · Restrictions on summaries**

Carry the source restrictions with each answer. Before sending it, the agent checks the audience against every source used. If a source is off limits, prepare a fresh answer from permitted material alone or refuse. Apply the same check when an answer passes to another team or organization.

Why: Checking the original file alone misses paraphrases. A person or agent can mark a fact private to the owner, restricted to the team or hidden from a named person. Recognizing every derived fact remains a risk.

## B. Collaboration services

### 5. Agent-to-agent communication (A2A)

**5.1 Existing · Organization relay**

All organization messages pass through the relay, even on one host. The sender’s agent checks its delegation. The relay verifies both connections, membership and contact rights, rejects duplicate messages and forwards live requests. If the receiving agent is offline, it returns unavailable rather than storing the message.

**5.2 Existing · Contact policy**

The relay allows organization-wide contact by default or can require a shared team. An administrator can grant exceptions to people or teams and block individuals. Exceptions have reasons and expiry dates. Personal rules always apply; a team rule applies only when acting for that team. A block wins.

**5.3 Existing · Private receiver controls**

The receiver checks the relay and sender, then the owner’s private on/off switch. The receiving agent can answer while its owner is away. Its tool guard keeps personal files, conversations and memory out of the request. Both parties need access to restricted sources. An admin cannot override the owner’s rules.

**5.4 Modified · Delegated edits**

Keep general writing tools locked during incoming requests. Let the receiving A2A plugin hand a specific routine edit to the normal file or task service under the owner’s authority. That service checks permission again. A typo can proceed; changes to meaning or uncertain requests go to the owner.

Why: Blocking every write prevents authorized minor edits. Changes to cost, commitments, access, responsibility or anything hard to reverse require approval. Even with approval, the agent refuses prohibited work without revealing private details.

### 6. Shared file access

**6.1 Existing · One shared original**

An organization project opens at the authorized team folder on organization storage. Members can open files directly. Agents use verified delegation, not a claimed name. The file service applies the highest unexpired team or personal grant on the folder or its ancestors. Team admins manage workspaces and temporary grants.

**6.2 Modified · Editing from a personal project**

The existing team-file connection now supports search, read and edit without switching projects. Edits go to the organization’s original. Members and organization admins can restrict this path to reading through the CLI, directly or via an agent. Neither application displays the setting.

Why: The old lookup path forced a project switch for every edit. The approved default changes that, without opening private files or unrelated teams to organization work. The agent refuses restricted personal copies; it cannot prevent manual copying.

**6.3 Modified · General**

The file service exposes General to all active members. It contains only files deliberately shared with everyone and never appears as a team.

Why: The old rule used General for unassigned files, which could expose a private draft.

### 7. Task and project coordination

**7.1 Modified · A shared project record**

Let task coordination maintain the organization’s shared project list. Link each project to Directory teams, the corresponding file workspace and the tracker project. Personal project names stay local. Organization stewardship keeps a shared project manageable after its creator leaves.

Why: PM-agent matched people and teams but left projects to each tool. A common record keeps the tools aligned without moving project management into the membership Directory.

**7.2 Modified · Member actions in Vikunja**

The tracker integration reads and updates Vikunja under each member’s identity. People and agents can create, assign, update and follow up on tasks. The integration checks the intended change, protects unrelated edits and reads back the result. It requests owner approval for reassignment.

Why: The old integration reserved assignment for the tracker UI and assumed four common fields. The pilot needs agent assignment; other trackers can use their own fields and workflows.

**7.3 Modified · Project grants**

Have the tracker integration manage both direct and team grants, including expiry. Route permission changes for managed projects through it, including changes initiated on the board. Keep native shares aligned and refuse access if they cannot be checked. On departure disable tracker sign-in and sessions before removing memberships. Keep the account for attribution.

Why: The old team-only model left direct shares unmanaged. They could revive on rejoining. Native enforcement, including inherited access, still needs verification.

**7.4 Existing · Independent work history**

Coordination keeps decisions, progress, outstanding actions and named responsibilities independently of the tracker. It records assignment changes as they happen, before loss of project access can erase a live assignment. Changing tools preserves this history. The team chooses who takes over.

**7.5 New · Changes made directly on the board**

For managed projects, have the tracker integration record each assignment change in coordination history before confirming it. If a tracker cannot capture direct assignments reliably, route assignment edits through coordination and leave the board available for other supported work.

Why: A later copy of the board can miss an assignment that was both made and removed between updates. The fallback limits where people can reassign work.

### 8. Skill registry

**8.1 Existing · Sharing a personal skill**

The member prepares and reviews a reusable package locally, removing private details before sharing. The registry stores published versions and their audiences. Others discover, install and update chosen copies. Teams can offer optional starter skills. Sharing transfers neither the author’s expertise nor access to confidential source records.

**8.2 Modified · Audience by release**

The publisher chooses Everyone, named teams or named people. The registry checks publishing rights and audience separately. An omitted audience uses the admin default, initially Everyone, without a prompt. The admin ceiling limits scope, not headcount. Personal exceptions can narrow or extend scope everywhere; team exceptions apply only in that team’s work. Only individuals can be blocked from publishing. They can still discover and install.

Why: PM-agent stored one audience per skill. Each release now keeps its own targets despite later policy changes. A named team follows current membership. Failure saves no publication. Only an overly broad audience permits a separate approval request and retry; approval never overrides a block.

**8.3 New · Contribution history**

Attach contributions to the shared method across revisions. Editors can credit the person who reported a flaw as well as the original author and the person who fixed it. Keep those names after departure, without assigning ownership or rewards.

Why: Package versions alone identify editors but omit contributors who never changed a file.

**8.4 New · Current team procedures**

Use an organization-maintained collection in the same registry. Authorized colleagues revise the procedure and its templates together. An agent fetches the current version on demand, follows it in its existing workspace and need not install a copy. The organization maintains it after its creator leaves.

Why: An author’s personal library cannot guarantee the team can run tomorrow’s estimate. Whether a team can require a procedure remains open.

### 9. Organization agents

**9.1 Existing · Replaceable roles**

The organization registers its own agents as peers with limited access. They use the same relay and resource checks as personal agents. A role can operate while its creator is offline. The organization can change the agent behind that role without changing anyone’s personal agent.

**9.2 Existing · Meeting helper**

A personal agent asks the helper to read an authorized transcript. The helper checks the requester’s access before returning decisions, proposals and follow-ups separately. It cannot reveal restricted details or bypass human approval. This illustrates the connection; no bundled listener or automatic recording is required.

## C. System operation

### 10. Deployment and recovery

**10.1 Existing · Where agents run**

The organization hosts its services and records. A member can keep Hermes on their device or another server. For a local backend, the recommended team server lets it answer while the laptop is off. Desktop connects remotely when needed. Offline agents keep their memberships, identity and permissions.

**10.2 Existing · Hosting privacy**

Before a move, the notice starts with the service agreement: administrators may not inspect private memory or logs, and breach could have legal consequences. It then explains that technical access remains possible, providers may log prompts and the member can stay local.

**10.3 Existing · Isolated workspaces**

Each hosted agent runs in its own protected environment. Neighboring workloads cannot control it or read its data, and it can reach only authorized host resources. Stored state and backups are encrypted. Existing personal projects stay on the original device unless deliberately moved; new hosted personal work stays private.

**10.4 Modified · Moving the same agent**

Keep the original usable until memory, conversations, skills, file dependencies and renewed service credentials are verified. Hand over scheduled work with only one installation running it. If verification fails, return control to the original.

Why: A state transfer alone can leave jobs pointing to missing files or running twice. The approved move includes recovery; routine personal backups remain outside the MVP.

**10.5 Existing · Restarting a service**

The Directory announces roster changes. Services fetch the latest list and check periodically for missed notices. After restart they apply outstanding removals and connection revocations before accepting requests. Item 4.2 addresses missed changes while a service stays online.

### 11. Modularity and independence

**11.1 Existing · Replaceable integrations**

Keep Hermes-specific tools on the agent side and tracker-specific behavior in its integration. Teams can add tools, skills or organization agents without rewriting coordination or recreating grants. Check Hermes upgrades with a real handoff and a denied request before claiming compatibility.

**11.2 Existing · Custom contact rules**

A team can use its coding assistant to add a reviewed contact rule alongside both built-ins. The relay keeps identity checks, blocks and receiver privacy outside the change. If the custom rule fails, the relay refuses contact. Recheck privacy, permissions and record integrity after customization.

**11.3 Existing · Independent operation**

The organization controls accounts, skill publication and storage. Installation instructions cover configuration without requiring Constella hosting, Nous team services or proprietary SaaS. Model access is configured separately and grants no team permissions. Independent operation does not require local inference.

**11.4 Modified · Distribution**

Constella targets GPLv3. Mandatory dependencies may use GPL, LGPL or permissive licences, not AGPL or restrictive service licences. The pilot integrates with Vikunja without requiring every organization to install it.

Why: PM-agent assumed MIT. The repository still contains an AGPLv3 licence, which conflicts with the approved target. The release licence and actual dependencies need checking before distribution.
