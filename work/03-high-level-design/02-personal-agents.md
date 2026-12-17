# 2 · Personal agents

[Confirmed design · v3](02-personal-agents-v3.drawio) · [Previous baseline · v2](02-personal-agents.drawio) · Last checked 17 December 2026. Jason confirmed the workspace revision and closed Section 2. Revise or retire the drawing and notes together.

## Changes in v3

1. **Hermes Desktop** shows the Constella workspace selection above projects. A workspace can contain sessions with or without projects. Opening a different organization uses a separate session, not a different agent.
2. **Agent loop and session context → Workspace management** links a new session or restores its original context. This is part of the plugin, not a new service. Neither the focused tab nor the AI chooses the organization for a resumed call.
3. **Workspace management → Private workspace records** reads and writes session and project associations, workspace status and applicable membership context. These records contain no messages. **Agent loop and session context → Agent message storage** reads and writes messages directly in Hermes. Grouping work chats under a team does not share them with the team. Native memory stays separate.
4. **Tool dispatcher → Tool hook and Organization tools** passes the requesting session’s context to both calls. The hook checks first; only an allowed tool runs. The receiving service verifies current authority. A personal session can edit an authorized shared original without becoming a team session.

Example: resume Company A’s Sales chat while Company B’s Sales tab is open. Only A’s history and working context apply. A task update goes to A; a team-only messaging exception cannot follow the user into an organization-wide session. Keeping these links requires tracking membership changes even when Desktop is closed. Storage format, Hermes interfaces and exact hooks belong to Stage 4. See [working requirements](../02-requirements-analysis/mvp-specification.md) SR-209–214 and AS-40–42.

One member keeps one Hermes agent across organizations. Hermes owns the private session and native memory; the Constella plugin connects it to services that enforce the member’s current rights. Disconnecting one installation ends that connection, not membership, another connection or historical attribution.

## Workspace above projects · Confirmed 17 December 2026

A Constella workspace can contain multiple projects. It supplies the session’s working context, including organization and team where applicable. A session can belong directly to a workspace or to a project within it. Every person has a private personal workspace independent of any organization or team. Joining an organization automatically creates an organization-wide workspace with no team selected and a separate workspace for each team the person belongs to. Joining a team later adds its workspace automatically.

When membership ends, Constella archives the affected workspace for that member: only the team workspace for a team departure, or all workspaces of that organization for an organization departure. The member can read past private chats but cannot start or continue work there. Rejoining automatically reactivates the same workspace under current permissions. Rejoining the organization alone does not reactivate former team workspaces. Services enforce revocation independently of archiving. An independent personal grant can still be used from an active workspace after team departure, not after organization departure.

## Confirmed decisions · 16 December 2026

Jason confirmed M1, M2, M7 and P1. Jason confirmed the revised drawing on 17 December. Outgoing A2A requests and remote skill retrieval use Organization tools; incoming requests enter the native listener. The plugin runs inside Hermes, not as another server. Arrows show calls, not a required sequence.

1. **Native A2A listener and gateway → Dispatch hook.** Hermes calls `pre_gateway_dispatch` before routing incoming work. Declining a request is different from deciding what the agent can disclose. Section 5 covers messaging and approvals.
2. **Agent loop and session context → Collaboration skills.** Hermes loads instructions to help the agent decide whether to act, ask or refuse. They cannot grant access. Private chat history is for owner sessions only.
3. **Tool dispatcher → Tool hook and Organization tools.** Hermes calls `pre_tool_call` before execution. The hook can block a call; it does not perform the edit. If allowed, Hermes invokes the registered tool, which contacts the selected service. That service still checks current rights. Sections 4–8 cover the individual rules and services.
4. **Native memory writer → Memory check.** This arrow is a required check, not a claim that Hermes exposes a dedicated save hook. A check on memory tool calls alone would not demonstrate coverage of other writers.

**P1 · Constella plugin → personal memory saves.** Check proposed additions and changes before Hermes saves them, including automatic saves during private chats. Keep a writing preference without asking; omit a client name or quoted price. If the two cannot be separated safely, skip that save. This can lose a useful preference, but avoids a second memory store or mandatory review. The private conversation itself stays private and is not a memory entry. Company facts belong in authorized organization records; skipping a save does not publish anything. See SR-201–208 and AS-30.

**Unverified:** Can the plugin cover every native save path? Separately, organization requests must exclude private context before the first model call and block private tool access throughout. A tool check alone is too late. Test both boundaries after Hermes upgrades; neither is proven here.

## Applied changes, not new votes

1. **M1 · Organization tools → Selected organization.** Bind each action to the intended organization, relevant team and active connection, not a global workspace setting. Ask when ambiguous. Keep receiver settings private. The local links are not proof of membership. Joining imports no profile; services and models connect independently. One agent avoids duplication but must respect disclosure restrictions even in summaries across organizations (AS-14, 17, 35).
2. **M2 · File access.** A personal session can search, read and edit the shared original with verified delegation. The CLI-only read-only setting can narrow this. No restricted personal copy or reverse access to personal files. Existing device projects stay put after a move unless deliberately moved; new hosted personal files stay private. Storage boxes show control, not physical placement (AS-15, 31, 33, 34).
3. **M7 · Native A2A listener and gateway → Agent loop and session context.** [Confirmed receiver](architecture.md#8-architecture-decisions), not the old proxy. Dispatch is internal. An online agent can respond with Desktop closed; offline does not end membership. The plugin helps distinguish routine edits from commitments requiring owner approval. Prohibited actions stay prohibited. A hook error can allow dispatch; the privacy risk remains (AS-1–3, 16, 18).

## Retained boundaries

Use Hermes Desktop, native sessions, tools and personal skills. Send requests directly to the appropriate service, not through management. Task coordination handles pilot Vikunja reads and writes as the member. Fetching a current procedure does not install it; personal publication and installation are voluntary. Only management calls use the Management API. Each service must disable a revoked connection and confirm; retry missed notices without disabling the replacement. On departure, service checks also stop existing access, including direct tools outside this view. Keep named history (AS-6, 7, 11, 13, 20, 22).

Basis: [approved specification](../../specs/spec.md), [provisional overview](01-overall-architecture.drawio), [comparison](comparison.md) §2.3. Adapted the client, agent and service layers from `../PM-agent/docs/diagrams/current-architecture.drawio` and its notes. Compared `01-a2a-architecture` and `02-file-access-architecture` drawings and companions, and decisions 0002, 0004 and 0020. The former single-organization limit, separate receiver and read-only default do not carry forward.
