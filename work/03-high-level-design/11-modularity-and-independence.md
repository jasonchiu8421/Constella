# 3.11 · Modularity and independence

Stage 3 review draft · [System overview](01-overall-architecture.drawio) · [MVP specification](../../specs/spec.md)

Core components keep shared work usable when a team changes tools. A replacement may need integration work, but it must not require rebuilding coordination, recreating memberships or grants, or rewriting every agent integration.

| Core component | Replaceable component | External dependency | Replacement boundary |
|---|---|---|---|
| Member and admin applications, Management API and Directory | A member’s connected agent | Member’s agent runtime | Change the connection, not the membership. Revoke the old connection across services without disabling the new one. Personal memory and skills may not transfer. |
| A2A relay and organization services | Only the parts that need adapting to an agent’s native interfaces | Hermes runtime and Desktop for the pilot | Aim for colleagues using different agents to hand off work without changing their workflow. Reuse tools, skills and collaboration logic wherever possible. Compatibility beyond Hermes is unverified. Check handoffs, refusals and privacy before claiming support for another agent or a Hermes upgrade. |
| A2A relay | Organization’s contact rule | None required | Change who may initiate contact. The relay still verifies identity, respects blocks and refuses contact if the rule fails. Contact grants no resource access. |
| File access | Member’s file tool or agent integration | Chosen file client | Both routes reach the same organization originals. File access checks current rights and verifies delegation for agent calls. |
| Task coordination and coordination facts | Tracker adapter | Tracker UI and backend; Vikunja for the pilot | Change tracker fields and workflow without changing team or project identity. Preserve authorized handoffs, access restrictions, essential decisions and assignment history from both direct and agent edits. |
| Skill registry | Shared skills and operational procedures | Agent that follows the instructions | Preserve release audiences and attribution. Installing a release remains distinct from fetching the current procedure. Neither grants extra permissions. |
| A2A relay, File access, Task coordination and Skill registry | Optional organization-agent modules | No particular agent role required | Replace a role without changing personal-agent collaboration. Replacing a module gives it no independent access. |
| Directory and organization services | Model connection on the agent side | Independently selected model provider | Changing inference providers neither changes membership nor grants access. Local inference is not required. |
| All Constella services | Hosting arrangement | Infrastructure controlled by the organization | Another organization can install and run the services and retain its data without Constella hosting, Nous-hosted team services or proprietary SaaS. Hosting confers no application permissions. |

**Distribution.** Constella requires GPLv3 for its own code. Mandatory dependencies may use GPL, LGPL or permissive licences, not AGPL or restrictive service licences. Pilot compatibility does not make a product mandatory for every organization.

**Verification still open.** Check the release licence and dependency list, independent installation, Hermes upgrades, and a tool change followed by both a permitted handoff and a denied request. The [confirmed tracker design](07-task-coordination.md) still needs evidence that direct edits are captured and revoked sessions end. See AS-9, AS-24, AS-25 and AS-37.
