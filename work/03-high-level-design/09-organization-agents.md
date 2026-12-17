# 3.9 · Team-owned organization agents

[Editable v2 · Section 3.9 confirmed 17 December 2026](09-organization-agents-v2.drawio) · [Personal agent baseline](02-personal-agents-v3.drawio) · [Previous draft](09-organization-agents.drawio). Last checked 17 December 2026. Update or retire with the drawing.

| | Personal agent | Organization agent |
|---|---|---|
| Identity | Represents one member across organizations. | Identifies the agent and its owning team. |
| Ownership | The member keeps the agent after leaving. | The team retains the installed automation and shared records. |
| Permissions | Member delegation. | Team baseline adjusted by team admins for this agent. |
| Invocation | Owner, automation or A2A. | Private messages, group @mentions, schedules, events or standard A2A. |
| Replacement | Membership survives; memory may not transfer. | Replace the module without changing personal agents. Revoke the old connection. |

## Team chat · Approved 17 December 2026

By default, everyone on the owning team can message the agent privately or @mention it in a group. **Team chat → Hermes runtime** is a direct input, not an A2A request. Verify the sender, requested action and required approvals. Keep each person’s private context separate from every group and each group separate from the others. Reply in the originating chat only with information its audience may receive. The agent’s team access is unchanged. No messaging platform is required by name.

## Changes in v2

1. **Team control → Hermes runtime.** The team keeps the automation when its builder leaves. One runtime handles team chat, scheduled jobs, external events and A2A. Native instructions and skills guide work but cannot grant access. [3.2](02-personal-agents-v3.drawio) covers the shared runtime internals.
2. **A2A relay.** Incoming requests reach the listener; the dispatcher calls Organization tools to send requests through the same relay. [Normal A2A rules](05-agent-communication.md) apply both ways. Permission to request registration does not permit exporting the applicant list. The agent may check duplicates internally under team access; disclosure and approvals remain separate checks.
3. **Management API → Management interface → Stored rules.** [3.1](01-overall-architecture.drawio) covers team identity, management callers and roster updates. As with personal agents, each service’s Local access check reads its rules before access. Team admins can restrict this agent without changing anyone else’s rights. Revoking access blocks subsequent use of the affected resource; it does not stop Hermes. A registration workflow remains independent of the builder’s personal agent.

[SR-601 and SR-602](../02-requirements-analysis/mvp-specification.md#37-organization-agents) are approved. This drawing is a design, not runtime evidence. Hook coverage, prior-session disclosure and revocation during in-flight work still need verification. Reconcile earlier permission labels in 3.1, 3.7 and 3.10 on integrated review.
